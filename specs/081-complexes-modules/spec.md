# Chain complexes of modules

Category family: `Ch(Mod_R)`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md). This is the mathematical family, not a claimed registry identifier. Establish the accepted definition and registration at the formal owner.

## Workload and dependency closure

Elementary homological machinery follows ordinary module calculus. Depends on GradedModules, Modules@1 and module arrows; no geometric cohomology prerequisites.

**Concrete native-source demand.** [test_cochain_complexes.sage](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/modules/test_cochain_complexes.sage) and the independent [complexes-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/complexes-v0.cas): Selected cycles, boundaries, quotient and actual cycle-class maps in two different integral complexes.

## Mathematical API

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Objects have terms C_n and differential d_n:C_n→C_{n−1} with d²=0. Maps are degreewise commuting maps; chain homotopies are degree-one maps h with f−g=dh+hd. Compute actual identity, composition, direct sum and shift, preserving the differential sign. | Mathlib ChainComplex/CochainComplex; LeanCategories/Modules/ChainComplexModel.lean. |
| @0 | Compute cycles ker(d_n), boundaries im(d_{n+1}), inclusion of boundaries into cycles, actual quotient H_n, and induced maps by restriction and descent. Exactness is equality of these subobjects. | Arrows/Quotients(Mod_R); actual homology functor. |
| @0 | Bounded finite free tensor complex has degree n the direct sum over i+j=n and differential d⊗id+(-1)^i id⊗d on degree i. Mapping cone is the actual cofiber model with defining maps; derive Tor/Ext using chosen free resolutions, tensor/Hom and homology. | FOUNDATIONS stable enhancement and relative tensor; ChainComplexModel/StableEnhancement; explicit sign and indexing comparisons. |

## Version 0

Bounded complexes of finite free modules over ℤ and admitted exact fields; finite integral presentation resolutions and their actual maps. Ordinary cochain comparison by index reversal; derived object retains its selected model and comparison.
