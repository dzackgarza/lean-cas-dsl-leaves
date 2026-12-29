# Computations for nine additions and a second Smith form

**Status:** required in version 3, milestone v3.118. **Depends on:** lean-cas-dsl-leaf-contracts 007 v3.118 and the held test commits through cas-dsl 003 T374 in v3.118. The integrated release follows T003.

After version 3 has fixed one combination of revisions on which everything passes, nine additions of new mathematics are published. This feature supplies their computations. It also supplies a second implementation of an operation that a leaf has served since version 2, the Smith form of an integer matrix with its transformations. Both show the same property from two sides: mathematics can be added, and an implementation can be exchanged, without a change of an old file.

## The nine additions

| Addition | Mathematics | What a leaf computes |
| --- | --- | --- |
| Quandles | a set with x ◃ x = x, bijective left translations and x ◃ (y ◃ z) = (x ◃ y) ◃ (x ◃ z); maps preserve ◃. The dihedral quandle of order n has x ◃ y = 2x − y on ℤ/n; the conjugation quandle of a group G has x ◃ y = x y x⁻¹ | the operation of the three constructors, the decision that a map of finite quandles preserves ◃, the list of maps between two finite quandles |
| Commuting pairs | {(g, h) ∈ G × G : gh = hg}, functorial in G | nothing; an equalizer of two maps G × G → G |
| Heisenberg group | for a bilinear map b : A × B → C the group on A × B × C with (a,b,c)(a′,b′,c′) = (a+a′, b+b′, c+c′+b(a,b′)) | product and inverse of triples |
| Central involutions | central z with z² = 1; a group with such an element forgets to the group | nothing; an equalizer |
| Comparison of squares | an invertible matrix M over ℤ gives an automorphism of A × A | nothing; the action of a matrix |
| Double covers | E → X with a free involution on the fibres of two elements; base change along f; sections | base change and sections of a cover of a finite set |
| ℤ[√2] twice | ℤ[x]/(x² − 2) and ℤ[y]/(y² − 2y − 1), isomorphic by y ↦ 1 + x | nothing; quotients of polynomial rings and a determinant |
| Index in a disjoint family | for disjoint A_i the index i with x ∈ A_i, for x in the union | the index for a finite family of finite sets; the exponent of 2 for the family {n ≥ 1 : 2ⁱ divides n, 2ⁱ⁺¹ does not} |
| Lifts | for q : E → B and h : A → B the homomorphisms ℓ with q ∘ ℓ = h | the list of lifts for finite groups A and E |

The third column says what is expected. The export of the contract decides: a leaf writes a function for each operation that the export marks as primitive and for no other.

## Requirements

- **FR-001**: Every new primitive operation is answered exactly on the region that its claim names, and every law on its obligation page holds for the answers.
- **FR-002**: The computations are in new programs. No existing program, claim or test of `leaves.json` changes; the manifest only gets new rows.
- **FR-003**: A derived operation gets no function and no claim. Its published body is executed with the old requests.
- **FR-004**: A second program answers the Smith form with both transformations for integer matrices. Its author reads the interface and not the first program. The relations P ∘ d ∘ V = D, P and V invertible over ℤ, D diagonal with entries d₁ | d₂ | … ≥ 0 hold for each answer; other transformations than those of the first program are correct.
- **FR-005**: A manifest exists with the first program alone, with the second alone, with both, and with none for this operation.
- **FR-006**: A parameter outside the declared form is `malformed`; a map or an element that violates a mathematical condition is refused as `invalid` with a witness.

## Success criteria

- **SC-001**: The nine scenario files `tests/scenarios/additions` of the contract pass against the manifest.
- **SC-002**: The scenarios of the Smith form pass with the first and with the second program.
- **SC-003**: `git diff --diff-filter=MDR --name-only` against the revision of the baseline lists only `leaves.json`, `contract.pin`, `README.md` and task documents.

The sentences with which cas-dsl judges the additions are in its directory `tests/additions/`. The authors of the programs do not read them; their fixed tests are the scenarios of the contract.
