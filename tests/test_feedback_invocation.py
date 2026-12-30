"""Interpreter choice and the observable launch of a registered leaf."""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
from conftest import start_leaf
from leaf_process import ROOT, EngineUnavailable, ProtocolFailure, contract_root

BACKEND_FILE = "backends/sage_backend.py"


def test_invalid_choice_has_no_fallback():
    """Even a working ambient Sage cannot override an explicit bad path."""
    root = Path(__file__).resolve().parents[1]
    pin = (root / "contract.pin").read_text().strip()
    contract = Path(os.environ["CAS_CONTRACT_DIR"]) if "CAS_CONTRACT_DIR" in os.environ else root / ".cache" / "contract" / pin
    assert (contract / "python/cas_port.py").is_file(), f"contract {pin} is not prepared; run: just setup"
    entries = json.loads((root / "leaves.json").read_text())["backends"]
    (entry,) = (row for row in entries if BACKEND_FILE in row["args"])
    env = os.environ | {"PYTHONPATH": str(contract / "python"), "CAS_SAGE_PYTHON": "/nonexistent/python"}
    result = subprocess.run(
        [entry["command"], *entry["args"]],
        cwd=root,
        env=env,
        input=b"",
        capture_output=True,
        check=False,
    )
    assert result.returncode == 78, (result.stdout, result.stderr)
    assert result.stdout == b""
    assert result.stderr.splitlines() == [b"CAS_SAGE_PYTHON=/nonexistent/python is not an executable file"]


LABEL = "a label with spaces"
CASES = json.loads((ROOT / "tests/conformance/cardinality.json").read_text())
SAGE = os.environ["CAS_SAGE_PYTHON"] if "CAS_SAGE_PYTHON" in os.environ else "/sage/.venv/bin/python3"


def _case(ctor, arguments):
    (result,) = (
        case for case in CASES if case["op"] == "meth.cardinality" and len(case["args"]["args"]) == 1 and case["args"]["receiver"] == {"ctor": ctor, "args": arguments}
    )
    return result


def _check_three(process):
    case = _case("obj.sets.fin", [3])
    response = process.request(case["op"], "obj.sets.fin", case["args"])
    assert response["status"] == case["status"], response
    expected, actual = case["value"], response["value"]
    assert json.dumps(actual, sort_keys=True) == json.dumps(expected, sort_keys=True), f"{case['op']} obj.sets.fin(3) expected {expected} received {actual}"


_OBSERVE = """
import json, os, sys
from pathlib import Path
try:
    import sage.all__sagemath_modules as sage_module
except ModuleNotFoundError as error:
    if error.name != 'sage.all__sagemath_modules':
        raise
    import sage.all as sage_module
from sage.version import version
def observe(key):
    argv = Path('/proc/self/cmdline').read_bytes().decode().rstrip(chr(0)).split(chr(0))
    print(key, json.dumps([os.getpid(), argv, sage_module.__file__, version]), file=sys.stderr, flush=True)
"""

_SELECTED = (
    _OBSERVE
    + """
import runpy
observe('selected')
sys.argv = sys.argv[1:]
sys.path.insert(0, str(Path(sys.argv[0]).resolve().parent))
runpy.run_path(sys.argv[0], run_name='__main__')
"""
)

_AMBIENT = (
    _OBSERVE
    + """
import tempfile
observe('ambient')
launcher = Path(tempfile.mkdtemp()) / 'selected python'
cleanup = "from pathlib import Path; import sys; p = Path(sys.argv[0]); p.unlink(); p.parent.rmdir()"
launcher.write_text('#!' + sys.executable + chr(10) + cleanup + chr(10) + sys.argv[1])
launcher.chmod(0o700)
os.environ.pop('CAS_LEAVES_ENGINE_REEXEC', None)
os.environ['CAS_SAGE_PYTHON'] = str(launcher)
os.execv(sys.executable, [sys.executable, *sys.argv[2:]])
"""
)


def _trial(entry, launcher):
    command = dict(entry, command=SAGE, args=["-c", _AMBIENT, launcher, *entry["args"], LABEL])
    environment = os.environ.copy()
    environment.pop("CAS_SAGE_PYTHON", None)
    return start_leaf(command, environment)


