# Feature specification: the first backends, for finite sets and pointed sets

**Records:** [records/](records/) contains one file for each milestone, with every task. A task counts as done by its commit and its checks, not by this text.
**Interface:** [The public contract at the initial pin](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/tree/891460982693caaafcecc61059e03d1440166b63/api) supplies the wire forms. Each subsequent release uses the revision recorded in `contract.pin`.
**Authority:** [#11](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/11)

## Purpose

The backends of this feature compute with finite sets, maps between them, disjoint unions, products and sets with a chosen point. They are small on purpose. They show on simple mathematics that a backend can be written, tested and exchanged with the published interface as its only knowledge of the outside. The larger categories are built on the same interface.

In this text a *client* is any program that starts a backend and sends requests of the contract. A backend knows no particular client.

## Reading a checkout for the five leaf rules

A rule author needs to distinguish programs from helpers without starting a process or importing a backend. The checks share one reading of the checkout so that each sees the same source and the same assignment of operations. A fresh read after an edit needs no cache reset or running engine.

T032 reads `root/leaves.json`. T012 later extends the rules to all root manifests matching `leaves*.json`. Given a repository root and the text of the exported `api/declared-ports.json`, `read_tree(root, declared_ports)` returns the following information.

- Each `backends/*.py` file has its original text and parsed syntax, keyed by sorted relative path. A helper is available for inspection even when no entry starts it.
- Each manifest entry names exactly one of those paths among its arguments. Options such as `-B` do not change the match. For each started path, in sorted order, the caller gets all the entry names that start it.
- Registrations keep their manifest order and identify the operation, input and backend. A declared name is a string value of `id`. The reader visits every nested object and list, even when it is itself the value of `id`. For example, `{"id": [{"id": "inside"}, {"id": 3}]}` contributes only `inside`.

In the [T032 example](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/bd32c9d1f349b59edb99edf442bb9640ea2fda95/specs/089-core-transport-witnesses/records/v1.1.md#L68-L193), `changed_tree()` gives two started programs and a third source, the codec. Pointing both entries at alpha gives one started path with two names. Zero or multiple matching arguments raise `ValueError` naming the entry. A registration for an unknown backend raises `ValueError` naming that backend. After fixing the manifest, the caller reads it again. The original snapshot stays unchanged.

This follows Python's [syntax-only parse](https://github.com/python/cpython/blob/0fb18b02c8ad56299d6a2910be0bab8ad601ef24/Lib/ast.py#L33-L52) and [JSON document reader](https://github.com/python/cpython/blob/0fb18b02c8ad56299d6a2910be0bab8ad601ef24/Lib/json/__init__.py#L299-L359). The individual rules interpret these data. T010 runs the five checks together.

## Which file uses another backend?

The first rule gives a leaf author the two files to check when a backend bypasses the contract (FR-001). On the [example checkout](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/4c8c93a8babaeade3022717062b16625d1c8aa42/scripts/leaf_rules/example.py), `rule1.findings(changed_tree())` returns `[]`. Alpha may use its codec. Add `import beta` inside the codec and read the checkout again. The sole result is `rule 1: backends/codec.py uses backends/beta.py`. Removing that import or making the codec unreachable clears the finding. The [T033 cases](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/4c8c93a8babaeade3022717062b16625d1c8aa42/specs/089-core-transport-witnesses/records/v1.1.md#L402-L489) fix the interface and the example edit for T010.

Start at the distinct program paths in the manifest and follow references through any number of helpers. Inspect each reachable source once, even in a cycle. For a different file `backends/b.py`, count `b` as a component of a module or imported name before aliasing, including in relative imports. Also count a string equal to `b` or containing `b.py`. Report a pair only when that source directly names a manifest program, including a helper that refers back to its caller. Return one message per pair, sorted by source and then target. With no programs the list is empty. Reusing the same tree gives the same result and leaves it available to the other rules.

A [text search](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/4c8c93a8babaeade3022717062b16625d1c8aa42/justfile#L16) would count comments. Python's [module finder](https://github.com/python/cpython/blob/0fb18b02c8ad56299d6a2910be0bab8ad601ef24/Lib/modulefinder.py#L390-L456) consults installed packages and misses the string cases. Use [ast.walk](https://github.com/python/cpython/blob/0fb18b02c8ad56299d6a2910be0bab8ad601ef24/Lib/ast.py#L369-L380) on the supplied syntax to see inside function bodies without importing or running any backend. The reader checks the input first. T010 owns the combined report and exit status.

## Which registration or line needs a correction?

The leaf author checks the published names and the independence of the source before offering an operation (FR-001, FR-006). The [two checks](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/7c43326a01f51299c10e6f8373bfde37bddca3de/specs/089-core-transport-witnesses/records/v1.1.md#L494-L595) take the same tree as the first rule. Each returns an empty list on the [unchanged example](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/7c43326a01f51299c10e6f8373bfde37bddca3de/scripts/leaf_rules/example.py#L10-L43). Correct the manifest or the source, read the tree again and repeat the check. T010 reports the results.

- `rule2.findings(tree)` looks up each operation and input in the declarations. The name ends at the first `#` or at the end of the identifier. Thus `op.lift#obj` uses `op.lift` and `op.lift.obj` needs its own declaration. Changing the first input to `obj.bag` gives `rule 2: obj.bag is not declared by the contract`. Report each distinct undeclared identifier once in sorted order, retaining its entire suffix. A missing declaration goes to the contract author.
- `rule3.findings(tree)` compares each started file's handler keys with the operations registered for all backend names that start it. Use the full operation including its suffix. In the [Sage table](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/36928110ee87bb0eec57edc3ee6aa93e0e367694/backends/sage_bilinear_lift.py#L148-L154) one public name serves several different keys. Read the final positional argument of `serve` or `module.serve` from the syntax tree without running the source. Accept a dictionary display or a constant naming one. A module constant has one assignment in the file, at top level. Resolve strings, such constants and their sums, rejecting cycles. Report unregistered keys first, then unreadable keys by line, then missing operations. Sort names within each group. For an unpacking use the line of the unpacked expression, and for an unreadable table the line of the call. An unknown key could supply a missing handler, so omit the missing group for that file if any key or table is unreadable. Iterate `tree.backends` in its supplied order. The [reader](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/36928110ee87bb0eec57edc3ee6aa93e0e367694/scripts/leaf_rules/tree.py) sorts the started paths, so reversing the manifest entries still reports alpha before beta. Keep the [fixed messages](records/v1.1.md#t035-leaf-rule-3-handlers-and-registrations-agree).
- `rule4.findings(tree)` extends the [literal search](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/7c43326a01f51299c10e6f8373bfde37bddca3de/justfile#L14-L16) to all five names. Search the original text of every source, even an unused helper. Comments and docstrings count. Report each occurrence of `CasElaborator`, `tests/acceptance`, `tests/core`, `tests/fixed` and `tests/generated` in file order, then line order, then left to right. A mention of `tests/scenarios` causes no finding. Adding `# tests/core` to the first line of the codec gives `rule 4: backends/codec.py:1 names tests/core`. Repeating the name on that line gives the same message twice.
- `rule5.findings(tree)` checks every source, including helpers, for channels outside the contract. Report the first module component for imports rooted at `socket`, `multiprocessing`, `pickle` or `shelve`, calls to `write_text` or `write_bytes`, and opens for writing. A mode containing `w`, `a`, `x` or `+` writes. For plain `open` use `mode` or the second argument. Flag a nonconstant mode, but allow the [default read](https://docs.python.org/3/library/functions.html#open). For a method such as [Path.open](https://docs.python.org/3/library/pathlib.html#pathlib.Path.open) use `mode` or the first nonempty string of mode letters (`rwaxbt+`) among the first two arguments. Flag only a constant write mode there. Use the method name or `open` in a file finding. Exempt a file call whose path contains a temporary name. For an open method consider both the receiver and the first argument. Start with `tempfile` and names imported from it. Include each name bound by assignment or `with` from an expression containing such a name until the set stops growing. Per file report `rule 5: <path>:<line> uses <name>` once per line and name, sorted by line then name.

### Does every registration have a handler?

On the [example](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/36928110ee87bb0eec57edc3ee6aa93e0e367694/scripts/leaf_rules/example.py#L37-L46), `rule3.findings(changed_tree())` returns `[]`. Replace `LIFT + "#obj"` with `LIFT` in beta. The author sees both sides of the mismatch, in this order.

```text
rule 3: backends/beta.py handles unregistered op.lift
rule 3: backends/beta.py has no handler for op.lift#obj
```

With `lift(LIFT)` as the key the only finding is `rule 3: backends/beta.py:10 handler key is not constant`. Restore the original suffix and check again to get `[]`. The [parsed dictionary](https://docs.python.org/3/library/ast.html#ast.Dict) distinguishes unpacking from ordinary entries. Text search would miss sums and match unrelated dictionaries. Importing a backend would execute the file being checked.

### Does a backend write a value outside the contract?

In the [example](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/9777c111998ed7c86c879b2b657c28323a5acc3a/scripts/leaf_rules/example.py#L23-L46), alpha writes to a temporary file and beta returns its argument. Rule 5 reports nothing. Put `open("/data/value", "w").write(str(value))` before beta's return. The result is `rule 5: backends/beta.py:7 uses open`. Remove the write and pass the value through the return to clear the finding.

A text search cannot tell whether the path came from a [temporary directory](https://docs.python.org/3/library/tempfile.html#tempfile.TemporaryDirectory). Inspecting the syntax lets the author check a helper without executing a suspect write. An empty result means no use matched the rule after the temporary path exemption. It gives no guarantee about arbitrary code.

### What a contributor sees at commit

[T010](records/v1.1.md#program) replaces the commit search with `python3 scripts/check_leaf_rules.py`. An ordinary check inspects the repository containing the script from any working directory. With `--contract DIR` it reads `DIR/api/declared-ports.json` directly. Otherwise it reads the revision in `contract.pin` and tries [git show](https://git-scm.com/docs/git-show) when the sibling checkout exists.

```text
git -C ../lean-cas-dsl-leaf-contracts show <pin>:api/declared-ports.json
```

This reads the committed object even if the working copy has edits. If the checkout is absent or the command fails, read `.cache/declared-ports/<pin>.json`. On a cache miss fetch the export once from the pinned raw GitHub URL with a 30 second timeout and save it there.

Print every finding on its own line in rule order 1 through 5 and exit 1. On success print `leaf rules: <n> backends, <m> registrations, 0 findings` with counts of started files and registrations, and exit 0. An error such as a missing input propagates as an exception. It cannot yield a clean result.

With `--self-test` use only the built-in example. This mode reads neither the repository nor the contract and makes no network requests. The unchanged tree must have no findings. Each mutation must give exactly its one stated message across all five rules. Print `leaf rules self-test: expected <list>, found <list>` for every difference using Python list notation and exit 1 on any difference. With no differences across the unchanged example and seven mutations, print exactly `leaf rules self-test: 8 cases ok` and exit 0.

A contributor who imports `sage_modules` in `backends/sage_symbolic.py`
and advances the task sees
`rule 1: backends/sage_symbolic.py uses backends/sage_modules.py`.
The [old search](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/1752bfe2da866ef97aff6b312e86b89832c2e477/justfile#L14-L22)
would miss that dependency. Remove the import and request the construction
through its declared operation. On the [original manifest](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/1752bfe2da866ef97aff6b312e86b89832c2e477/leaves.json)
the private check then reports `leaf rules: 11 backends, 115 registrations, 0 findings`.
As with [Git's exit-code option](https://git-scm.com/docs/git-diff#Documentation/git-diff.txt---exit-code),
the result tells the caller whether a difference was found. No backend starts. A clean result establishes only the five source rules.

## Inputs and results of the finite witness

The mathematical author defines the objects, maps, domains, laws and composites.
The contract author gives their addresses, dependent input and output types,
wire forms and lifetimes. The native author binds existing routines on the
admitted domain and declares each region actually served. The language owner
evaluates the public compositions and independently fixes and checks the
literal statements. Each owner decomposes its own obligations into local
tasks with provider edges before implementation. A missing public operation
goes back to that owner. The leaf author receives the public interface alone.
A protected statement's publication is a prerequisite, never an input to a
handler.

The following requirements describe the native side of the
[finite witness](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/7fb723b/specs/089-core-transport-witnesses/spec.md#exact-purpose-and-domain).
We assume finite sets with arbitrary admitted labels, including the empty set
and the singleton, all total finite maps and chosen points of nonempty sets.
This is enough to distinguish the uses of the same carrier below. The
[formal revision inspected in research](https://github.com/dzackgarza/lean-categories/tree/3696e73a0dcaa13a6dcb2dbbf5dd163d93b93787)
is a reference for that work. Each release must identify the actual compatible
formal and contract revisions it consumed. Generated declarations and a
successful handshake alone establish no computation.

A label identifies an element of its actual extent. Two sets of different
symbols of the same size are different objects. The
[consumer, T205 and T206](https://github.com/dzackgarza/cas-dsl/blob/618af73de11c818457d2d49fb503768ff6b8e537/specs/001-categorical-research-language/records/v1.4.md#L300-L370)
checks endpoints before it transports a symbol set along its enumeration.
For enumerations e of X and d of Y, the graph sent for f from X to Y is
the graph of d⁻¹ ∘ f ∘ e. Decode the result along d. In particular, changing
an enumeration changes the positions of the same points. Keeping only
cardinalities would lose the maps and chosen points. The contract has no
operation to send a symbol set. Both engines must support every such
transport, including the empty graph, through the published forms.
The consumer checks the original labels in `maps-labels.cas`. No backend
consults a private table of names.

### Public operations

A description, nested constructor, graph or live value can supply an input of
the declared type. A constructor consumes public results at their actual
parameters, with no ancestry, private recipe or saved initializer. A returned
object obeys the same operations as a fresh input. Representations may use
different orders internally. Compare public values and maps at the selected
endpoints, independently of the allocation of a handle.

* Cardinality sends `Fin n` to `finite(n)` for natural n, including 0,
  and the naturals, positive naturals, primes, integers and rationals to
  `aleph0()`. A negative size and a request for the reals in this result
  type give errors. For finite Core(Sets), compute the actual extent and
  count. Check both inverse equations of a proposed isomorphism, return
  both maps and send the isomorphism to the common finite cardinal.
* A graph gives one image in the target for every source element. Reject
  missing, duplicate and out-of-range entries. The empty graph is the
  unique map from the empty set. Supply identity, composition, evaluation
  and pointwise equality at common endpoints. Composition requires the same
  middle set, even when two candidate sets have the same cardinality.
  For an arrow object return source, target and map. For a square check
  both composites for equality and return its two side maps.
* Return the selected coproduct S(X,Y), its injections and the copair
  [u,v] for maps to a common target. Composing with each injection must
  recover u and v respectively. Return the selected product P(X,Y), both
  projections and the pair ⟨a,b⟩ for maps with a common source. Composing
  with the projections recovers a and b. Pairing the projections gives the
  identity. For sizes m and n the public ranks of injections are i and
  m+j, and the pair (i,j) has rank i·n+j. Both constructions allow empty
  factors. Return all these maps for later application and composition.
* Keep a pointed object (X,x) with x from the singleton to X. Return its
  point, carrier and the underlying map of a pointed arrow. Accept
  f:(X,x) → (Y,y) precisely at the indicated endpoints with f ∘ x = y.
  Free pointing uses S(X,1) with the right injection. On maps it uses
  the coproduct of f and the singleton identity, at the public endpoints of
  f. Forgetting uses the underlying object and arrow. The pointed product
  pairs the selected points on the product of the underlying carriers.
  An arbitrary pointed carrier supplies no cone. These constructions and
  the sum and product actions are composites of public primitives.
* For the fixed coslice take K = S(1,1) with points i₀ and i₁. Return
  the structure map q:K → X and X. Accept a map u to (Y,q′) exactly
  when u ∘ q = q′. For X = S(K,1) and q the left injection the endomap
  [q,q ∘ i₀] has images 0,1,0 and fixes q. Direct forgetting and the two
  routes through points q ∘ i₀ and q ∘ i₁ agree on the entire carrier
  and underlying endomap. The two pointed results differ at their selected
  points. Compare the objects and every image of the arrow.

### Asking for the size of a set at the initial pin

A caller starts the command listed for the operation and the receiver.
After the ready frame it can ask for the size of Fin 3, then ℤ and ℚ
in the same process. The first answer is `finite(3)` and both later
answers are `aleph0()`. The [Sage comparison](../002-core-sets/research.md)
and the [binding example](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/891460982693caaafcecc61059e03d1440166b63/api/wire-examples.md#L461-L474)
explain the two inputs to this answer. Sage supplies the size. The
declared domain tells us whether its infinity means countable infinity.
For the reals the same infinity does not justify that answer. The caller
gets the error, can correct a request and can continue using the service.

[Unit 7](records/v1.2.md) must give the same answers and refusals from
the checkout and the installed package. The old handler passed the whole invocation to the set constructor.
Calling the constructor directly skips the envelope and the packaged
wire helper. That check would miss both a wrong receiver and a missing
compiled helper. The workflow
therefore sends the same thirteen requests to each real process. It
builds and tests the package in one fresh image instance. Each run
must report thirteen successes and zero mismatches. An empty run fails
even when the process exits successfully. The
[conformance suite](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/11#issuecomment-8176405532)
is private because it runs all cases and may prepare the contract.
The author can still select a single test file or case while editing.

### Wire and lifetime

At the [initial pin](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/891460982693caaafcecc61059e03d1440166b63/api/wire-examples.md)
the cardinality method has one application without parameters and the
declared receiver. T013 migrates the pin and handler together to the
published contract 002 T010. In `cas-computation/3` the backend announces
`ready` with contract, version and features, accepts `hello` and acknowledges
it. Each request names protocol 3, a natural `request_id`, `op`, `input`,
`args` and `scope_id`. Cardinality takes the set itself. No protocol-2
method envelope, guessed alias or alternate receiver is accepted. Keep
the other negotiated facility grammars, framing, structured results,
callable maps, opaque references, scoped retention and discard. A reply
echoes the protocol and request identity. An `ok` reply supplies the
declared inline result or an opaque token for the exact live result.

FR-006 distinguishes the reason for refusal from the wire status.

* A complete invalid frame, bad negotiation, ill-formed value or wrong
  reply identity is `malformed`. This includes a returned map missing
  its required endpoints.
* A well-formed argument that fails a mathematical hypothesis is
  `invalid`. Examples include a graph missing an image, a false inverse
  equation, different middle sets for composition, an empty set offered
  for pointing and a map that moves the distinguished point. Require
  `invalid` for the [second engine](records/v1.16.md) and the
  [independent source](records/v1.18.md). The caller reports
  [refused invalid](https://github.com/dzackgarza/cas-dsl/blob/618af73d/specs/001-categorical-research-language/roadmap.md#L239-L261).
  Preserve the raw status `error` in the [initial cardinality cases](records/v1.2.md)
  and where the [Sage migration and map cases](records/v1.4.md) and
  [pointed constructors](records/v1.5.md) explicitly require it.
  That status alone cannot classify a failure. Preserve the actual
  cause and distinguish a failed hypothesis from an ill-formed argument.
* An absent operation yields `unsupported` naming that operation, meaning
  `noImplementation`.
* A missing engine, engine failure or lost connection before a complete
  reply is `unavailable`. Report the environment or engine failure separately.
  A well-formed but wrong mathematical result fails correctness.

A failed request retains no partial result and leaves earlier valid results
usable. Discarding a request invalidates its returned references alone.
Refuse foreign, expired and pre-restart tokens. To transfer a finite map,
read the two extents and every image through the public operations, then
construct the graph in the other process. A raw token cannot cross owners.

### Independent qualification

[Before the initial freeze](research.md#freeze-and-extension-trials),
independent authors may prepare an extension in isolation. Its implementation
and new declarations must stay outside the initial pin and the baseline
consumer. T168 freezes the actual core, contract and existing leaf before
the CAP trial. Preparation confers no qualification and makes no choice
for the later post-B trials.

The fixed controls C10, C11 and C12 check respectively a mixed-engine
continuation, the pointed diagonal and the arrow category on unchanged
backends. They do not stand in for independent choices. After the compatible
base B is frozen in T182, independent authors choose the derived construction
C16 and new source C17. T183 fixes their protected sources. T030 pins the
base contract before T006 publishes. T031 pins the published additions
before T007. Only the public additive formal declarations and published
contract projections reach the implementer. C16 adds no primitive. For C17
add only genuine new-source primitives and claims. Inherited operations
use generic transport. No accommodation edit to B, old providers, consumers,
fixtures, codecs, contract or kernel is admissible.

T008 independently verifies the candidate tuple against the exact tested base
plus allowed additions in a fresh checkout before cas-dsl T184 runs the
independent trial. T184 checks that the trial left the published leaf revision
and its meaning unchanged. The [final record T172](research.md#owner-handoffs-and-full-downstream-work)
consumes both checks.
Compare immutable revisions, manifests and executable and semantic identities.
A change affecting meaning, selection, invocation, retention or any tested
provider or consumer requires corrected qualification, a fresh freeze, fresh
independent choices and new source fixation. A mechanical publication change
requires evidence that all tested identities are preserved. Under
[#11](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/11) later
complete category versions follow version one. This witness closes no full
category. All implementation and proof obligations remain with their owners.

## User scenarios

### User Story 1 — Use a returned map (Priority: P1)

A client asks for a finite set, a map, a disjoint union or a product, and uses the returned values as arguments of the next request.

**Independent test:** the contract scenarios of the registered requests, run against the started process.
**Acceptance scenario:** for f = {0 ↦ 1, 1 ↦ 0} and g = {0 ↦ 0, 1 ↦ 1, 2 ↦ 0} the returned composite f ∘ g has the values 1, 0, 1. The projections of a product and the universal map into it are maps that later requests accept.

### User Story 2 — Keep the chosen point (Priority: P1)

A client builds the set {0, 1} once with the point 0 and once with the point 1.

**Independent test:** `tests/public_contracts/test_core_transport.py`.
**Acceptance scenario:** the exchange of 0 and 1 is a map from the first pointed set to the second one. The identity of {0, 1} is refused for the same two pointed sets, because it does not send the point 0 to the point 1.

### User Story 3 — Exchange the engine (Priority: P1)

A person who deploys the backends chooses for each operation whether Sage or GAP computes it.

**Independent test:** the same tests with the manifests `leaves.json`, `leaves.gap.json` and `leaves.mixed.json`.
**Acceptance scenario:** all three manifests give the same values. No program contains the name of the engine that another program uses.

### User Story 4 — Add an operation without a change of older code (Priority: P2)

A new construction is published after the backends were written. If it is composed of operations that are already served, no backend changes. If it needs a new operation, one function and its claim are added.

**Independent test:** the difference between the revision before the addition and the one after it.
**Acceptance scenario:** compare the published T006 and T007 revisions in a
fresh clone. T031 changes the contract pin to the compatible publication.
T007 adds only the new source primitives and claims. It may insert a comma
where the manifest needs a separator. All prior entries keep their values.
No earlier implementation, binding, fixture, codec or consumer changes.

### Edge cases

The empty set and maps from it; the empty product, which has one element; two different points of one set; a map that does not preserve the point; a reference to a value of another process, or to a value that was released; an operation or an object that no backend serves; an engine that is not installed.

## Requirements

- **FR-001** Every argument of a request is a value of the contract or a value that an earlier request returned. No backend needs data that another backend keeps for itself, and no backend starts or imports another one.
- **FR-002** Free pointing and forgetting the point are composites that the formal library publishes. A backend serves the operations in them and has no function for a composite.
- **FR-003** The maps of a product, of a disjoint union and of their universal properties are returned as values that every later request accepts, within the lifetime that the contract defines.
- **FR-004** Sets and maps of Sage and of GAP satisfy the same tests at the same public interface. The choice of the engine is data in a manifest.
- **FR-005** A construction that is derived from served operations needs no new claim and no new line of a backend.
- **FR-006** Distinguish a protocol violation, a malformed value, an invalid mathematical input, an unsupported request and an unavailable engine. When the classification is `malformed`, preserve whether the protocol or the value was at fault. None of these failures returns a value.
- **FR-007** A new operation is added by a new function and a new claim. Older functions and older claims stay unchanged.
- **FR-008** Before the independent trial, a fresh clone compares the candidate revision with the revision before the additions. After the trial, cas-dsl T184 compares the final published leaf revision and its tested identity with that candidate. Both checks exercise the actual tuple.

- **FR-101** This feature carries the original
  [feedback-loop FR-001](../000-feedback-loop/spec.md#requirements) for T042.
- **FR-102** This feature carries the original
  [feedback-loop FR-002](../000-feedback-loop/spec.md#requirements) for T042.
- **FR-104** This feature carries the original
  [feedback-loop FR-004](../000-feedback-loop/spec.md#requirements) for T042.
- **FR-106** This feature carries the original
  [feedback-loop FR-006](../000-feedback-loop/spec.md#requirements) for T042.

## Success criteria

- **SC-001** Every contract scenario of a claimed request passes for each manifest that claims it.
- **SC-002** Replacing the engine changes a manifest and no program. The diagonal of a pointed set and the category of arrows of pointed sets are computed by both engines on unchanged backends.
- **SC-003** For each published revision the release document lists every claim with its region, and all of them have run on that revision.
- **SC-004** From a fresh clone, the [T008 candidate comparison](records/v1.18.md#t008-verify-the-candidate-revision-against-the-published-core) establishes the permitted additions and pin change across the entire published tree. Cas-dsl T184 establishes that the independent trial made no further change to the tested leaf tuple. Reject any other change to the frozen base.
- **SC-101** This feature carries the original
  [feedback-loop SC-001](../000-feedback-loop/spec.md#success-criteria) for T042.
- **SC-102** This feature carries the original
  [feedback-loop SC-002](../000-feedback-loop/spec.md#success-criteria) for T042.

SC-003 applies to every published backend revision, starting with T009.
For each manifest the release document identifies each claim, host, region,
arrow coverage and backend. Include the scenario and observed result
for each claimed region. Record open and in-progress regions separately.
Match the evidence to the pinned inputs and revision that actually ran.
A missing or unexercised claim, a failed scenario or evidence from another
revision leaves the release incomplete. The five rules alone publish no
computational claim.

## Tasks and milestones

This table summarizes [the task document](tasks.md), which controls order and state.

| Task | Content | Milestone |
| --- | --- | --- |
| T032 | The reader of files and manifest for the leaf rules | v1.1 |
| T037, T038, T039 | Reader description, qualification order and verification of the affected paths | v1.1 |
| T033 to T036 | The leaf rules 1 to 5, one file for each | v1.1 |
| T040 | The distinction between a declaration name and a complete handler key | v1.1 |
| T041 | Preserve the large subset case and identify the handler changes | v1.1 |
| T010 | The five rules for a leaf, checked at each commit | v1.1 |
| T009 | Cardinality through the contract; the compiled package | v1.1 |
| T013 | The published protocol for the cardinality backend | v1.4a |
| T001 | Finite sets and maps in Sage | v1.4a |
| T002 | Disjoint unions and products in Sage | v1.4a |
| T003 | Pointed sets in Sage | v1.4a |
| 091 T032 (original T012) | Lifetime and transfer of returned values | v1.14 |
| T004, T011 | The same operations in GAP; three manifests | v1.16 |
| T005 | Derived constructions on unchanged backends | v1.18a |
| T030, T006 | Pin the base contract and publish | v1.18a |
| T031, T007 | Pin the additions and serve the new source | v1.18b |
| T008 | Verify the candidate tuple before the independent trial | v1.18b |
| T042 | Run the original feedback-loop T004 CI acceptance on the qualified backend tuple | v1.18b |

T042 carries the original [feedback-loop T004](../000-feedback-loop/records/v1.18.md)
obligation and acceptance. The issue #10 record remains its source. The
larger outcome here includes both additive backend behavior and the CI
qualification of the published tuple.

The feature [000](../000-feedback-loop/spec.md) gives the command for one test case and the checks at commit and push; its v1.4 work precedes T013 within the finite-set delivery.

## What this feature does not claim

It does not implement the whole category of finite sets, and no text calls a category finished because these operations run. An operation that no claim covers is reported as open by the audit of the contract.
