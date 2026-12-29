# Milestone v3.118: Sage serves the nine additions, and GAP a second Smith form
Deliverable: A published revision that computes with quandles, Heisenberg groups, double covers, disjoint families and lifts, and in which the Smith form can be taken from Sage or from GAP.
Inspect: `python3 -m pytest -q tests/conformance/test_additions.py -k heisenberg -s` prints `(1,0,0)·(0,1,0) = (1,1,1)` and `(0,1,0)·(1,0,0) = (1,1,0)` modulo 2; `python3 -m pytest -q tests/conformance/test_smith_exchange.py -s` prints the transformations of both programs for one matrix, which differ, and the common diagonal 2, 2, 156.
Acceptance: just test-ci

The mathematics of the additions is stated in the [specification](../spec.md). The programs of the baseline stay as they are. The authors of T001 and T002 work from the obligation pages in `api/obligations/`, from the scenarios and from the role document `docs/roles/leaf.md`. The statements of cas-dsl in `tests/additions/` are not opened for this work.

## T004: Pin the contract revision with the nine additions
Role: integration
Agent: weaker
Budget: 0.5h
Prerequisites: lean-cas-dsl-leaf-contracts 007 T501, lean-cas-dsl-leaves 000 T611
Paths: contract.pin
Requirements: FR-002
Catalogue items: none, infrastructure
Proves: the authors of the programs read one published interface

Before backend work in milestone v3.118, the integrator verifies the held suite and records its receipt. Required test commits from dzackgarza/cas-dsl#31: T001 uses T181, T373, T374; T002 uses T374.

### Write
`contract.pin`: the commit of lean-cas-dsl-leaf-contracts 007 T501. No program and no line of `leaves.json` changes.

### Accept
- `just conformance` ends with `mismatch 0`.
- `just test-push` exits 0 on the outgoing commit.

## T001: Compute the primitive operations of the nine additions with Sage
Role: leaf
Agent: frontier
Budget: 4h
Prerequisites: T004
Paths: backends/sage_additions.py, leaves.json, tests/conformance/test_additions.py
Requirements: FR-001, FR-002, FR-003, FR-006
Catalogue items: none, infrastructure
Proves: new mathematics is served by a new program next to unchanged ones

### Write
`backends/sage_additions.py` starts like the other Sage programs, with `require_engine` and `serve`, and reads the descriptions of sets, groups and rings with `backends/wire.py`. It has one function for each operation that `api/` marks as primitive among the nine additions. An operation that is marked as derived gets no function, also when the table lists it.

| Operation | Computation |
| --- | --- |
| x ◃ y in the dihedral quandle of order n ≥ 1 | (2x − y) mod n |
| x ◃ y in the conjugation quandle of a finite group | `x*y*x^-1` in the Sage group; the trivial quandle returns y |
| a map f of finite quandles, given by its values | for all pairs (x, y) in lexicographic order compare f(x ◃ y) with f(x) ◃ f(y); at the first difference refuse as `invalid` with this pair |
| all maps Q → R of finite quandles | closure of a generating list of Q under ◃ and under the inverse of the left translations, found greedily in the order of the positions; for each choice of images of the generators extend along the closure and test all pairs; the result in lexicographic order of the lists of values |
| product and inverse in the Heisenberg group of b : A × B → C | (a+a′, b+b′, c+c′+b(a,b′)) and (−a, −b, −c+b(a,b)) |
| base change of a double cover of a finite set along f : Y → X | the pairs (y, e) with f(y) = π(e), in lexicographic order, with the involution of the second component |
| sections of a double cover of a finite set | the choices of one of the two points over each x, in lexicographic order; for the empty set the one empty choice |
| the index of x in a finite family of finite sets | first test that the family is disjoint; two sets with a common element are refused as `invalid` with the two indices and the element; then the index of the set that contains x; an x in no set is refused as `invalid` |
| the index of n in the family {n ≥ 1 : 2ⁱ divides n, 2ⁱ⁺¹ does not} | `ZZ(n).valuation(2)` for n ≥ 1; 0 is refused as `invalid` |
| the lifts of h : A → B along q : E → B, all three groups finite | for each generator of A the elements of E over its image under h; for each combination the homomorphism if the relations of A hold (`A.hom(images)` of Sage, whose `ValueError` ends this combination); the result in lexicographic order of the lists of values |

`leaves.json` gets the backend `sage-additions` and, for each function, a claim with `inside` equal to the finite region of the host, or `all` where the page names one region. For a claim on a category with maps, `arrows` is `all` where the function computes the action on the maps, and `none` otherwise.

`tests/conformance/test_additions.py`:

