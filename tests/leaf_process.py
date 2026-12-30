"""Run the registered leaf against the pinned Python binding."""

import json
import os
import re
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTRACT = "https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts.git"


class EngineUnavailable(Exception):
    """The requested engine could not start."""

    def __init__(self, status: int | None, diagnostic: str):
        self.status = status
        super().__init__(diagnostic)


class ProtocolFailure(Exception):
    """The process did not speak the advertised protocol."""


def _contract_location(root) -> tuple[str, Path]:
    """The pinned revision and the directory that should hold it."""
    revision = (root / "contract.pin").read_text().strip()
    if not re.fullmatch("[0-9a-f]{40}", revision):
        raise ValueError("contract.pin must name one full Git revision")
    if "CAS_CONTRACT_DIR" in os.environ:
        return revision, Path(os.environ["CAS_CONTRACT_DIR"]).resolve()
    return revision, (ROOT / ".cache" / "contract" / revision).resolve()


def prepare_contract(root=ROOT) -> Path:
    """Fetch the pinned checkout. No other function populates it."""
    revision, path = _contract_location(root)
    if "CAS_CONTRACT_DIR" not in os.environ and not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=path.parent) as temporary:
            subprocess.run(["git", "init", "-q"], cwd=temporary, check=True)
            subprocess.run(
                ["git", "fetch", "-q", "--depth", "1", CONTRACT, revision],
                cwd=temporary,
                check=True,
            )
            subprocess.run(["git", "checkout", "-q", "--detach", revision], cwd=temporary, check=True)
            Path(temporary).rename(path)
    return contract_root(root)


def contract_root(root=ROOT) -> Path:
    """Return the prepared checkout, or fail when it is missing or wrong."""
    revision, path = _contract_location(root)
    if not (path / "python/cas_port.py").is_file():
        raise ValueError(f"contract {revision} is not prepared; run: just setup")
    head = subprocess.run(
        ["git", "rev-parse", "--show-toplevel", "HEAD"],
        cwd=path,
        text=True,
        capture_output=True,
    )
    if head.returncode or head.stdout.splitlines() != [str(path), revision]:
        raise ValueError(f"missing or incorrect contract in {path}")
    return path


def read_frame(stream):
    length = stream.readline()
    if not length.endswith(b"\n") or not length[:-1].isdigit():
        raise ValueError(f"invalid frame length {length!r}")
    size = int(length)
    payload = stream.read(size)
    if len(payload) != size:
        raise EOFError("incomplete frame")
    return json.loads(payload.decode("utf-8"))


class LeafProcess:
    """One manifest invocation, with request identifiers local to its connection."""

    def __init__(self, entry, environment, root=ROOT):
        self.argv = [entry["command"], *entry["args"]]
        if self.argv[1:2] == ["-python"] and "CAS_SAGE_PYTHON" in environment:
            raise EngineUnavailable(
                78,
                f"{self.argv[0]} -python conflicts with CAS_SAGE_PYTHON={environment['CAS_SAGE_PYTHON']}",
            )
        self.next_id = 0
        env = dict(environment, PYTHONPATH=str(contract_root(root) / "python"))
        self._errors = tempfile.TemporaryFile()
        try:
            self._process = subprocess.Popen(
                self.argv,
                cwd=root,
                env=env,
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=self._errors,
            )
        except OSError as exc:
            self._errors.close()
            raise EngineUnavailable(None, str(exc)) from exc
        self.pid = self._process.pid
        try:
            self._negotiate(entry.get("name"))
        except ProtocolFailure as exc:
            status = self.close()
            if not hasattr(self, "backend") and status in (69, 78):
                raise EngineUnavailable(status, self.diagnostic) from exc
            raise ProtocolFailure(f"{exc}, exit {status}: {self.diagnostic}") from exc

    def _frame(self, message=None):
        try:
            if message is not None:
                payload = json.dumps(message, ensure_ascii=False).encode()
                stream = self._process.stdin
                stream.write(str(len(payload)).encode() + b"\n" + payload)
                stream.flush()
            frame = read_frame(self._process.stdout)
        except (OSError, EOFError, ValueError, OverflowError) as exc:
            raise ProtocolFailure(str(exc)) from exc
        if not isinstance(frame, dict):
            raise ProtocolFailure(f"expected object frame, got {frame!r}")
        return frame

    def _negotiate(self, name):
        ready = self._frame()
        if (
            ready.get("op") != "ready"
            or not isinstance(ready.get("backend"), str)
            or not ready["backend"]
            or (name and ready["backend"] != name)
            or not isinstance(ready.get("backend_version"), str)
            or not ready["backend_version"]
        ):
            raise ProtocolFailure(f"unexpected ready frame {ready}")
        self.backend = ready["backend"]
        self.backend_version = ready["backend_version"]
        self.protocol = ready.get("protocol")
        if type(self.protocol) is not int or self.protocol < 1:
            raise ProtocolFailure(f"invalid protocol in {ready}")
        self.contract = ready.get("contract")
        if "contract" not in ready:
            return
        if not isinstance(self.contract, str) or not self.contract:
            raise ProtocolFailure(f"invalid contract in {ready}")
        hello = {"op": "hello", "protocol": self.protocol, "contract": self.contract}
        ack = self._frame(hello)
        if ack != dict(hello, status="ok") or type(ack["protocol"]) is not int:
            raise ProtocolFailure(f"unexpected hello acknowledgement {ack}")

    def _send(self, op, **fields):
        request_id = self.next_id
        self.next_id += 1
        if self.contract is not None:
            fields["protocol"] = self.protocol
        reply = self._frame(dict(fields, op=op, request_id=request_id))
        if type(reply.get("request_id")) is not int or reply["request_id"] != request_id:
            raise ProtocolFailure(f"expected reply to {request_id}, received {reply}")
        if reply.get("status") not in ("ok", "error", "unsupported", "suspended"):
            raise ProtocolFailure(f"invalid reply {reply}")
        return reply

    def request(self, op, input, args) -> dict:
        """Send one invocation in the negotiated version."""
        if self.contract is None:
            return self._send(op, args=args)
        return self._send(op, input=input, scope_id="test", args=args)

    def discard(self, request_id) -> dict:
        """Release values of a previous request on this connection."""
        return self._send("$cas.discard", discard_request_id=request_id)

    def close(self) -> int:
        """Close the input, reap the process and retain its diagnostics."""
        proc = self._process
        if self._errors.closed:
            return proc.returncode
        with self._errors, proc:
            try:
                proc.communicate(timeout=10)
            except subprocess.TimeoutExpired as exc:
                proc.kill()
                proc.wait()
                raise ProtocolFailure(f"{self.argv} did not stop at EOF") from exc
            self._errors.seek(0)
            self.diagnostic = self._errors.read().decode(errors="replace").strip()
        return proc.returncode

    def __enter__(self):
        return self

    def __exit__(self, error, *_):
        status = self.close()
        if status and error is None:
            raise ProtocolFailure(f"{self.argv} exited {status}: {self.diagnostic}")
