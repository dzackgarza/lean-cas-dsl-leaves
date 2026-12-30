#!/usr/bin/env bash
set -euo pipefail

limit=60
SECONDS=0
unset GIT_DIR GIT_INDEX_FILE GIT_WORK_TREE GIT_PREFIX
commit=$(git rev-parse --verify "$1^{commit}")
short=$(git rev-parse --short "$commit")
base=${2:-}
if [[ -z $base ]]; then
    base=$(git rev-parse --verify --quiet "$commit^1") || base=$(git hash-object -t tree /dev/null)
fi
base=$(git rev-parse --verify "$base^{tree}")
root=$(git rev-parse --show-toplevel)

temporary=$(mktemp -d)
tree=$temporary/commit
cleanup() {
    if [[ -e $tree ]]; then git -C "$root" worktree remove --force "$tree" || true; fi
    rm -rf -- "$temporary"
}
trap cleanup EXIT
trap 'exit 129' HUP
trap 'exit 130' INT
trap 'exit 143' TERM

echo "Checking $short"
git -c core.hooksPath=/dev/null worktree add --quiet --detach "$tree" "$commit"
for name in contract declared-ports; do
    if [[ -d $root/.cache/$name ]]; then
        mkdir -p "$tree/.cache"
        cp -a "$root/.cache/$name" "$tree/.cache/$name"
    fi
done
cd "$tree"

passed=0
missing=0
no_result() {
    echo "No result: $1"
    missing=$((missing + 1))
}

unavailable_case() {
    python3 - "$temporary/report.xml" <<'PYTHON'
import re
import sys
import xml.etree.ElementTree as ET
try:
    root = ET.parse(sys.argv[1]).getroot()
except (OSError, ET.ParseError):
    sys.exit()
ended = [node for case in root.iter("testcase") for node in case if node.tag in ("failure", "error")]
found = [
    re.match(r'(?:failed on setup with ")?(?:leaf_process\.)?EngineUnavailable: ([^\n]*)', node.get("message", ""))
    for node in ended
]
if found and all(found):
    print(found[0][1].rstrip('"') or "no diagnostic")
PYTHON
}

step() {
    local name=$1 remaining=$((limit - SECONDS)) status=0 reason=
    shift
    if ((remaining <= 2)); then
        no_result "$name ($limit s of $limit s)"
        return
    fi
    rm -f -- "$temporary/report.xml"
    if [[ $name == tests/* ]]; then
        CAS_TEST_TIMEOUT=$((remaining - 2)) AI_REVIEW_CI_JUNIT_REPORT=$temporary/report.xml \
            "$@" >"$temporary/output" 2>&1 </dev/null || status=$?
    else
        timeout --kill-after=2 "$remaining" "$@" >"$temporary/output" 2>&1 </dev/null || status=$?
    fi
    cat "$temporary/output"
    case $status in
        0) return ;;
        124 | 137)
            no_result "$name ($limit s of $limit s)"
            return
            ;;
    esac
    if [[ $name == tests/* ]]; then
        if ((status == 75)); then
            no_result "$name (another focused test is running)"
            return
        fi
        reason=$(unavailable_case)
    elif [[ $name == 'just conformance' ]]; then
        reason=$(sed -n 's/^leaf_process\.EngineUnavailable: //p' "$temporary/output" | tail -1)
        if [[ -z $reason ]] && ((status >= 125 && status <= 127)); then
            reason=$(sed -n 's/^docker: //p' "$temporary/output" | head -1)
            reason=${reason:-exit $status}
        fi
    fi
    if [[ -n $reason && ${CAS_REQUIRE_ENGINE:-} != 1 ]]; then
        no_result "$name needs an engine ($reason)"
        return
    fi
    echo "Failed: $name at $short (exit $status)"
    exit "$status"
}

step 'just test' just test

declare -A selected=()
select_case() {
    local backend=$1 rows qualified before
    rows=
    if [[ -f tests/focus.tsv ]]; then
        rows=$(awk -F '\t' -v file="$backend" '$1 == file { print $2 }' tests/focus.tsv)
    fi
    if [[ -z $rows ]]; then
        if [[ -z ${selected[$backend]:-} ]]; then no_result "no case for $backend in tests/focus.tsv"; fi
        selected[$backend]=none
        return
    fi
    while IFS= read -r qualified; do
        if [[ -n ${selected[$qualified]:-} ]]; then continue; fi
        selected[$qualified]=$backend
        before=$missing
        step "$qualified" just test-file "$backend" "$qualified"
        if ((missing == before)); then passed=$((passed + 1)); fi
    done <<<"$rows"
}

git diff --name-only --no-renames --diff-filter=d -z "$base" "$commit" -- \
    ':(glob)backends/**' ':(glob)leaves*.json' >"$temporary/changed"
while IFS= read -r -d '' file; do
    if [[ $file == backends/* ]]; then
        select_case "$file"
    else
        python3 -c '
import json, sys
for entry in json.load(open(sys.argv[1]))["backends"]:
    print(*(item for item in entry["args"] if item.startswith("backends/")), sep="\n")
' "$file" >"$temporary/backends"
        while IFS= read -r backend; do
            if [[ -n $backend ]]; then select_case "$backend"; fi
        done <"$temporary/backends"
    fi
done <"$temporary/changed"

if [[ -n ${2:-} ]]; then step 'just conformance' just conformance; fi
echo "checked $short: $passed cases passed, $missing without result"
