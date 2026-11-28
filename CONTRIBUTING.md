# Contributing to lean-cas-dsl-leaves

The [kernel constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md) governs all category implementations.

- **INP001 — Blind to acceptance tests.** Leaves never import, read, or reference `cas-dsl` acceptance `.cas` files or `CasElaborator` source.
- **MTH001 — Zero leaf-authored mathematics.** Every operation ID and input form comes from `lean-categories` via `declared-ports.json` / `extension-ports.json`. Missing mathematics is an upstream `lean-categories` task.
- **ENG001 — Reuse established computations.** Use standard typed collections, exact arithmetic libraries, established algorithms and existing engine implementations. Do not invent an algebra system to wrap an existing computation.
- **ENG002 — Typed leaf implementation.** New leaf adapters use Rust and the released typed contract. Existing external engines may use any language. Run in the shared research environment; do not impose an engine-specific language or dependency on the kernel.
- **DAT001 — Consume supplied data.** Build engine values from supplied inventories, inclusions, parameters, and preceding lift outputs rather than recomputing canonical defaults.
- **DAT002 — Fail explicitly on unsupported inputs.** Never substitute a point or heuristic when a generalized domain or unowned opaque handle is unsupported.
- **DOC001 — Present tense rules.** Keep historical rationale in git commit messages rather than progress logs in Markdown.