def _competing_choice(entry, reporter):
    with _trial(entry, _SELECTED) as process:
        _check_three(process)
    records = {}
    for line in process.diagnostic.splitlines():
        key, _, value = line.partition(" ")
        if key in ("ambient", "selected"):
            records[key] = json.loads(value)
    assert set(records) == {"ambient", "selected"}, process.diagnostic
    pid, argv, path, version = records["selected"]
    assert pid == records["ambient"][0]
    assert argv[1].endswith("/selected python") and argv[1] != records["ambient"][1][0]
    assert argv[-2:] == [BACKEND_FILE, LABEL]
    assert path and records["ambient"][2] and version == process.backend_version
    reporter.write_line(f"selected pid={pid} argv={argv!r} Sage {version} {path}")


@pytest.mark.sage_boundary
def test_manifest_argv_explicit_selection(registered, report_leaf, pytestconfig):
    """Validate both the manifest launch and the interpreter that serves a request."""
    entry = dict(registered, args=[*registered["args"], LABEL])
    with start_leaf(entry, os.environ | {"CAS_SAGE_PYTHON": SAGE}) as process:
        report_leaf(process)
        argv = Path(f"/proc/{process.pid}/cmdline").read_bytes().decode().rstrip("\0").split("\0")
        assert argv[-2:] == [BACKEND_FILE, LABEL]
        with Path(SAGE).open("rb") as executable:
            if executable.read(2) != b"#!":
                assert argv[-3] == SAGE
        _check_three(process)
    _competing_choice(registered, pytestconfig.pluginmanager.getplugin("terminalreporter"))


@pytest.mark.sage_boundary
def test_ordered_launch_prefix(registered, tmp_path):
    """A classic launcher consumes its flag before starting Python."""
    launcher = tmp_path / "sage"
    launcher.write_text('#!/bin/sh\n[ "$1" = -python ] || exit 78\nshift\nexec "$CHOSEN" "$@"\n')
    launcher.chmod(0o700)
    entry = dict(registered, command="sage", args=["-python", *registered["args"]])
    env = os.environ | {"PATH": f"{tmp_path}:{os.environ['PATH']}", "CHOSEN": SAGE}
    env.pop("CAS_SAGE_PYTHON", None)
    with start_leaf(entry, env) as process:
        _check_three(process)
    with pytest.raises(EngineUnavailable, match="sage -python conflicts with CAS_SAGE_PYTHON") as conflict:
        start_leaf(entry, env | {"CAS_SAGE_PYTHON": SAGE})
    assert conflict.value.status == 78


@pytest.mark.sage_boundary
def test_failures_are_distinguished(leaf, registered, tmp_path):
    """Keep setup, protocol and mathematical responses separate."""
    with pytest.raises(EngineUnavailable) as missing:
        start_leaf({"command": "/nonexistent/executable", "args": []}, os.environ)
    assert missing.value.status is None
    with pytest.raises(EngineUnavailable, match="not an executable file") as invalid:
        start_leaf(registered, os.environ | {"CAS_SAGE_PYTHON": "/nonexistent/python"})
    assert invalid.value.status == 78
    no_site = "import os, sys\nos.execv(sys.executable, [sys.executable, '-S', *sys.argv[1:]])"
    with pytest.raises(EngineUnavailable) as unavailable:
        _trial(registered, no_site)
    assert unavailable.value.status == 69
    assert "ambient " in str(unavailable.value)
    assert "sage.all__sagemath_modules or sage.all is not importable under " in str(unavailable.value)

    def python(code):
        return start_leaf({"command": sys.executable, "args": ["-c", code]}, os.environ)

    script = tmp_path / "missing_engine.py"
    script.write_text(f"import sys\nsys.path.insert(0, {str(ROOT)!r})\nfrom backends.engine_python import require_engine\nrequire_engine('', ('no_such_engine',))\n")
    with pytest.raises(EngineUnavailable, match="no_such_engine is not importable") as absent:
        start_leaf({"command": sys.executable, "args": [str(script)]}, os.environ)
    assert absent.value.status == 69
    for code in ("pass", "print('broken')"):
        with pytest.raises(ProtocolFailure):
            python(code)
    with python("""
import json, sys
sys.path.insert(0, 'tests')
from leaf_process import read_frame

def send(frame):
    payload = json.dumps(frame).encode()
    sys.stdout.buffer.write(str(len(payload)).encode() + b'\\n' + payload)
    sys.stdout.buffer.flush()

send(dict(op='ready', backend='echo', backend_version='1', protocol=3, contract='cas-computation/3'))
hello = read_frame(sys.stdin.buffer)
assert hello == dict(op='hello', protocol=3, contract='cas-computation/3'), hello
send(dict(hello, status='ok'))
send(dict(request_id=0, status='ok', value=read_frame(sys.stdin.buffer)))
""") as peer:
        assert peer.request("probe", "domain", [3])["value"] == {
            "op": "probe",
            "request_id": 0,
            "protocol": 3,
            "input": "domain",
            "scope_id": "test",
            "args": [3],
        }
    case = _case("obj.sets.reals", [])
    reply = leaf.request(case["op"], "obj.sets.reals", case["args"])
    assert reply["status"] == "error", reply


