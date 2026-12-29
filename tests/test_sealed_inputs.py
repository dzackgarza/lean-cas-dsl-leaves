"""The staged generated pin is admitted only for an unchanged local suite seal."""

import hashlib
import json
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import check_sealed_inputs as seal


FEATURE = "094-version-2"
PIN = "T20001"
BACKEND = "T20002"


def run(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()


def write(root, path, text):
    file = root / path
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(text)


def commit(root, title, task=None):
    run(root, "add", ".")
    message = title + (f"\n\nSpec-Kit-Tasks: {task}" if task else "")
    run(root, "-c", "core.hooksPath=/dev/null", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.org",
        "commit", "-qm", message)


def docs(issue="30", checked=True, required="T20002", backend_pin=PIN):
    tick = "x" if checked else " "
    return (f"# Tasks for [CAS](https://github.com/dzackgarza/cas-dsl/issues/{issue})\n"
            "## Milestone v2.30: Sets\n"
            f"### Unit 1: {required}\n- [{tick}] {required} id = \"{required}\"\n"
            "    description = \"Seal statements. Role: test.\"\n")


def leaf_docs(required="T20002", backend_pin=PIN, issue="30"):
    return ("# Tasks for leaves\n## Milestone v2.30: Sets\n"
            f"### Unit 1: {PIN}\n- [x] {PIN} id = \"{PIN}\"\n"
            "    description = \"Set contract revision to milestone v2.30. Role: integration.\"\n"
            f"### Unit 2: {BACKEND}\n- [ ] {BACKEND} id = \"{BACKEND}\"\n"
            f"    prerequisites = [\"{backend_pin}\"]\n"
            f"    description = \"Build sets. Role: leaf. Required test commits from dzackgarza/cas-dsl#{issue}: {BACKEND} uses {required}.\"\n")


def fixture(tmp_path):
    leaf = tmp_path / "leaf"
    cas = tmp_path / "cas"
    for root in (leaf, cas):
        root.mkdir()
        run(root, "init", "-q")
    write(cas, "tests/fixed/sets.cas", "test sets: pass\n")
    digest = hashlib.sha256((cas / "tests/fixed/sets.cas").read_bytes()).hexdigest()
    write(cas, "tests/sealed.sha256", f"{digest}  tests/fixed/sets.cas\n")
    write(cas, "tests/expected.tsv", "tests/fixed/sets.cas\tpass\tdefault\t-\n")
    write(cas, "tests/SUITE", "2.30\n")
    write(cas, "specs/002-version-2/tasks.md", docs())
    commit(cas, "Seal sets", BACKEND)
    target = run(cas, "rev-parse", "HEAD")
    run(cas, "tag", "suite-2.30")
    write(leaf, f"specs/{FEATURE}/tasks.md", leaf_docs())
    write(leaf, f"specs/{FEATURE}/sealed-inputs.tsv",
          "delivery\tpin\tbackend\tcas_issue\tsealed_task\tcas_delivery\n"
          f"v2.30\t{PIN}\t{BACKEND}\t30\t{BACKEND}\tv2.30\n")
    write(leaf, "contract.pin", "0" * 40 + "\n")
    commit(leaf, "Before pin")
    current = leaf / f"specs/{FEATURE}/tasks.md"
    current.write_text(current.read_text().replace(f"- [x] {PIN}", f"- [ ] {PIN}"))
    run(leaf, "add", ".")
    commit(leaf, "Open pin")
    current.write_text(current.read_text().replace(f"- [ ] {PIN}", f"- [x] {PIN}"))
    write(leaf, "contract.pin", "1" * 40 + "\n")
    run(leaf, "add", f"specs/{FEATURE}/tasks.md", "contract.pin")
    return leaf, cas, target


def qualify(leaf, cas, target):
    seal.qualify(leaf, FEATURE, PIN, cas, target)
    seal.check_staged(leaf)


def test_valid_held_suite_records_exact_target_without_push(tmp_path):
    leaf, cas, target = fixture(tmp_path)
    qualify(leaf, cas, target)
    receipt = json.loads(seal.receipt_path(leaf, FEATURE, PIN).read_text())
    assert receipt["target"] == target
    assert receipt["contract_revision"] == "1" * 40
    assert receipt["sealed_tasks"] == [BACKEND]
    assert not (leaf / "tests/fixed/sets.cas").exists()


@pytest.mark.parametrize("row", ["", f"v2.30\t{PIN}\t{BACKEND}\t31\t{BACKEND}\tv2.30\n",
                                  f"v2.30\t{PIN}\t{BACKEND}\t30\t{BACKEND}\tv2.30\n" * 2,
                                  f"v2.30\t{PIN}\tT20003\t30\t{BACKEND}\tv2.30\n"])
def test_missing_wrong_duplicate_and_extra_rows_refused(tmp_path, row):
    leaf, cas, target = fixture(tmp_path)
    write(leaf, f"specs/{FEATURE}/sealed-inputs.tsv", "\t".join(seal.COLUMNS) + "\n" + row)
    run(leaf, "add", f"specs/{FEATURE}/sealed-inputs.tsv")
    with pytest.raises(seal.Refusal):
        seal.qualify(leaf, FEATURE, PIN, cas, target)


def test_wrong_issue_and_missing_backend_reference_refused(tmp_path):
    leaf, cas, target = fixture(tmp_path)
    write(leaf, f"specs/{FEATURE}/tasks.md", leaf_docs(issue="31"))
    run(leaf, "add", f"specs/{FEATURE}/tasks.md")
    with pytest.raises(seal.Refusal):
        seal.qualify(leaf, FEATURE, PIN, cas, target)
    write(leaf, f"specs/{FEATURE}/tasks.md", leaf_docs(backend_pin="T99999"))
    run(leaf, "add", f"specs/{FEATURE}/tasks.md")
    with pytest.raises(seal.Refusal):
        seal.qualify(leaf, FEATURE, PIN, cas, target)


def test_moved_tag_and_missing_receipt_refused(tmp_path):
    leaf, cas, target = fixture(tmp_path)
    with pytest.raises(seal.Refusal, match="missing sealed-input receipt"):
        seal.check_staged(leaf)
    qualify(leaf, cas, target)
    write(cas, "note", "new target\n")
    commit(cas, "Move tag")
    run(cas, "tag", "-f", "suite-2.30")
    with pytest.raises(seal.Refusal):
        seal.check_staged(leaf)


def test_checked_pin_is_checked_when_contract_revision_is_unchanged(tmp_path):
    leaf, cas, target = fixture(tmp_path)
    commit(leaf, "Pin revision")
    task = leaf / "specs" / FEATURE / "tasks.md"
    task.write_text(task.read_text().replace(f"- [x] {PIN}", f"- [ ] {PIN}"))
    commit(leaf, "Reopen task")
    task.write_text(task.read_text().replace(f"- [ ] {PIN}", f"- [x] {PIN}"))
    run(leaf, "add", f"specs/{FEATURE}/tasks.md")
    qualify(leaf, cas, target)
    assert (FEATURE, PIN) in seal.staged_pins(leaf)
    seal.check_staged(leaf)


def test_generated_pin_change_without_staged_pin_task_refused(tmp_path):
    leaf, cas, target = fixture(tmp_path)
    qualify(leaf, cas, target)
    task = leaf / "specs" / FEATURE / "tasks.md"
    task.write_text(task.read_text().replace(f"- [x] {PIN}", f"- [ ] {PIN}") + "\n# unrelated staged task-document edit\n")
    run(leaf, "add", f"specs/{FEATURE}/tasks.md")
    with pytest.raises(seal.Refusal, match="without its staged integration task"):
        seal.check_staged(leaf)


def test_unchecked_task_or_sibling_commit_refused(tmp_path):
    leaf, cas, target = fixture(tmp_path)
    write(cas, "specs/002-version-2/tasks.md", docs(checked=False))
    commit(cas, "Unchecked")
    unchecked = run(cas, "rev-parse", "HEAD")
    run(cas, "tag", "-f", "suite-2.30")
    with pytest.raises(seal.Refusal, match="unchecked"):
        seal.qualify(leaf, FEATURE, PIN, cas, unchecked)
    run(cas, "checkout", "-qb", "sibling", target)
    write(cas, "note", "sibling test task\n")
    commit(cas, "Sibling seal", "T20003")
    sibling = run(cas, "rev-parse", "HEAD")
    run(cas, "checkout", "--detach", "-q", target)
    write(cas, "specs/002-version-2/tasks.md", docs(required="T20003"))
    commit(cas, "Mark other task checked")
    held = run(cas, "rev-parse", "HEAD")
    run(cas, "tag", "-f", "suite-2.30")
    write(leaf, f"specs/{FEATURE}/tasks.md", leaf_docs(required="T20003"))
    write(leaf, f"specs/{FEATURE}/sealed-inputs.tsv",
          "\t".join(seal.COLUMNS) + "\n" + f"v2.30\t{PIN}\t{BACKEND}\t30\tT20003\tv2.30\n")
    run(leaf, "add", f"specs/{FEATURE}/tasks.md", f"specs/{FEATURE}/sealed-inputs.tsv")
    with pytest.raises(seal.Refusal, match="no ancestor commit"):
        seal.qualify(leaf, FEATURE, PIN, cas, held)
    assert sibling != held


def test_changed_seal_or_stale_receipt_refused(tmp_path):
    leaf, cas, target = fixture(tmp_path)
    qualify(leaf, cas, target)
    receipt = seal.receipt_path(leaf, FEATURE, PIN)
    data = json.loads(receipt.read_text())
    data["input_digest"] = "0" * 64
    receipt.write_text(json.dumps(data))
    with pytest.raises(seal.Refusal, match="stale"):
        seal.check_staged(leaf)
    write(cas, "tests/fixed/sets.cas", "changed\n")
    commit(cas, "Changed sealed file")
    changed = run(cas, "rev-parse", "HEAD")
    run(cas, "tag", "-f", "suite-2.30")
    with pytest.raises(seal.Refusal, match="changed or missing sealed content"):
        seal.qualify(leaf, FEATURE, PIN, cas, changed)


def test_approved_generated_mappings_parse_from_real_documents(monkeypatch):
    root = Path(__file__).resolve().parents[1]
    monkeypatch.setattr(seal, "indexed", lambda _root, path: (root / path).read_text())
    total = 0
    for feature in seal.FEATURES:
        table = (root / "specs" / feature / "sealed-inputs.tsv").read_text()
        pins = {line.split("\t")[1] for line in table.splitlines()[1:]
                if line and not line.startswith("#")}
        for pin in pins:
            delivery, issue, sources, digest = seal.pin_map(root, feature, pin)
            assert delivery.startswith("v") and issue.isdigit()
            assert sources and len(digest) == 64
            total += 1
    assert total > 20


def v1_fixture(tmp_path, feature="091-enumeration-slice", pin="T013"):
    leaf, cas = tmp_path / "leaf", tmp_path / "cas"
    for root in (leaf, cas):
        root.mkdir()
        run(root, "init", "-q")
    write(cas, "tests/fixed/positions.cas", "test positions: pass\n")
    digest = hashlib.sha256((cas / "tests/fixed/positions.cas").read_bytes()).hexdigest()
    write(cas, "tests/sealed.sha256", f"{digest}  tests/fixed/positions.cas\n")
    write(cas, "tests/expected.tsv", "tests/fixed/positions.cas\tpass\tdefault\t-\n")
    write(cas, "tests/SUITE", "1.1.1\n")
    write(cas, "specs/001-categorical-research-language/tasks.md",
          "# Tasks for [CAS](https://github.com/dzackgarza/cas-dsl/issues/2)\n"
          "## Milestone v1.7b: Evaluate positions\n"
          "### Unit 1: T305\n- [x] T305 id = \"T305\"\n"
          "    description = \"Role: test. Seal positions.\"\n"
          "## Milestone v1.9b: Compute coordinates\n")
    commit(cas, "Seal positions", "T305")
    target = run(cas, "rev-parse", "HEAD")
    run(cas, "tag", "suite-1.1.1")
    role = "leaf" if feature.startswith("089-") else "integration"
    write(leaf, f"specs/{feature}/tasks.md",
          "# Tasks for leaves\n## Milestone v1.7b: Enumerate sets\n"
          f"### Unit 1: {pin}\n- [ ] {pin} id = \"{pin}\"\n"
          f"    description = \"Pin contract before backend work in milestone v1.7b. Role: {role}. "
          "Required test commits from dzackgarza/cas-dsl#2: T002 uses T305.\"\n"
          "### Unit 2: T001\n- [ ] T001 id = \"T001\"\n"
          f"    prerequisites = [\"{pin}\"]\n"
          "    description = \"Role: leaf. Start the driver.\"\n"
          "### Unit 3: T002\n- [ ] T002 id = \"T002\"\n"
          "    prerequisites = [\"T001\"]\n"
          "    description = \"Role: leaf. Compute positions.\"\n")
    write(leaf, f"specs/{feature}/sealed-inputs.tsv",
          "\t".join(seal.COLUMNS) + "\n" + f"v1.7b\t{pin}\tT002\t2\tT305\tv1.7b\n")
    write(leaf, "contract.pin", "0" * 40 + "\n")
    commit(leaf, "Open pin")
    task = leaf / "specs" / feature / "tasks.md"
    task.write_text(task.read_text().replace(f"- [ ] {pin}", f"- [x] {pin}"))
    write(leaf, "contract.pin", "1" * 40 + "\n")
    run(leaf, "add", f"specs/{feature}/tasks.md", "contract.pin")
    return leaf, cas, target


@pytest.mark.parametrize("feature", ["089-core-transport-witnesses", "091-enumeration-slice"])
def test_v1_guarded_suite_uses_specific_transitive_backend(tmp_path, feature):
    leaf, cas, target = v1_fixture(tmp_path, feature=feature)
    seal.qualify(leaf, feature, "T013", cas, target)
    assert (feature, "T013") in seal.staged_pins(leaf)
    seal.check_staged(leaf)
    receipt = json.loads(seal.receipt_path(leaf, feature, "T013").read_text())
    assert receipt["tag"] == "suite-1.1.1"
    assert receipt["delivery"] == "v1.7b"
    assert receipt["cas_deliveries"] == {"T305": "v1.7b"}


def test_v1_wrong_guard_and_unlisted_backend_refused(tmp_path):
    leaf, cas, target = v1_fixture(tmp_path)
    table = f"specs/091-enumeration-slice/sealed-inputs.tsv"
    write(leaf, table, "\t".join(seal.COLUMNS) + "\n" + "v1.7b\tT013\tT001\t2\tT305\tv1.7b\n")
    run(leaf, "add", table)
    with pytest.raises(seal.Refusal, match="disagree"):
        seal.qualify(leaf, "091-enumeration-slice", "T013", cas, target)
    write(leaf, table, "\t".join(seal.COLUMNS) + "\n" + "v1.7b\tT013\tT002\t2\tT305\tv1.9b\n")
    run(leaf, "add", table)
    with pytest.raises(seal.Refusal, match="wrong CAS delivery"):
        seal.qualify(leaf, "091-enumeration-slice", "T013", cas, target)


def test_v1_other_contract_pin_needs_no_sealed_receipt(tmp_path):
    leaf, cas, target = v1_fixture(tmp_path)
    commit(leaf, "Qualified pin")
    task = leaf / "specs/091-enumeration-slice/tasks.md"
    task.write_text(task.read_text() +
                    "### Unit 4: T030\n- [x] T030 id = \"T030\"\n"
                    "    description = \"Role: integration. Later contract pin.\"\n")
    write(leaf, "contract.pin", "2" * 40 + "\n")
    run(leaf, "add", "specs/091-enumeration-slice/tasks.md", "contract.pin")
    assert seal.staged_pins(leaf) == []
    seal.check_staged(leaf)


def structured_suite(cas, feature, statement="Seal statements. Role: test."):
    write(cas, f"specs/{feature}/tasks.md",
          docs(checked=False).replace("Unit 1:", "Unit U01:").replace("Seal statements. Role: test.", statement))
    write(cas, f"specs/{feature}/plan.json", json.dumps({
        "feature": feature, "issue": "dzackgarza/cas-dsl#30",
        "units": [{"id": "U01", "milestone_id": "v2.30", "task_ids": [BACKEND]}],
        "tasks": [{"id": BACKEND, "description": statement, "prerequisites": [], "requirements": [],
                   "acceptance": "just test", "expected_evidence": "results"}]}))


def structured_message(feature, step="git-commit-execute"):
    return (f"Seal statements\n\nSpec-Kit-Feature: specs/{feature}\nSpec-Kit-Unit: U01\n"
            f"Spec-Kit-Tasks: {BACKEND}\nSpec-Kit-Step: {step}")


def test_structured_suite_uses_task_commit_in_own_feature(tmp_path):
    leaf, cas, _ = fixture(tmp_path)
    feature = "002-version-2"
    structured_suite(cas, feature)
    commit(cas, "Render plan")
    write(cas, "tests/SUITE", "2.31\n")
    commit(cas, structured_message("003-version-3"))
    run(cas, "tag", "suite-2.31")
    with pytest.raises(seal.Refusal):
        seal.cas_qualification(cas, "HEAD", "v2.30", "30", {BACKEND: "v2.30"})
    write(cas, "tests/SUITE", "2.32\n")
    commit(cas, structured_message(feature, "work:git-commit-execute"))
    run(cas, "tag", "suite-2.32")
    result = seal.cas_qualification(cas, "HEAD", "v2.30", "30", {BACKEND: "v2.30"})
    assert result[-1][BACKEND] == run(cas, "rev-parse", "HEAD")


@pytest.mark.parametrize("change", ["plan", "step", "revert"])
def test_structured_receipt_requires_an_effective_commit_of_the_current_task(tmp_path, change):
    _, cas, _ = fixture(tmp_path)
    feature = "002-version-2"
    structured_suite(cas, feature)
    commit(cas, structured_message(feature, "plan" if change == "step" else "git-commit-execute"))
    original = run(cas, "rev-parse", "HEAD")
    if change == "plan":
        structured_suite(cas, feature, "Seal amended statements. Role: test.")
    write(cas, "tests/SUITE", "2.33\n")
    commit(cas, f"Revert seal\n\nThis reverts commit {original}." if change == "revert" else "Update suite")
    run(cas, "tag", "suite-2.33")
    with pytest.raises(seal.Refusal, match="no ancestor commit"):
        seal.cas_qualification(cas, "HEAD", "v2.30", "30", {BACKEND: "v2.30"})


def test_structured_unit_requires_receipt_without_task_view_edit(tmp_path, monkeypatch):
    leaf, _, _ = fixture(tmp_path)
    commit(leaf, "Seed native plan")
    message = tmp_path / "unit-message"
    message.write_text(f"Pin\n\nSpec-Kit-Tasks: {PIN}\nSpec-Kit-Feature: specs/{FEATURE}\nSpec-Kit-Unit: U01\n")
    monkeypatch.setenv("SPECKIT_COMMIT_MESSAGE_FILE", str(message))
    with pytest.raises(seal.Refusal, match="missing sealed-input receipt"):
        seal.check_staged(leaf)
