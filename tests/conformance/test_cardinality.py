"""Check the exact object regions of the Sage cardinality claim."""

import json
from pathlib import Path


def test_registered_objects():
    """The only method is cardinality on the six countable forms at version zero."""
    rows = json.loads(Path("leaves.json").read_text())["registrations"]
    expected = {"fin", "naturals", "positive_naturals", "primes", "integers", "rationals"}
    assert len(rows) == len(expected)
    assert {row["input"] for row in rows} == {"obj.sets." + name for name in expected}
    for row in rows:
        assert row == {
            "operation": "meth.cardinality",
            "input": row["input"],
            "backend": "sage",
            "category": {"kind": "atom", "id": "cat.sets"},
            "preferredRoutes": [],
            "version": 0,
        }


def test_reply_identity_and_value(capsys):
    """An answer from another request or a different numeral is a failure."""
    from run import check

    case = json.loads(Path(__file__).with_name("cardinality.json").read_text())[2]
    reply = {"request_id": 42, "status": "ok", "value": {"ctor": "finite", "args": [3]}}
    assert check(case, 42, reply)
    assert capsys.readouterr().out == "ok obj.sets.fin(3) = finite(3)\n"
    assert not check(case, 41, reply)
    assert not check(case, 42, dict(reply, value={"ctor": "finite", "args": [4]}))
    assert not check(case, 42, dict(reply, status="error"))
    assert capsys.readouterr().out.count("MISMATCH") == 3


def test_frame_counts_utf8_bytes():
    """A split multibyte payload must not borrow bytes from the next frame."""
    from io import BytesIO

    from run import read_frame

    stream = BytesIO('5\n"ℤ"2\n{}'.encode())
    assert read_frame(stream) == "ℤ"
    assert read_frame(stream) == {}


def test_package_uses_only_reachable_helpers(tmp_path, monkeypatch):
    """Package the manifest entry, both helpers and any newly imported local code."""
    from shutil import copyfile

    monkeypatch.syspath_prepend(str(Path("scripts").resolve()))
    from package import package_inputs

    manifests, sources = package_inputs(Path.cwd())
    assert sources == {"backends/sage_backend.py", "backends/engine_python.py", "backends/wire.py"}
    assert manifests["leaves.json"]["backends"] == [
        {"name": "sage", "command": "/sage/.venv/bin/python3", "args": ["backends/sage_backend.pyc"]}
    ]
    helpers = tmp_path / "backends"
    helpers.mkdir()
    copyfile("leaves.json", tmp_path / "leaves.json")
    (helpers / "sage_backend.py").write_text('DESCRIPTION = "unused.py"\n')
    (helpers / "unused.py").write_text("pass\n")
    assert package_inputs(tmp_path)[1] == {"backends/sage_backend.py"}
    (helpers / "sage_backend.py").write_text(
        "from first import show as unused\n"
        "from sage.rings import unused\n"
        "import sage.unused as alias\n"
    )
    (helpers / "first.py").write_text("import second as nested, first\n")
    (helpers / "second.py").write_text("import first\n")
    _, closure = package_inputs(tmp_path)
    assert closure == {"backends/sage_backend.py", "backends/first.py", "backends/second.py"}
    (helpers / "sage_backend.py").write_text("from backends import first as entry\n")
    (helpers / "first.py").write_text("from . import second as local\n")
    assert package_inputs(tmp_path)[1] == closure


def test_reject_unpublished_registration():
    """A stale three-field row or an unknown backend cannot reach the Sage fallback."""
    import pytest
    from run import routes

    manifest = json.loads(Path("leaves.json").read_text())
    _, table = routes(manifest)
    assert table["meth.cardinality", "obj.sets.fin"] == "sage"
    row = manifest["registrations"][0]
    row["backend"] = "missing"
    with pytest.raises(ValueError, match="invalid registration"):
        routes(manifest)
    row["backend"] = "sage"
    del row["version"]
    with pytest.raises(ValueError, match="invalid registration"):
        routes(manifest)