MAIN = "tests/test_feedback_invocation.py::test_manifest_argv_explicit_selection"


@pytest.fixture
def checkout(tmp_path):
    """Copy only the inputs of the selected process and the public command."""
    for name in ("justfile", "contract.pin", "leaves.json"):
        shutil.copyfile(ROOT / name, tmp_path / name)
    for directory in ("backends", "tests"):
        shutil.copytree(ROOT / directory, tmp_path / directory, ignore=shutil.ignore_patterns("__pycache__"))
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env.update(CAS_CONTRACT_DIR=str(contract_root()), PYTHONDONTWRITEBYTECODE="1")
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, env=env, check=True)

    def invoke(*args, **overrides):
        return subprocess.run(
            ["just", "test-file", *args],
            cwd=tmp_path,
            env=env | overrides,
            check=False,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
        )

    return invoke


def test_selection_errors(checkout, tmp_path):
    """Reject ambiguous input before launch and refuse a selector with no evidence."""
    extra = tmp_path / "tests/test_other.py"
    extra.write_text('import pytest\n\ndef test_manifest_argv_explicit_selection():\n    pytest.skip("no case")\n')
    for arguments in (
        ("backends/no_such_file.py", MAIN),
        ("backends/", MAIN),
        ("backends/*.py", MAIN),
        (BACKEND_FILE, BACKEND_FILE, MAIN),
        (BACKEND_FILE, "tests/../" + MAIN),
        (BACKEND_FILE, MAIN + "*"),
        (BACKEND_FILE, MAIN.split("::")[0]),
    ):
        refused = checkout(*arguments)
        assert refused.returncode == 2 and "Command:" not in refused.stdout, refused.stdout
    name = MAIN.split("::")[1]
    bare = checkout(BACKEND_FILE, name)
    other = f"tests/test_other.py::{name}"
    assert bare.returncode == 2 and MAIN in bare.stdout and other in bare.stdout, bare.stdout
    missing = checkout(BACKEND_FILE, "tests/test_other.py::test_unknown")
    assert missing.returncode != 0 and "test_unknown" in missing.stdout, missing.stdout
    skipped = checkout(BACKEND_FILE, other)
    assert skipped.returncode == 5 and "1 skipped" in skipped.stdout, skipped.stdout


@pytest.mark.sage_boundary
def test_wrong_binding_is_red(checkout, tmp_path):
    """One wrong numeral in the selected script must fail the real command."""
    path = tmp_path / BACKEND_FILE
    original = path.read_text()
    conversion = "finite_cardinal(int(size))"
    assert original.count(conversion) == 1
    path.write_text(original.replace(conversion, "finite_cardinal(int(size) + 1)"))
    try:
        wrong = checkout(BACKEND_FILE, MAIN)
        assert wrong.returncode == 1 and "1 failed" in wrong.stdout, wrong.stdout
        assert "meth.cardinality obj.sets.fin(3) expected" in wrong.stdout, wrong.stdout
        assert "'args': [3]" in wrong.stdout and "received" in wrong.stdout and "'args': [4]" in wrong.stdout
    finally:
        path.write_text(original)
    right = checkout(BACKEND_FILE, MAIN)
    assert right.returncode == 0 and "1 passed" in right.stdout, right.stdout


def test_limit_ends_the_group(checkout, tmp_path):
    """The shared timeout must reach a backend waiting before ready."""
    (tmp_path / "backends/sleeper.py").write_text("import os, time\nfrom pathlib import Path\nPath('backend.pid').write_text(str(os.getpid()))\ntime.sleep(30)\n")
    (tmp_path / "tests/test_wait.py").write_text(
        "import os, sys\nfrom conftest import start_leaf\n\ndef test_wait():\n    start_leaf(dict(command=sys.executable, args=['backends/sleeper.py']), os.environ)\n"
    )
    timed = checkout("backends/sleeper.py", "tests/test_wait.py::test_wait", CAS_TEST_TIMEOUT="3")
    assert timed.returncode == 124, timed.stdout
    pid = int((tmp_path / "backend.pid").read_text())
    assert not Path(f"/proc/{pid}").exists(), f"backend {pid} survived its test"
