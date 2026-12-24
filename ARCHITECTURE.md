# Architecture: CAS computational leaves

The first part of this document describes what a leaf consists of and what it exchanges. The second part, from [Source map](#source-map) on, is an account of the implementation at one recorded revision.

## Position

```text
interface catalogue ─▶ contract: api/obligations, api/regions, api/routes, binding, scenarios
                                         │
                                         ▼
                    leaves.json (claims) + backends/<program> ──▶ native engine
                                         │
                                         ▼
                       typed requests and answers over the contract protocol
```

This repository depends on published files of the contract repository and on the engines. It depends on no Lean code and on no file of cas-dsl.

## Parts

| Part | Responsibility |
| --- | --- |
| `leaves.json` | the claims, the regions in progress, the extensions, the choices between two programs and the answers for parallel routes, with the command of each backend |
| `leaves.gap.json`, `leaves.mixed.json` | the same with GAP in place of Sage for finite and pointed sets, and with both |
| `backends/` | the programs: each decodes a request with the contract binding, calls the engine, and encodes the complete result |
| `tests/` | tests of the programs by their authors, and the runs of the contract scenarios |
| `scripts/check_leaf_rules.py` | the check of the backends against the rules of this repository, run here only |
| `audits/` | recorded outputs of `cas-peer audit leaves.json`, one for each category milestone of versions 2 to 5 |
| `contract.pin` | the revision of the contract repository that the manifest and the programs use |
| `specs/` | the features with their tasks, and the native research for each category |
| `docs/engine-survey.md` | the comparison of the engines |

## From a claim to an answer

1. A claim names an obligation, a region of its source category, the class of maps on which it acts, and the backend. The backend finds the function for a request from the operation that the request names; the file of the obligation lists its operations. [README.md](README.md#what-a-leaf-declares) lists the fields. The manifest has eight fields; `registrations` remains for operations that belong to no obligation. The older format 2, with registrations only, is still admitted.
2. `cas-peer audit leaves.json` admits the manifest or refuses it with a code and the position of the error. It does not start a program. For every obligation it divides the source category into the registered regions and prints each cell as `covered`, `in-progress`, `open`, `undetermined` or `empty`.
3. A request reaches a program only if its object lies in a claimed region. The program therefore does not test whether it is responsible, but it checks that the received data are well formed.
4. The answer contains every component of the result type. Values that cannot be written as data stay in the process and are represented by handles with a scope and a release.
5. A failure has one of the failure classes of the contract. A failure on a claimed input is a defect of the program.

A claim on the finite sets and a claim on the infinite sets do not include the maps between a finite and an infinite set, unless one claim contains both regions.

## Composition of leaves

Programs do not call one another and do not know of one another. Suppose that a sets program claims `046.nth` and a module program claims the coordinates of vectors with respect to a basis. A request for the element of ℤ² at a position then becomes a request for the pair of integers at this position, to the first program, followed by a request for the vector with these coordinates, to the second. Neither program contains code for the enumeration of modules. The theorem that this is the enumeration of the module belongs to lean-categories.

## Source map

Inspected repository: `dzackgarza/lean-cas-dsl-leaves`. Source revision: [`d6917c522bec6891d055cbc07401836c00b7af5b`](https://github.com/dzackgarza/lean-cas-dsl-leaves/tree/d6917c522bec6891d055cbc07401836c00b7af5b). Inspection date: 2026-12-11.

Provides executable Python adapters that register named computational operations over SageMath and GAP objects. leaves.json associates input forms and operations with backend command lines; each backend imports the shared cas_port binding, translates the selected wire data into native objects, calls its engine and encodes the result.

Repository-owned adapters and wire helpers delegate the service loop/protocol to the external leaf-contract binding and mathematics to Sage/GAP. The tree also includes deliberately failing backend specimens and category specifications. The manifest is inspected as executable configuration; feature prose is not treated as implementation.

This is a source-derived account of the implemented system. The source links are immutable. The model describes code structure and configured behavior; no application build, external service, or workload was executed for this documentation change.

### Navigation

- [Canonical LikeC4 model](docs/architecture/model.c4)
- [Generated diagrams and model navigation](docs/architecture/README.md)
- [Native JSON model](docs/architecture/model.json)
- [Tracked source ownership census](docs/architecture/source-files.csv)

### Entrypoints and composition

leaves.json declares eleven backend commands, all python3 with a backends/*.py argument, plus their operation/input registrations. Each script initializes its engine and calls imported cas_port.serve with its handler dictionary. The manifest consumer and process scheduler live outside this repository. [leaves.json](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/leaves.json); [backends/sage_backend.py](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/sage_backend.py); [backends/gap_groups.py](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/gap_groups.py)

### Subsystems and responsibilities

| Model element | Responsibility and owned state | Implementation |
| --- | --- | --- |
| `project.registry` — Backend and operation registrations | Names each backend executable/argv and associates released operation/input addresses with a backend. This is configuration consumed by an external caller, not a local routing daemon. State: The tracked manifest is the persistent registration configuration. | [leaves.json](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/leaves.json) |
| `project.bootstrap` — Engine import and process replacement | Attempts the requested Sage module imports; when unavailable, performs one guarded execve into /sage/.venv/bin/python3 if present and executable. Otherwise emits a diagnostic and exits. The compatibility environment-variable argument is not used to select an interpreter. | [backends/engine_python.py](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/engine_python.py) |
| `project.wire` — Structural data and finite graph codecs | Reads constructor descriptors, natural numeral parameters, retained carrier wrappers, explicit finite inventories and finite/typed graphs. Checks duplicate/domain/image framing and emits cardinal, optional-decision and finite-data constructors. These checks enforce data shape rather than mathematical laws. | [backends/wire.py](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/wire.py) |
| `project.carriers` — Named carriers and finite constructions | Groups the backend processes that adapt carrier cardinality/finiteness, powersets, products/coproducts/pullbacks, and reversal maps. Each remains an independently registered process. | [backends/sage_backend.py](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/sage_backend.py); [backends/gap_backend.py](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/gap_backend.py); [backends/sage_set_limits.py](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/sage_set_limits.py) |
| `project.carriers.named` — Named Sage and GAP carriers | Maps named sets to Sage parents and modular rings/modules to libgap domains; calls native cardinality/finiteness methods and handles supplied finite inventories. | [backends/sage_backend.py](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/sage_backend.py); [backends/gap_backend.py](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/gap_backend.py) |
| `project.carriers.powers` — Finite powerset adapter | Decodes nested powerset descriptors and supplied finite carriers, checks native finiteness before constructing Subsets, and calls its cardinality method. | [backends/sage_power_set.py](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/sage_power_set.py) |
| `project.carriers.limits` — Set limits, coproducts and retained projections | Builds finite Cartesian products and disjoint unions with encoded legs; filters finite product pairs for pullbacks. Infinite product outputs retain projection tokens in PROJECTIONS, and later apply invocations select a coordinate through the stored token. State: PROJECTIONS is process-local state mapping issued opaque projection tokens to coordinates. | [backends/sage_set_limits.py](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/sage_set_limits.py) |
| `project.carriers.reversal` — Finite reversal map adapter | Uses Sage Permutation for the selected Fin reversal; accepts a complete point invocation or graph and emits encoded point/graph results with zero/one-based conversion. | [backends/sage_fin_rev.py](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/sage_fin_rev.py) |
| `project.groups` — GAP groups and kernels | Decodes supported group/ring/unit descriptors and homomorphisms, calls libgap group constructors and native size/finiteness/abelianness/kernel methods, and encodes finite subgroup inventories and inclusion graphs. Infinite kernels retain a structural inclusion descriptor. | [backends/gap_groups.py](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/gap_groups.py) |
| `project.modules` — Module and discriminant adapters | Maps supported free modules/quotients to Sage parents for rank/cardinality. Uses Cartan matrices and native elementary divisors for the registered A-lattice discriminant operations, returning the declared cokernel/projection packet. | [backends/sage_modules.py](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/sage_modules.py); [backends/sage_discriminant.py](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/sage_discriminant.py) |
| `project.presentations` — Selected finite-field presentation maps | Decodes the supported polynomial-quotient presentations, elements and complete arrow endpoints; constructs the specified quotient-ring homomorphism; retains the selected generator translation and encodes coordinates of computed results. Also exposes native cardinality/finiteness for these parents. | [backends/sage_presentations.py](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/sage_presentations.py) |
| `project.bilinear` — Bilinear restriction result fields | Reads the actual supplied form and base-inclusion graph, calls Sage finite-set maps on the included points, and returns the four registered object/hom/forward/backward fields with explicit inventories and typed maps. | [backends/sage_bilinear_lift.py](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/sage_bilinear_lift.py) |
| `project.symbolic` — Symbolic, polynomial and calculus adapter | Contains several independently meaningful responsibilities in sage_symbolic.py: native-parent decoding, symbolic result encoding, operation dispatch and binder execution. | [backends/sage_symbolic.py](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/sage_symbolic.py) |
| `project.symbolic.codec` — Symbolic input and result lowering | Interprets number-system/ring descriptors, arithmetic and named maps into Sage parents/elements; encodes symbolic expressions, polynomial coefficients/monomials, algebraic values and retained element descriptors back into wire constructors. | [backends/sage_symbolic.py](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/sage_symbolic.py) |
| `project.symbolic.operations` — Polynomial, scalar and span operations | Registers handlers for complex projections/conjugation/absolute value, square root, polynomial degree/derivative/differential/change-ring/factors/roots, companion matrices, total degree, prime factorization, equality and span. invoke preserves the selected invocation context while applying native routines. | [backends/sage_symbolic.py](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/sage_symbolic.py) |
| `project.symbolic.binders` — Calculus binder adapter | Builds the symbolic function and variable from the selected binder request and calls Sage integral or limit routines; encodes the result through the same symbolic codec. | [backends/sage_symbolic.py](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/sage_symbolic.py) |
| `project.engineering` — Failure specimens and source checks | Carries alternate malformed/missing/unavailable/wrong leaf manifests and executable fixtures. Just/CI validate the production manifest, compile Python source and check that leaf code does not import the code or the tests of its callers; the setup recipe delegates external OpenMath installation. | [justfile](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/justfile); [.github/workflows/ci.yml](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/.github/workflows/ci.yml); [specimens/malformed/backend.py](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/specimens/malformed/backend.py) |

### Concrete execution and data flows

#### Registered backend invocation

An external consumer reads leaves.json and starts its selected Python command. require_engine imports a Sage module or re-executes once into the container interpreter. The backend installs its handler table through cas_port.serve. The handler decodes the supplied packet, invokes native Sage/GAP methods and returns a constructor-shaped result. This repository does not contain the caller selection implementation. [leaves.json](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/leaves.json); [backends/engine_python.py](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/engine_python.py); [backends/sage_backend.py](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/sage_backend.py); [backends/gap_groups.py](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/gap_groups.py)

#### Returned constructions and later map use

Finite set constructions return explicit cone/cocone legs and inventories. The countable-product path issues opaque projection tokens stored in PROJECTIONS for subsequent calls. The presentation and bilinear adapters preserve selected endpoints and actual graphs when encoding their result maps. [backends/sage_set_limits.py:op_product and project](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/sage_set_limits.py); [backends/sage_presentations.py:invocation_payload](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/sage_presentations.py); [backends/sage_bilinear_lift.py:map_output](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/sage_bilinear_lift.py)

### State, authorization, and process boundaries

The source owns adapter-level object decoding, result encoding and a process-local projection-token table. Native computation belongs to Sage/GAP; framed connection behavior belongs to the imported contract package. No application database, scheduler or network server is implemented by the leaf scripts. [backends/sage_set_limits.py](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/sage_set_limits.py); [backends/engine_python.py](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/engine_python.py); [backends/sage_symbolic.py](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/d6917c522bec6891d055cbc07401836c00b7af5b/backends/sage_symbolic.py)

### External dependencies

| Boundary | Responsibility outside the repository | Interface |
| --- | --- | --- |
| External cas_port binding | Owns the protocol server and point-invocation/value helper implementations imported by backend scripts. Its compatibility must be established by the actual deployed contract revision, not inferred from the import name. | Python import and serve() call |
| SageMath engine | Owns native parents, symbolic/polynomial algorithms, set constructions, permutations, matrix invariants and module computations. | Python APIs in Sage-capable interpreter |
| GAP through libgap | Owns group/domain constructors, homomorphisms and group computations used by GAP adapters. | Sage libgap Python interface |

### Source coverage and exclusions

The inspected Git tree contains **207 tracked paths**. The CSV assigns **25 implementation, configuration, build, or test paths** to one primary model element each. Cross-cutting calls and shared state appear as relationships in the model. A primary owner is an indexing decision; it is not a claim that the file has only one responsibility. The census is a coverage check, not a claim that every source line was semantically read.

| Classification | Tracked paths |
| --- | ---: |
| build-and-test | 11 |
| documentation | 178 |
| excluded | 4 |
| implementation | 14 |

#### Explicit exclusions

| Tracked path or prefix group | Count | Reason |
| --- | ---: | --- |
| `.specify/` | 1 | Category research and specification records are prose, not backend implementation. |
| `AGENTS.md` | 1 | Repository prose, authored content, translation catalog, or asset; not executable architecture source |
| `CONTRIBUTING.md` | 1 | Repository prose, authored content, translation catalog, or asset; not executable architecture source |
| `INTENT.md` | 1 | Repository prose, authored content, translation catalog, or asset; not executable architecture source |
| `README.md` | 1 | Repository prose, authored content, translation catalog, or asset; not executable architecture source |
| `specs/` | 177 | Category research and specification records are prose, not backend implementation. |

All tracked paths were classified before exclusions were counted. Generated source used by the implementation remains in the CSV with a generated role; authored corpora and generated data records are represented by their producer/consumer subsystem rather than expanded into diagram nodes.

### Regenerating the views

The canonical artifact is `docs/architecture/model.c4`. LikeC4 1.61.1 creates the checked-in Markdown/Mermaid and JSON exports. Run from the repository root with Node.js 22.23.3 or newer:

```sh
npx --yes likec4@1.61.1 validate --max-warnings 0 docs/architecture
npx --yes likec4@1.61.1 export markdown docs/architecture
npx --yes likec4@1.61.1 export json --pretty --skip-layout -o docs/architecture/model.json docs/architecture
```

When implementation changes, update semantic responsibilities, source links and relationship evidence first; then regenerate both native exports and the source ownership census.
