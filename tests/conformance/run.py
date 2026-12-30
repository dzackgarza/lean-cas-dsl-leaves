"""Exercise published cardinality requests against a source or installed manifest."""

import argparse
import json
import os
import sys
from contextlib import ExitStack
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from leaf_process import LeafProcess, prepare_contract
from leaf_process import read_frame as read_frame

CHECKOUT = Path(__file__).resolve().parents[2]

FIELDS = {"operation", "input", "backend", "preferredRoutes", "category", "version"}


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
    processes = {}
    passed = 0
    with ExitStack() as stack:
        for case in cases:
            op, args = case["op"], case["args"]
            name = selected.get((op, args["receiver"]["ctor"]), "sage")
            if name not in processes:
                processes[name] = stack.enter_context(LeafProcess(entries[name], os.environ, root))
            process = processes[name]
            request_id = process.next_id
            reply = process.request(op, args["receiver"]["ctor"], args)
            passed += check(case, request_id, reply)
    failures = len(cases) - passed
    print(f"conformance {len(cases)} cases  ok {passed}  mismatch {failures}")
    return int(failures != 0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=CHECKOUT)
    parser.add_argument("--prepare", action="store_true")
    options = parser.parse_args()
    root = options.root.resolve()
    if options.prepare:
        prepare_contract(root)
        sys.exit(0)
    examples = json.loads(Path(__file__).with_name("cardinality.json").read_text())
    if len(examples) != 13:
        sys.exit(f"expected 13 cardinality cases, found {len(examples)}")
    sys.exit(run(root, examples))
