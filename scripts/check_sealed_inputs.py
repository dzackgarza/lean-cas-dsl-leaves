"""Qualify a generated backend pin against a local, independently sealed CAS suite.

Receipts live under Git's private directory. Nothing from the suite is copied
into the backend checkout. The commit tier checks a receipt only for a staged
pin task in the declared version 1--5 features; ordinary commits are unaffected.
"""

import argparse
import csv
import hashlib
import json
import os
import re
import subprocess
import sys
from functools import lru_cache
from io import StringIO
from pathlib import Path


FEATURES = {"089-core-transport-witnesses": "001-categorical-research-language",
            "090-independent-extension-trials": "003-version-3",
            "091-enumeration-slice": "001-categorical-research-language",
            "092-closing-category": "001-categorical-research-language",
            "093-claims": "001-categorical-research-language",
            "094-version-2": "002-version-2", "095-version-3": "003-version-3",
            "096-version-4": "004-version-4", "097-version-5": "005-version-5"}
COLUMNS = ("delivery", "pin", "backend", "cas_issue", "sealed_task", "cas_delivery")
SHA = re.compile(r"[0-9a-f]{40}\Z")
MILESTONE = r"v\d+\.\d+[a-z]?"
TEST_COMMITS = r"Required test commits from dzackgarza/cas-dsl#(\d+): ([^\"]+)"


class Refusal(ValueError):
    pass


