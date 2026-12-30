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
    @for manifest in leaves*.json; do python3 -m json.tool "$manifest" >/dev/null || exit 1; done
    python3 -m compileall -q -f backends
    python3 scripts/check_leaf_rules.py

[private]
test-commit:
    python3 scripts/check_sealed_inputs.py check-staged
    @just -f ~/ai-review-ci/justfiles/python.just -d . test-commit
    @scripts/check_committed.sh "$(git commit-tree "$(git write-tree)" -p HEAD -m 'Check selected index')"

[private]
test-push:
    #!/usr/bin/env bash
    set -euo pipefail
    refs=
    if [[ ! -t 0 ]]; then refs=$(cat); fi
    if [[ -z $refs ]]; then
        just -f ~/ai-review-ci/justfiles/python.just -d . test-push </dev/null
        scripts/check_committed.sh HEAD origin/main
    else
        AI_REVIEW_CI_PRE_PUSH_REMOTE="${AI_REVIEW_CI_PRE_PUSH_REMOTE:-origin}" \
            just -f ~/ai-review-ci/justfiles/python.just -d . test-push <<< "$refs"
        while read -r _ local_sha _ remote_sha; do
            [[ $local_sha =~ ^0+$ ]] && continue
            if [[ $remote_sha =~ ^0+$ ]]; then
                remote_sha=$(git merge-base "$local_sha" origin/main)
            fi
            scripts/check_committed.sh "$local_sha" "$remote_sha"
        done <<< "$refs"
    fi
    if [[ -z ${AI_REVIEW_CI_PRE_PUSH_REMOTE:-} ]]; then ai-review-ci repo-sweep; fi

[private]
conformance:
    #!/usr/bin/env bash
    set -euo pipefail
    if [[ -f /sage/.venv/bin/python3 ]]; then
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
    hide_git=(--tmpfs "$PWD/.git")
    if [[ -f .git ]]; then hide_git=(--volume "/dev/null:$PWD/.git:ro"); fi
    exec "$engine" run --rm --volume "$source_dir:$PWD" --workdir "$PWD" \
        "${hide_git[@]}" --tmpfs "$PWD/.specify" \
        "${CAS_IMAGE:-ghcr.io/dzackgarza/sage:develop}" python3 tests/conformance/run.py

[private]
test-ci:
    @echo "shared Python checks, manifest syntax, backend compilation and leaf rules"
    @just -f ~/ai-review-ci/justfiles/python.just -d . test-ci
    @just test
    @echo "no backend was started"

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

[doc("Check one pytest file, one exact case, or a backend with its qualified case.")]
[positional-arguments]
test-file BACKEND_FILE="" CASE="" *extra:
    #!/usr/bin/env bash
    set -euo pipefail
    usage() { echo 'expected backends/FILE.py tests/FILE.py::test_name or tests/FILE.py [test_name]' >&2; exit 2; }
    [[ $# == 2 ]] || usage
    if [[ $1 == tests/* ]]; then
        file=$1
        name=$2
        [[ -z $name || $name =~ ^[A-Za-z_][A-Za-z_0-9]*$ ]] || usage
        unset CAS_LEAF_BACKEND_FILE
    else
        [[ $1 =~ ^backends/[A-Za-z_][A-Za-z_0-9]*\.py$ && -f $1 && ! -L $1 ]] || usage
        if [[ $2 =~ ^[A-Za-z_][A-Za-z_0-9]*$ ]]; then
            while IFS= read -r match; do printf '%s::%s\n' "$match" "$2" >&2; done < <(
                grep -rlE --include='*.py' "^(async )?def $2[[:space:]]*\\(" tests | sort
            )
            usage
        fi
        [[ $2 =~ ^([^:]+)::([A-Za-z_][A-Za-z_0-9]*)$ ]] || usage
        file=${BASH_REMATCH[1]}
        name=${BASH_REMATCH[2]}
        export CAS_LEAF_BACKEND_FILE="$1"
    fi
    [[ $file =~ ^tests/([a-zA-Z_0-9-]+/)*[a-zA-Z_0-9-]+\.py$ ]] || usage
    [[ -f $file && ! -L $file && $(realpath "$file") == "$PWD/$file" ]] || usage
    limit=${CAS_TEST_TIMEOUT:-60}
    [[ $limit =~ ^([0-9]|[1-5][0-9])(\.[0-9]+)?$ || $limit =~ ^60(\.0+)?$ ]] || usage
    selector=()
    if [[ -n $name ]]; then selector=(--case "$name"); fi
    exec ai-test-focus --runner pytest --python "${CAS_TEST_PYTHON:-python3}" \
        --file "$file" "${selector[@]}" --timeout "$limit"