- `test_scenarios`: the nine files of `tests/scenarios/additions` of the contract, each request sent with `run_scenario`;
- `test_heisenberg`: for the multiplication ℤ/n × ℤ/n → ℤ/n and n = 1, 2, 3 associativity on all triples for n ≤ 2 and on 200 triples with a fixed seed for n = 3, and both inverse laws; with the option `-s` the products (1,0,0)·(0,1,0) and (0,1,0)·(1,0,0) modulo 2 are printed;
- `test_quandle_laws`: x ◃ x = x and x ◃ (y ◃ z) = (x ◃ y) ◃ (x ◃ z) on the dihedral quandles of order 1 to 6 and on the conjugation quandle of the symmetric group on 3 points; the number of maps from the dihedral quandle of order 2 to itself is 4, since both left translations are the identity;
- `test_sections_and_base_change`: a section s of E gives the section y ↦ (y, s(f(y))) of the base change, for the surjection from 3 to 2 points and for the inclusion of the empty set;
- `test_family_index`: for n = 1, …, 200 the number 2ⁱ divides n and 2ⁱ⁺¹ does not, for the answer i;
- `test_lifts`: for the reduction ℤ/8 → ℤ/4 each answer ℓ satisfies q ∘ ℓ = h on all elements, and the number of lifts of the reduction itself is 2.

### Accept
- `python3 -m pytest -q tests/conformance/test_additions.py` prints `6 passed`.
- `python3 scripts/check_leaf_rules.py` ends with `0 findings`.
- `cas-peer audit leaves.json` lists each new obligation with a request as covered on its finite region.
- `git diff --name-only HEAD~1 -- backends` prints only `backends/sage_additions.py`.

## T002: Compute the Smith form with transformations in GAP
Role: leaf
Agent: frontier
Budget: 3h
Prerequisites: T004
Paths: backends/gap_smith.py, tests/fixtures/leaves-smith-gap.json, tests/conformance/test_smith_exchange.py
Requirements: FR-004, FR-006
Catalogue items: matrices-r.smith-form
Proves: an operation can be computed by another system without a change for its users

### Write
The author reads the obligation page `api/obligations/matrices-r.smith-form.md` and the scenarios in `tests/scenarios/laws/matrices-r.smith-form/`, and does not open the program that serves the operation now.

`backends/gap_smith.py` starts like `backends/gap_backend.py`. For an integer matrix A with m rows and n columns it calls `SmithNormalFormIntegerMatTransforms(A)`. The record has the components `normal`, `rowtrans` and `coltrans` with rowtrans · A · coltrans = normal. The reply has D = normal, P = rowtrans and V = coltrans. If a diagonal entry of `normal` is negative, its row in D and in P is multiplied by −1. For m = 0 or n = 0 the program does not call GAP: D is the empty matrix, and P and V are the identity matrices of the sizes m and n. A coefficient ring other than ℤ is refused as `noImplementation` by the claim, which names the integers only.

`tests/fixtures/leaves-smith-gap.json` is a manifest with this one backend and its claim, on the region on which the present program claims the same obligation for integer matrices.

`tests/conformance/test_smith_exchange.py` runs every case with the manifest `leaves.json` and with the new one:

- `test_scenarios`: the scenarios of the contract for this obligation. A scenario compares the relations and the diagonal and no particular transformation;
- `test_relations`: for 50 matrices with sizes from 0 to 4 and entries from −9 to 9, drawn with a fixed seed: P · A · V = D, det P and det V are 1 or −1, D is diagonal with nonnegative entries, and each entry divides the next;
- `test_same_diagonal`: for the same matrices and for the matrix with rows (2,4,4), (−6,6,12), (10,4,16) the two diagonals are equal; for this matrix they are 2, 2, 156, and with the option `-s` the transformations of both programs are printed.

### Accept
- `python3 -m pytest -q tests/conformance/test_smith_exchange.py` prints `3 passed`.
- `python3 scripts/check_leaf_rules.py` ends with `0 findings`.
- `git diff --name-only HEAD~1` lists the three paths of this task.

## T003: Publish the additions and the four manifests of the exchange
Role: integration
Agent: weaker
Budget: 2h
Prerequisites: T001, T002
Paths: leaves.json, tests/fixtures/**, tests/conformance/test_exchange_manifests.py, README.md
Requirements: FR-003, FR-005
Catalogue items: none, infrastructure
Proves: which program answers is decided by the manifest and by nothing else

### Write
1. Write four manifests in `tests/fixtures/`, equal to `leaves.json` except for the claims of the Smith form: `leaves-smith-replaced.json` with the claim of `gap-smith` alone, `leaves-smith-both.json` with the claim of the present program and then the one of `gap-smith` on the same region, `leaves-smith-both-reversed.json` with the same two in the other order, and `leaves-smith-none.json` without a claim. `leaves.json` keeps the present program for the Smith form; it gets the entry `gap-smith` in `backends` and no claim for it, so that the four manifests name programs that the package contains.
2. `tests/conformance/test_exchange_manifests.py`: `cas-peer manifest` admits the five manifests; `cas-peer audit` prints the Smith form over ℤ as covered by one program for `leaves.json` and `leaves-smith-replaced.json`, as doubly covered for the two manifests with both, with equal output for both orders except for the order of the names, and as open for `leaves-smith-none.json`; a derived addition, the commuting pairs of ℤ/3, has the result 9 with the requests of its published body and with the manifest of the baseline.
3. `README.md`: a table with the programs, the operations that each one serves, and the system it uses.
4. Publish the entire delivery, including T004, once the new computations and the exchange have passed their comparisons.

### Accept
- `python3 -m pytest -q tests/conformance/test_exchange_manifests.py` prints `5 passed`, one test per manifest.
- `just conformance` ends with `mismatch 0`.
- `just test-ci` exits with status 0.