def git(root, *args):
    result = subprocess.run(["git", "-C", str(root), *args], text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if result.returncode:
        raise Refusal(f"git {' '.join(args)}: {result.stderr.strip()}")
    return result.stdout.strip()


def indexed(root, path):
    return git(root, "show", f":{path}") + "\n"


@lru_cache(maxsize=1)
def task_blocks(text):
    blocks = {}
    for match in re.finditer(r"^### Unit \S+: (T\d+)\n", text, re.M):
        end = text.find("\n### Unit ", match.end())
        next_milestone = text.find("\n## Milestone ", match.end())
        ends = [x for x in (end, next_milestone) if x >= 0]
        block = text[match.start():min(ends) if ends else len(text)]
        if match.group(1) in blocks:
            raise Refusal(f"duplicate task {match.group(1)}")
        blocks[match.group(1)] = block
    return blocks


def pin_map(root, feature, pin):
    base = f"specs/{feature}"
    table = indexed(root, f"{base}/sealed-inputs.tsv")
    tasks = task_blocks(indexed(root, f"{base}/tasks.md"))
    specific_backends = feature.startswith(("089-", "090-", "091-", "092-", "093-"))
    role = "Role: leaf" if feature.startswith("089-") and pin in {"T013", "T004", "T005"} else "Role: integration"
    if pin not in tasks or role not in tasks[pin]:
        raise Refusal(f"{pin}: missing {role.split()[-1]} pin task")
    delivery_match = re.search(rf"milestone ({MILESTONE})(?![A-Za-z0-9])", tasks[pin])
    if not delivery_match:
        raise Refusal(f"{pin}: missing delivery")
    delivery = delivery_match.group(1)
    reader = csv.DictReader(StringIO("\n".join(line for line in table.splitlines()
                                              if line.strip() and not line.startswith("#"))), delimiter="\t")
    if tuple(reader.fieldnames or ()) != COLUMNS:
        raise Refusal("sealed-inputs.tsv: invalid columns")
    all_rows = list(reader)
    if any(set(row) != set(COLUMNS) or not all(row.values()) for row in all_rows):
        raise Refusal("sealed-inputs.tsv: incomplete row")
    keys = [tuple(row[col] for col in COLUMNS) for row in all_rows]
    if len(keys) != len(set(keys)):
        raise Refusal("sealed-inputs.tsv: duplicate row")
    rows = [r for r in all_rows if r["pin"] == pin]
    if not rows or any(r["delivery"] != delivery for r in rows):
        raise Refusal(f"{pin}: missing or wrong delivery rows")
    issues = {r["cas_issue"] for r in rows}
    if len(issues) != 1 or not next(iter(issues)).isdigit():
        raise Refusal(f"{pin}: wrong CAS issue")
    actual = {(r["backend"], r["sealed_task"]) for r in rows}
    expected = set()
    if specific_backends:
        dependencies = {}
        for task, block in tasks.items():
            match = re.search(r"^    prerequisites = (.+)$", block, re.M)
            dependencies[task] = set(re.findall(r'"(T\d+)"', match.group(1))) if match else set()

        def depends_on_pin(task):
            seen, pending = set(), [task]
            while pending:
                current = pending.pop()
                if current == pin:
                    return True
                if current not in seen:
                    seen.add(current)
                    pending.extend(dependencies.get(current, ()))
            return False

        for task, block in tasks.items():
            if task != pin and ("Role: leaf" not in block or not depends_on_pin(task) or
                                any(row["pin"] == task for row in all_rows)):
                continue
            for marker in re.finditer(TEST_COMMITS, block):
                if marker.group(1) not in issues:
                    raise Refusal(f"{task}: wrong independent CAS issue")
                for assignment in re.finditer(r"\b(T\d+)\s+uses\s+([^;.]+)", marker.group(2)):
                    backend = assignment.group(1)
                    listed = re.findall(r"\bT\d+\b", assignment.group(2))
                    if backend not in tasks or "Role: leaf" not in tasks[backend] or not depends_on_pin(backend) or not listed:
                        raise Refusal(f"{task}: invalid independent CAS task references")
                    expected.update((backend, sealed) for sealed in listed)
    else:
        pin_reference = re.search(TEST_COMMITS, tasks[pin])
        for backend, block in tasks.items():
            prerequisite = re.search(r"^    prerequisites = (.+)$", block, re.M)
            if backend == pin or "Role: leaf" not in block or not prerequisite or f'"{pin}"' not in prerequisite.group(1):
                continue
            marker = pin_reference or re.search(TEST_COMMITS, block)
            if not marker or marker.group(1) not in issues:
                raise Refusal(f"{backend}: missing or wrong independent CAS task references")
            assignment = re.search(rf"\b{backend}\s+uses\s+([^;.]+)", marker.group(2))
            listed = re.findall(r"\bT\d+\b", assignment.group(1)) if assignment else []
            if not listed:
                raise Refusal(f"{backend}: empty independent task list")
            expected.update((backend, task) for task in listed)
    if not expected or actual != expected or len(rows) != len(expected):
        raise Refusal(f"{pin}: sealed-input rows disagree with backend tasks")
    sources = {}
    for row in rows:
        task, source = row["sealed_task"], row["cas_delivery"]
        if not re.fullmatch(MILESTONE, source) or (task in sources and sources[task] != source):
            raise Refusal(f"{task}: invalid or conflicting CAS delivery")
        sources[task] = source
    digest = hashlib.sha256(table.encode()).hexdigest()
    return delivery, next(iter(issues)), sources, digest


def test_contracts(cas, revision, feature, issue, sources):
    plan = json.loads(git(cas, "show", f"{revision}:specs/{feature}/plan.json"))
    if plan.get("feature") != feature or plan.get("issue") != f"dzackgarza/cas-dsl#{issue}":
        raise Refusal("CAS plan belongs to another feature or issue")
    units = {name: unit for unit in plan["units"] for name in unit["task_ids"]}
    contracts = {}
    for task in plan["tasks"]:
        name = task["id"]
        if name not in sources or "Role: test." not in task["description"]:
            continue
        unit = units[name]
        if unit["milestone_id"] == sources[name]:
            contracts[name] = (unit["id"], task["description"], task["prerequisites"], task["requirements"],
                               task["acceptance"], task["expected_evidence"])
    return contracts


def native_commits(cas, target, feature, issue, sources, blocks):
    current = test_contracts(cas, target, feature, issue, sources)
    keys = ["Spec-Kit-Feature", "Spec-Kit-Unit", "Spec-Kit-Tasks", "Spec-Kit-Step"]
    trailers = "%x00".join(f"%(trailers:key={key},valueonly,separator=%x2c)" for key in keys)
    history = git(cas, "log", "--topo-order", "-z", f"--format=%H%x00{trailers}%x00%B",
                  "--extended-regexp", "--grep=^Spec-Kit-Tasks:|^This reverts commit ", target).split("\0")
    commits = {}
    reverted = set()
    for index in range(0, len(history) - 1, 6):
        sha, owner, unit, tasks, step, message = history[index:index + 6]
        if sha in reverted:
            continue
        if undo := re.search(r"(?m)^This reverts commit ([0-9a-f]{40})\.", message):
            reverted.add(undo.group(1))
            continue
        if owner != f"specs/{feature}" or step.split(":")[-1] != "git-commit-execute":
            continue
        candidates = {t.strip() for t in tasks.split(",")} & (current.keys() - commits.keys())
        if not candidates:
            continue
        previous = test_contracts(cas, sha, feature, issue, sources)
        for task in candidates:
            if (current[task] == previous.get(task) and current[task][0] == unit
                    and blocks.get(task, "").startswith(f"### Unit {unit}: {task}\n")):
                commits[task] = sha
        if commits.keys() == sources.keys():
            break
    return commits


def cas_qualification(cas, target, delivery, issue, sources):
    target = git(cas, "rev-parse", f"{target}^{{commit}}")
    if not SHA.fullmatch(target):
        raise Refusal("invalid held target")
    version = git(cas, "show", f"{target}:tests/SUITE").strip()
    if not re.fullmatch(r"\d+(?:\.\d+)+", version):
        raise Refusal("invalid suite version")
    tag = f"suite-{version}"
    tag_object = git(cas, "rev-parse", f"refs/tags/{tag}")
    if git(cas, "rev-parse", f"refs/tags/{tag}^{{commit}}") != target:
        raise Refusal("suite tag does not resolve to held target")
    manifest = git(cas, "show", f"{target}:tests/sealed.sha256")
    git(cas, "show", f"{target}:tests/expected.tsv")
    if not manifest:
        raise Refusal("empty suite content manifest")
    seen = set()
    for line in manifest.splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  (tests/[^\s]+)", line)
        if not match or match.group(2) in seen:
            raise Refusal("invalid or duplicate suite content manifest line")
        seen.add(match.group(2))
        contents = subprocess.run(["git", "-C", str(cas), "show", f"{target}:{match.group(2)}"],
                                  stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if contents.returncode or hashlib.sha256(contents.stdout).hexdigest() != match.group(1):
            raise Refusal(f"changed or missing sealed content: {match.group(2)}")
    cas_feature = {"v1": "001-categorical-research-language", "v2": "002-version-2", "v3": "003-version-3", "v4": "004-version-4", "v5": "005-version-5"}.get(delivery.split(".")[0])
    if cas_feature is None:
        raise Refusal("unknown suite feature")
    task_doc = git(cas, "show", f"{target}:specs/{cas_feature}/tasks.md")
    if not re.search(rf"/issues/{re.escape(issue)}(?:[)#?]|$)", task_doc.splitlines()[0]):
        raise Refusal("CAS task document belongs to wrong issue")
    blocks = task_blocks(task_doc)
    structured = git(cas, "ls-tree", "--name-only", target, "--", f"specs/{cas_feature}/plan.json")
    if structured:
        commits = native_commits(cas, target, cas_feature, issue, sources, blocks)
    else:
        log = git(cas, "log", "--format=%H%x09%(trailers:key=Spec-Kit-Tasks,valueonly)",
                  target, "--", f"specs/{cas_feature}/tasks.md")
        commits = {}
        for line in log.splitlines():
            sha, _, trailers = line.partition("\t")
            for task in re.findall(r"\bT\d+\b", trailers):
                commits.setdefault(task, sha)
    milestones = list(re.finditer(rf"^## Milestone ({MILESTONE})(?![A-Za-z0-9])", task_doc, re.M))
    for task, source in sources.items():
        if task not in blocks or (not structured and f"- [x] {task} id =" not in blocks[task]):
            raise Refusal(f"unchecked CAS task {task}")
        if "Role: test" not in blocks[task]:
            raise Refusal(f"{task}: CAS source is not a test task")
        at = re.search(rf"^### Unit \S+: {task}$", task_doc, re.M)
        before = [i for i, heading in enumerate(milestones) if heading.start() < at.start()]
        source_index = before[-1] if before else -1
        if source_index < 0 or milestones[source_index].group(1) != source:
            raise Refusal(f"{task}: wrong CAS delivery")
        if task not in commits:
            raise Refusal(f"CAS task {task} has no ancestor commit")
    return target, tag, tag_object, commits


def receipt_path(root, feature, pin):
    private = Path(git(root, "rev-parse", "--absolute-git-dir")) / "sealed-input-receipts"
    return private / f"{feature}-{pin}.json"


def qualify(root, feature, pin, cas, target):
    delivery, issue, sources, digest = pin_map(root, feature, pin)
    target, tag, tag_object, commits = cas_qualification(cas, target, delivery, issue, sources)
    tasks = sorted(sources)
    contract = indexed(root, "contract.pin").strip()
    if not SHA.fullmatch(contract):
        raise Refusal("staged contract revision is missing or invalid")
    if git(cas, "rev-parse", f"refs/tags/{tag}^{{commit}}") != target:
        raise Refusal("suite target moved during qualification")
    receipt = dict(feature=feature, pin=pin, delivery=delivery, cas_issue=issue,
                   sealed_tasks=tasks, cas_deliveries=sources, task_commits={t: commits[t] for t in tasks},
                   input_digest=digest, target=target, tag=tag,
                   tag_object=tag_object, contract_revision=contract,
                   cas_checkout=str(cas.resolve()))
    path = receipt_path(root, feature, pin)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(receipt, sort_keys=True, indent=2) + "\n")
    print(f"sealed inputs: {delivery} {pin} {target}")


def staged_pins(root):
    changed = set(git(root, "diff", "--cached", "--name-only", "--diff-filter=ACMR").splitlines())
    found = []
    generated_doc_changed = False
    message_path = os.environ.get("SPECKIT_COMMIT_MESSAGE_FILE")
    message = Path(message_path).read_text() if message_path else ""
    features = re.findall(r"^Spec-Kit-Feature: specs/(\S+)$", message, re.M)
    bound = re.findall(r"^Spec-Kit-Tasks: (.+)$", message, re.M)
    for feature in FEATURES:
        task_path = f"specs/{feature}/tasks.md"
        native = feature in features
        if task_path not in changed and not native:
            continue
        specific_backends = feature.startswith(("089-", "090-", "091-", "092-", "093-"))
        if not specific_backends:
            generated_doc_changed = True
        table = indexed(root, f"specs/{feature}/sealed-inputs.tsv")
        listed_pins = {line.split("\t")[1] for line in table.splitlines()[1:]
                       if line and not line.startswith("#")}
        diff = git(root, "diff", "--cached", "-U0", "--", task_path)
        tasks = set(re.findall(r"^\+- \[x\] (T\d+) id =", diff, re.M))
        if native:
            if len(bound) != 1 or len(features) != 1:
                raise Refusal("ambiguous bound unit")
            tasks.update(bound[0].split(", "))
        for pin in sorted(tasks):
            if pin not in listed_pins:
                continue
            generated_doc_changed = True
            blocks = task_blocks(indexed(root, task_path))
            role = "Role: leaf" if feature.startswith("089-") and pin in {"T013", "T004", "T005"} else "Role: integration"
            if pin not in blocks or role not in blocks[pin]:
                raise Refusal(f"{pin}: missing pin task")
            found.append((feature, pin))
    if "contract.pin" in changed and generated_doc_changed and not found:
        raise Refusal("generated contract pin changed without its staged integration task")
    return found


def check_staged(root):
    for feature, pin in staged_pins(root):
        path = receipt_path(root, feature, pin)
        if not path.is_file():
            raise Refusal(f"{pin}: missing sealed-input receipt")
        old = json.loads(path.read_text())
        cas = Path(old["cas_checkout"])
        delivery, issue, sources, digest = pin_map(root, feature, pin)
        target, tag, tag_object, commits = cas_qualification(cas, old["target"], delivery, issue, sources)
        tasks = sorted(sources)
        contract = indexed(root, "contract.pin").strip()
        expected = dict(feature=feature, pin=pin, delivery=delivery, cas_issue=issue,
                        sealed_tasks=tasks, cas_deliveries=sources, task_commits={t: commits[t] for t in tasks},
                        input_digest=digest, target=target, tag=tag,
                        tag_object=tag_object, contract_revision=contract,
                        cas_checkout=str(cas.resolve()))
        if old != expected:
            raise Refusal(f"{pin}: stale or wrong sealed-input receipt")
        print(f"sealed inputs: {delivery} {pin} {target}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["qualify", "check-staged"])
    parser.add_argument("--feature", choices=FEATURES)
    parser.add_argument("--pin")
    parser.add_argument("--cas-checkout", type=Path)
    parser.add_argument("--target")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    try:
        if args.action == "qualify":
            if not all((args.feature, args.pin, args.cas_checkout, args.target)):
                raise Refusal("qualify requires feature, pin, CAS checkout and target")
            qualify(args.root, args.feature, args.pin, args.cas_checkout, args.target)
        else:
            check_staged(args.root)
    except (Refusal, OSError, KeyError, json.JSONDecodeError) as error:
        print(f"sealed inputs: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
