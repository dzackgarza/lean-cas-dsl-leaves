# Contributing to lean-cas-dsl-leaves

The [kernel constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md) governs all category implementations. Work in the category's own [specification and research directory](specs/README.md).

- **INP001 — Blind to acceptance tests.** Leaves never import, read, or reference `cas-dsl` acceptance `.cas` files or `CasElaborator` source.
- **MTH001 — Use the accepted mathematical interface.** Use the released category signatures, port addresses and declared input/result forms generated from the actual typed lean-categories declarations. A version states supported computational domains without changing those declarations. Complete missing formal mathematics upstream. Bindings and exports communicate those interfaces; they are not mathematical authority.
- **ENG001 — Wire existing computations.** Select suitable existing CAS or mathematical-library routines and reuse the existing adapters. Bind each declared category port to the native engine API, adapting arguments and complete results. Compose existing routines for missing computations.
- **ENG002 — Use the engine's natural language.** Import the appropriate released binding or use the public protocol. Share codecs, dispatch and lifecycle handling through the contract owner. Keep native values and actual returned maps reusable across calls.
- **DAT001 — Consume supplied data.** Build engine values from supplied inventories, inclusions, parameters, and preceding lift outputs rather than recomputing canonical defaults.
- **DAT002 — Fail explicitly on unsupported inputs.** Never substitute a point or heuristic when a generalized domain or unowned opaque handle is unsupported.
- **DOC001 — Present tense rules.** Keep historical rationale in git commit messages rather than progress logs in Markdown.
