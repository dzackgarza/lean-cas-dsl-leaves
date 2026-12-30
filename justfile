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
    python3 scripts/check_sealed_inputs.py check-staged
    @just -f ~/ai-review-ci/justfiles/python.just -d . test-commit
    @just test

[private]
test-push:
    @just -f ~/ai-review-ci/justfiles/python.just -d . test-push
    @just test
    @just conformance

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
    exec "$engine" run --rm --volume "$source_dir:$PWD" --workdir "$PWD" \
        --tmpfs "$PWD/.git" --tmpfs "$PWD/.specify" \
        "${CAS_IMAGE:-ghcr.io/dzackgarza/sage:develop}" python3 tests/conformance/run.py

[private]
test-ci:
    @just -f ~/ai-review-ci/justfiles/python.just -d . test-ci
    @just test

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

[doc("Run one exact pytest case against a selected backend file.")]
[positional-arguments]
test-file BACKEND_FILE="" CASE="" *extra:
    #!/usr/bin/env bash
    set -euo pipefail
    usage() { echo 'expected backends/FILE.py tests/FILE.py::test_name' >&2; exit 2; }
    [[ $# == 2 && $1 =~ ^backends/[A-Za-z_][A-Za-z_0-9]*\.py$ && -f $1 && ! -L $1 ]] || usage
    if [[ $2 =~ ^[A-Za-z_][A-Za-z_0-9]*$ ]]; then
        while IFS= read -r match; do printf '%s::%s\n' "$match" "$2" >&2; done < <(
            grep -rlE --include='*.py' "^(async )?def $2[[:space:]]*\\(" tests | sort
        )
        usage
    fi
    [[ $2 =~ ^(tests/([a-zA-Z_0-9-]+/)*[a-zA-Z_0-9-]+\.py)::([A-Za-z_][A-Za-z_0-9]*)$ ]] || usage
    file=${BASH_REMATCH[1]}
    name=${BASH_REMATCH[3]}
    [[ -f $file && ! -L $file && $(realpath "$file") == "$PWD/$file" ]] || usage
    limit=${CAS_TEST_TIMEOUT:-60}
    [[ $limit =~ ^([0-9]|[1-5][0-9])(\.[0-9]+)?$ || $limit =~ ^60(\.0+)?$ ]] || usage
    export CAS_LEAF_BACKEND_FILE="$1"
    exec ai-test-focus --runner pytest --python "${CAS_TEST_PYTHON:-python3}" \
        --file "$file" --case "$name" --timeout "$limit"
