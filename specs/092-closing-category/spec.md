# Computations for sets with injective maps

**Status:** required in version 1, milestone v1.19. **Depends on:** lean-cas-dsl-leaf-contracts 005 v1.19 and `091-enumeration-slice`.

The category has all sets as objects and the injective maps as morphisms. This feature supplies its computations on finite sets with Sage. It is part of the closing audit of version 1. A weaker model than the one that built version 1 carries it out, from the [role document](../../docs/roles/leaf.md), this specification, the published interface of the contract and the task record. The question is whether a new category can be served by someone who knows only what is published.

The feature covers version 1. The computations of the complete category in version 2, with their native research, are described in [087-mono-sets](../087-mono-sets/spec.md).

## The twelve items

The interface catalogue has twelve items for this category. Four are requests. The other eight are derived from other operations or are statements about them, and nothing is written for them.

| Item | Content | Work here |
| --- | --- | --- |
| `087.injection` | a map f with f(x) = f(x′) ⇒ x = x′ is a morphism; identities and composites are morphisms; if g ∘ f is injective, f is | decide injectivity of a map from a finite set |
| `087.to-sets` | the underlying sets and maps; faithful, not full | none |
| `087.core-inclusion` | a bijection as an injection | none |
| `087.disjoint-union` | (X, Y) ↦ X ⊔ Y, (f, g) ↦ f ⊔ g with unit ∅; the inclusions are injective; X ⊔ Y is not a coproduct here, because the copairing of two maps is injective only when both are injective and their images are disjoint | none; it uses the sums of sets and the decision above |
| `087.core-triangle` | two ways from bijections to sets agree | none |
| `087.cardinality` | X ↦ \|X\|, f ↦ (\|X\| ≤ \|Y\|) | none; it uses the cardinality of sets |
| `087.cardinality-triangle` | two ways from bijections to cardinalities agree | none |
| `087.k-subsets` | Sub_k(X) = {A ⊆ X : \|A\| = k}, Sub_k(f)(A) = f(A), for every k ∈ ℕ | list the subsets, map them, form the image of a list, decide membership |
| `087.k-subsets-inclusion` | Sub_k(X) → 𝒫(X) | the indicator list of a subset |
| `087.two-subsets-comparison` | on bijections, Sub_2 is the functor of two-element subsets | none |
| `087.partial-inverse` | f ↦ the partial map Y ⇀ X with domain f(X) and f(x) ↦ x | the list of its values |
| `087.count-injections` | n(n−1)⋯(n−k+1) injections from k to n elements, as words without repeats in lexicographic order | none; it uses the traversal of words and the decision above |

## Region

The claims hold on the region `clf.mono_sets.finite` of the host `cat.mono_sets`. The region `clf.mono_sets.infinite` is not claimed and is not in progress. On it the four operations are true mathematics and some are computable, but a map from an infinite set has no finite list of values, so another form of request would be needed. The audit prints the region as open. That is a correct result. Every map of the category is claimed where the obligation acts on maps (`"arrows": "all"`). All pairs of parallel routes of the category have published answers, so the manifest needs no entry in `answers`.

## Requirements

- **FR-001**: The four requests are answered exactly for all finite sets of the interface, including the empty set, k = 0 and k > \|X\|.
- **FR-002**: A map that is not injective is refused as `invalid` with two different positions of equal value, also in the requests for subsets with k = 0.
- **FR-003**: The computations use Sage's routines for subsets and finite maps. No operation is written for a derived item.
- **FR-004**: The claims name the finite region only. The same claims stand in `leaves.json`, `leaves.gap.json` and `leaves.mixed.json`. No claim names a function of the program.
- **FR-005**: No existing function, claim or test changes.
- **FR-006**: The document `docs/roles/leaf.md` is sufficient for this work.

## Success criteria

- **SC-001**: `cas-peer run --manifest leaves.json` on the directories `087.*` below `tests/scenarios/laws` of the contract checkout reports no failure and skips none.
- **SC-002**: `cas-peer audit leaves.json` prints the finite region of the four obligations as covered and the infinite one as open.
