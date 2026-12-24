# Core Subobjects Modules R category implementation

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.core_subobjects_modules_r`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catcore_subobjects_modules_r) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**@0.** [linear_algebra.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/linear_algebra.cas). Required closure: Actual subobject core comparison → domain rank, quotient index where selected. [028-subobjects-modules-r](../028-subobjects-modules-r/spec.md)@0, [030-core-modules-r](../030-core-modules-r/spec.md) and [003-cardinals](../003-cardinals/spec.md).

**@1.** [lattices.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/lattices.cas), [calculus-series.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/calculus-series.cas). Required closure: Actual subobject core comparison → domain rank, quotient index where selected. [028-subobjects-modules-r](../028-subobjects-modules-r/spec.md)@1, [030-core-modules-r](../030-core-modules-r/spec.md) and [003-cardinals](../003-cardinals/spec.md).

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | An actual isomorphism e:S≅T in Subobjects(Mod_R) determines the arrow in its core, retaining both squares. Rank:Core(Subobjects(Mod_R))⥤Cardinals is Domain.core followed by module rank; its object value is an object of Disc(Cardinal), its map value the actual equality arrow. | Actual Core(Subobjects(Mod_R)); fun.subobjects_modules.rank, meth.subobject_dim. |
| @0 | For actual isomorphism of inclusions i:S↪M and j:T↪N, retain the two commuting isomorphisms e:S≅T and E:M≅N. On a fixed ambient M an isomorphism over id_M exists exactly for equality of submodule images. For an ambient isomorphism E, induced transport is the actual image of E∘i, with inverse transport and comparison; compute rank and ambient/quotient rank via actual domain and quotient functors. | Subobjects(Mod_R)@0 and core of its actual functorial actions. |
| @1 | Extend rank, selected core isomorphisms and the core of the underlying-subobject functor to the admitted integral/polynomial subobjects. | Same functor, actual coefficient ring and inclusion. Core of fun.subobjects_modules.forget retains the actual core arrow. |
| @1 | For integral free ambient modules, compare index of full-rank submodule as the cardinal of its actual quotient; for the admitted finite quotient compute its invariant-factor presentation and actual quotient iso. Relative invariants (e.g. saturation defect) use the actual inclusion and ambient, not only the abstract isomorphism type of the domain. | Quotients(Mod_R)@1, Core(Mod_R) rank/annihilator and presentation invariants. |

## Version 0

Actual isomorphisms of selected rational finite-dimensional subobjects, with both inverse maps, their ambient/inclusion data and fun.subobjects_modules.rank: Core(Subobjects(Mod_R)) -> Cardinals. Intrinsic subobject rank is Domain.core followed by module rank (equal to the cardinality of a basis index on the applicable free/basis locus); on field modules the historical dim terminology is the field-specific dimension and agrees with that rank via the explicit comparison. Residue-fibre dimension and local rank remain distinct and are not supplied by this functor. Equality of ranks is not an isomorphism or equality of subobjects.

## Version 1

Extend the invariant and actual comparison actions to the selected integral and polynomial subobjects of Subobjects(Modules)@1. Retain their coefficient ring and submodule presentation. Use the declared module rank and actual comparison maps, not ranks of guessed carriers.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
