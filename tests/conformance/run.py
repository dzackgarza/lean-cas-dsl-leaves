"""Exercise published cardinality requests against a source or installed manifest."""

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from contextlib import ExitStack, contextmanager
from pathlib import Path

CHECKOUT = Path(__file__).resolve().parents[2]
CONTRACT = "https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts.git"
FIELDS = {"operation", "input", "backend", "preferredRoutes", "category", "version"}


def binding(root):
    """Use the revision shipped with this installation, cached outside the package."""
    revision = (root / "contract.pin").read_text().strip()
    if not re.fullmatch("[0-9a-f]{40}", revision):
        raise ValueError("contract.pin must name one full Git revision")
    path = CHECKOUT / ".cache" / "contract" / revision
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=path.parent) as temporary:
            subprocess.run(["git", "init", "-q"], cwd=temporary, check=True)
            subprocess.run(
                ["git", "fetch", "-q", "--depth", "1", CONTRACT, revision],
                cwd=temporary, check=True,
            )
            subprocess.run(["git", "checkout", "-q", "--detach", revision], cwd=temporary, check=True)
            Path(temporary).rename(path)
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=path, text=True)
    if head.strip() != revision or not (path / "python/cas_port.py").is_file():
        raise ValueError(f"missing or incorrect contract in {path}")
    return path / "python"


def routes(manifest):
    """Resolve handlers by operation and receiver in the installed manifest."""
    backends = {entry["name"]: entry for entry in manifest["backends"]}
    if len(backends) != len(manifest["backends"]):
        raise ValueError("duplicate backend")
    selected = {}
    for row in manifest["registrations"]:
        if set(row) != FIELDS or row["backend"] not in backends:
            raise ValueError(f"invalid registration {row}")
        key = row["operation"], row["input"]
        if key in selected:
            raise ValueError(f"ambiguous registration for {key}")
        selected[key] = row["backend"]
    return backends, selected


def read_frame(stream):
    length = stream.readline()
    if not length.endswith(b"\n") or not length[:-1].isdigit():
        raise ValueError(f"invalid frame length {length!r}")
    size = int(length)
    payload = stream.read(size)
    if len(payload) != size:
        raise EOFError("incomplete frame")
    return json.loads(payload.decode("utf-8"))


def ask(process, request):
    payload = json.dumps(request, ensure_ascii=False).encode("utf-8")
    process.stdin.write(str(len(payload)).encode("ascii") + b"\n" + payload)
    process.stdin.flush()
    return read_frame(process.stdout)


@contextmanager
def backend(root, python_path, entry):
    argv = [entry["command"], *entry["args"]]
    with subprocess.Popen(
        argv, cwd=root, env=dict(os.environ, PYTHONPATH=str(python_path)),
        stdin=subprocess.PIPE, stdout=subprocess.PIPE,
    ) as process:
        try:
            ready = read_frame(process.stdout)
            if ready.get("op") != "ready" or ready.get("backend") != entry["name"]:
                raise ValueError(f"unexpected ready frame {ready}")
            yield process
        finally:
            process.stdin.close()
            try:
                status = process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                process.kill()
                raise
            if status:
                raise subprocess.CalledProcessError(status, argv)


def term(value):
    return f"{value['ctor']}({', '.join(map(str, value['args']))})"


def check(case, request_id, actual):
    """Compare only the promised fields, including exact JSON types in a value."""
    expected = {"request_id": request_id, "status": case["status"]}
    if case["status"] == "ok":
        expected["value"] = case["value"]
    if actual.get("status") == "error":
        print(actual.get("message", ""), file=sys.stderr)
    receiver = term(case["args"]["receiver"])
    seen = {key: actual.get(key) for key in expected}
    if json.dumps(seen, sort_keys=True) != json.dumps(expected, sort_keys=True):
        print(f"MISMATCH {case['op']} {receiver} expected {expected} received {actual}")
        return False
    if case["status"] == "ok":
        print(f"ok {receiver} = {term(actual['value'])}")
    else:
        print(f"ok {case['op']} {receiver} {case['status']}")
    return True


def run(root, cases):
    if not cases:
        raise ValueError("no conformance cases")
    entries, selected = routes(json.loads((root / "leaves.json").read_text()))
    python_path = binding(root)
    processes = {}
    passed = 0
    with ExitStack() as stack:
        for request_id, case in enumerate(cases):
            op, args = case["op"], case["args"]
            name = selected.get((op, args["receiver"]["ctor"]), "sage")
            if name not in processes:
                processes[name] = stack.enter_context(backend(root, python_path, entries[name]))
            reply = ask(processes[name], {"request_id": request_id, "op": op, "args": args})
            passed += check(case, request_id, reply)
    failures = len(cases) - passed
    print(f"conformance {len(cases)} cases  ok {passed}  mismatch {failures}")
    return int(failures != 0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=CHECKOUT)
    examples = json.loads(Path(__file__).with_name("cardinality.json").read_text())
    if len(examples) != 13:
        sys.exit(f"expected 13 cardinality cases, found {len(examples)}")
    sys.exit(run(parser.parse_args().root.resolve(), examples))
