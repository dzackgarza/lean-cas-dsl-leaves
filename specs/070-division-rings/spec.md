# Division rings

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.division_rings`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md).

## Workload and dependency closure

**Independent mathematical continuation.** [`ordinary-structured-algebra-v0.cas`](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/ordinary-structured-algebra-v0.cas) exercises actual selected objects, maps and equations on the stated concrete domain. The native evidence and implementation comparison are in [research.md](research.md).

Ordinary noncommutative scalar base, left/right action and inverse distinctions. Depends on Rings, Monoids/Groups, two-operation structure.

## Mathematical API

Use the [categorical notation](../README.md#mathematical-api-notation).
These are the actual ordinary categorical realizations in the stated
higher mathematical framework. Missing registrations belong to the formal
owner, not to the backend.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | A division ring is a ring with actual nontriviality and all nonzero elements invertible. Its underlying ring and multiplication/units maps are retained; nonzero element lift gives its unique inverse. For b≠0, the right quotient a/b is a b⁻¹ (its product on the right by b is a); the left quotient b∖a is b⁻¹ a (its product on the left by b is a). Keep both actual maps and their order. | Algebra/Catalogue.divisionRings, actual DivisionRing classifier and unit group, distinct from Fields. |
| @0 | Ring homs preserve nonzero points and inverse because their kernel is zero (a nonzero element in a proper two-sided ideal would generate one). Preserve the two operation roles and actual multiplication order. | Actual RingCat maps and division property; no commutative refinement inferred. |

## Version 0

ℚ, the admitted prime finite fields, and explicit finite-dimensional noncommutative division algebra presentations only where their selected inverse and operations are admitted. Initially include the quaternion algebra over ℚ with its actual norm/inverse formula and two noncommuting points, as a distinction from commutative fields.
