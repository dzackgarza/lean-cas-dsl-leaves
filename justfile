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

[doc("Run one test file or an exact case in that file.")]
test-file file case="":
    @ai-test-focus --runner pytest --python {{quote(env("AI_REVIEW_CI_TEST_PYTHON", home_directory() / "ai-review-ci/.venv/bin/python"))}} --file {{quote(file)}} {{if case == "" { "" } else { "--case " + quote(case) }}}
