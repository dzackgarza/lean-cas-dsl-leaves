ai_review_ci_schema_version := "1"
ai_review_ci_profile := "python"
ai_review_ci_ref := "main"
ai_review_ci_release_channel := "main"
ai_review_ci_workflow_template_version := "1"
ai_review_ci_local_delegation := "global-justfile"
ai_review_ci_default_branch := "main"

[doc("List available recipes.")]
[private]
default:
    @just --list

[private]
test:
    python3 scripts/check_leaf_rules.py

[private]
test-commit:
    #!/usr/bin/env bash
    set -euo pipefail
    python3 scripts/check_sealed_inputs.py check-staged
    just -f ~/ai-review-ci/justfiles/python.just -d . test-commit
    parent=()
    if head=$(git rev-parse --verify --quiet HEAD); then parent=(-p "$head"); fi
    index=$(git write-tree)
    commit=$(git commit-tree "$index" "${parent[@]}" -m 'Staged content')
    exec bash scripts/check_committed.sh "$commit"

[private]
test-push:
    #!/usr/bin/env bash
    set -euo pipefail
    refs=
    if [[ ! -t 0 ]]; then refs=$(cat); fi
    if [[ -n $refs ]]; then
        AI_REVIEW_CI_PRE_PUSH_REMOTE="${AI_REVIEW_CI_PRE_PUSH_REMOTE:-origin}" \
            just -f ~/ai-review-ci/justfiles/python.just -d . test-push <<<"$refs"
    else
        just -f ~/ai-review-ci/justfiles/python.just -d . test-push </dev/null
        published=$(git rev-parse --verify --quiet origin/main) || published=0
        refs="HEAD $(git rev-parse HEAD) refs/heads/main $published"
    fi
    empty=$(git hash-object -t tree /dev/null)
    while read -r _ outgoing _ remote; do
        if [[ $outgoing =~ ^0+$ ]]; then continue; fi
        if [[ $(git rev-parse "$outgoing^{tree}") == "$empty" ]]; then continue; fi
        if [[ $remote =~ ^0+$ ]] || ! git cat-file -e "$remote^{commit}"; then
            remote=$(git merge-base "$outgoing" origin/main) || remote=$empty
        fi
        bash scripts/check_committed.sh "$outgoing" "$remote" </dev/null
    done <<<"$refs"
    if [[ -z ${AI_REVIEW_CI_PRE_PUSH_REMOTE:-} ]]; then ai-review-ci repo-sweep; fi

[private]
conformance:
    #!/usr/bin/env bash
    set -euo pipefail
    if [[ -n ${CAS_SAGE_PYTHON:-} || -f /sage/.venv/bin/python3 ]]; then
        exec python3 tests/conformance/run.py
    fi
    engine=${CAS_DOCKER:-}
    if [[ -z $engine ]]; then
        engine=docker
        if [[ -x $HOME/bin/docker ]]; then engine=$HOME/bin/docker; fi
    fi
    socket=/run/user/$(id -u)/docker.sock
    if [[ ! -v DOCKER_HOST && -S $socket ]]; then export DOCKER_HOST=unix://$socket; fi
    source_dir=${CAS_DOCKER_SOURCE:-$PWD}
    [[ "$source_dir" -ef "$PWD" ]]
    mask=(--tmpfs "$PWD/.git")
    if [[ -f .git ]]; then mask=(--volume "/dev/null:$PWD/.git:ro"); fi
    exec "$engine" run --rm --pull never --env PYTHONDONTWRITEBYTECODE=1 \
        --volume "$source_dir:$PWD" --workdir "$PWD" "${mask[@]}" --tmpfs "$PWD/.specify" \
        "${CAS_IMAGE:-ghcr.io/dzackgarza/sage:develop}" python3 tests/conformance/run.py

[private]
test-ci:
    @PYTEST_ADDOPTS='-m "not sage_boundary"' just -f ~/ai-review-ci/justfiles/python.just -d . test-ci
    @just test
    @echo 'Local static checks: scripts/check_leaf_rules.py; no backend was started; just test-sage starts Sage'

[private]
test-sage:
    #!/usr/bin/env bash
    set -euo pipefail
    export CAS_REQUIRE_ENGINE=1
    "${CAS_TEST_PYTHON:-python3}" -m pytest -q -m sage_boundary tests
    just conformance

[private]
ambient:
    @just -f ~/ai-review-ci/justfiles/python.just -d . ambient

[doc("Install or refresh the OpenMath OS worker tools.")]
[private]
setup-openmath-os:
    #!/usr/bin/env bash
    set -euo pipefail
    if [[ ! -e "$HOME/ai/.git" ]]; then
        git clone --depth 1 --single-branch --branch main https://github.com/dzackgarza/ai.git "$HOME/ai"
    else
        git -C "$HOME/ai" pull --ff-only
    fi
    REPO="$HOME/ai" just -f "$HOME/ai/justfile" setup-openmath-os

[private]
setup:
    python3 tests/conformance/run.py --prepare

[doc("Run one exact pytest case against a selected backend file, or a test file against its own backend.")]
[positional-arguments]
test-file BACKEND_FILE="" CASE="" *extra:
    #!/usr/bin/env bash
    set -euo pipefail
    usage() { echo 'expected backends/FILE.py tests/FILE.py::test_name, or tests/FILE.py [test_name]' >&2; exit 2; }
    [[ $# == 2 ]] || usage
    selector='^(tests/([a-zA-Z_0-9-]+/)*[a-zA-Z_0-9-]+\.py)::([A-Za-z_][A-Za-z_0-9]*)$'
    if [[ $1 == tests/* ]]; then
        set -- '' "$1${2:+::$2}"
        selector='^(tests/([a-zA-Z_0-9-]+/)*[a-zA-Z_0-9-]+\.py)(::(([A-Za-z_][A-Za-z_0-9]*::)*[A-Za-z_][A-Za-z_0-9]*))?$'
    elif [[ ! ( $1 =~ ^backends/[A-Za-z_][A-Za-z_0-9]*\.py$ && -f $1 && ! -L $1 ) ]]; then
        usage
    elif [[ $2 =~ ^[A-Za-z_][A-Za-z_0-9]*$ ]]; then
        while IFS= read -r match; do printf '%s::%s\n' "$match" "$2" >&2; done < <(
            grep -rlE --include='*.py' "^(async )?def $2[[:space:]]*\\(" tests | sort
        )
        usage
    fi
    [[ $2 =~ $selector ]] || usage
    file=${BASH_REMATCH[1]}
    name=()
    if [[ $2 == *::* ]]; then name=(--case "${2#*::}"); fi
    [[ -f $file && ! -L $file && $(realpath "$file") == "$PWD/$file" ]] || usage
    limit=${CAS_TEST_TIMEOUT:-60}
    [[ $limit =~ ^([0-9]|[1-5][0-9])(\.[0-9]+)?$ || $limit =~ ^60(\.0+)?$ ]] || usage
    export CAS_LEAF_BACKEND_FILE="$1"
    python=${CAS_TEST_PYTHON:-python3}
    if [[ -z ${CAS_TEST_PYTHON:-} ]] && ! python3 -c 'import pytest' 2>/dev/null; then
        python=$HOME/ai-review-ci/.venv/bin/python
    fi
    exec ai-test-focus --runner pytest --python "$python" \
        --file "$file" "${name[@]}" --timeout "$limit"