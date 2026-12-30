# Arrows Modules R category implementation

> **Reading the versions.** The versions below are groups of obligations with the inputs for which they were demanded. A leaf covers a region of an obligation by a [claim](../../README.md#what-a-leaf-declares); nothing here requires one leaf to cover a whole version. The milestone of an operation is that of its item in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces). See [Reading the version numbers](../README.md#reading-the-version-numbers).

The [task list](tasks.md) records the native constructions, the actions on maps, the
pitfalls and the test examples for the obligations below. The work on them starts
after [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/records/v1.18.md#t172-record-the-finished-core).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not provide the obligations below.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.arrows_modules_r`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catarrows_modules_r) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**Basic categorical foundation.** The ordinary constructions in the API table at each selected early domain are required independently of particular downstream research examples. Implement their actual universal maps and actions as part of the same category version.

**@0.** [linear_algebra.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/linear_algebra.cas), [rx08-ordinary-kernel.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/extensions/rx08-ordinary-kernel.cas). Required closure: Actual selected linear map → kernel/image/coimage/cokernel and inclusion/projection → induced square and comparison. [025-modules-r](../025-modules-r/spec.md)@0, [028-subobjects-modules-r](../028-subobjects-modules-r/spec.md), [048-quotients-modules-r](../048-quotients-modules-r/spec.md).

**@1.** [calculus-series.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/calculus-series.cas), [lattices.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/lattices.cas). Required closure: Actual selected linear map → kernel/image/coimage/cokernel and inclusion/projection → induced square and comparison. [025-modules-r](../025-modules-r/spec.md)@1, [028-subobjects-modules-r](../028-subobjects-modules-r/spec.md), [048-quotients-modules-r](../048-quotients-modules-r/spec.md).

**@2.** [#7](https://github.com/dzackgarza/cas-dsl/issues/7); [module_methods.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/module_methods.sage) and [misc.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/sage_spec/misc.sage). Required closure: Actual selected linear map → kernel/image/coimage/cokernel and inclusion/projection → induced square and comparison. [025-modules-r](../025-modules-r/spec.md)@2, [028-subobjects-modules-r](../028-subobjects-modules-r/spec.md), [048-quotients-modules-r](../048-quotients-modules-r/spec.md).

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For f:M⟶_Mod_R N, Arrow.mk f∈Ob(Arr(Mod_R)). For f,g with endpoints M,N and M',N', a:M⟶M',b:N⟶N' satisfying g∘a=b∘f, (a,b) is the actual arrow Arrow.mk f⟶_Arr(Mod_R)Arrow.mk g. | Actual Arrow construction and commutative-square type. |
| @0 | Kernel:Arr(Mod_R)⥤Subobjects(Mod_R), f↦(ker(f)↪M), and a square ↦ the induced actual square on these mono arrows. | fun.arrows_modules.kernel, meth.kernel, meth.arrow_ker. **Original source demand:** `meth.arrow_ker`: [reconstructed_extensions_20261024.complete.rx08.kernel_dimension](https://github.com/dzackgarza/cas-dsl/blob/327c1fd/tests/acceptance/extensions/rx08-ordinary-kernel.cas#L19); `meth.kernel`: [I01.1](https://github.com/dzackgarza/lean-cas-dsl/blob/73bfb11/SPEC.md#L170). |
| @0 | Image:Arr(Mod_R)⥤Subobjects(Mod_R), f↦(im(f)↪N), and the induced map of actual mono-arrow objects. | fun.arrows_modules.image, meth.arrow_im. **Original source demand:** `meth.arrow_im`: [W09.3](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/notebooks/demo.ipynb). |
| @0 | Cokernel:Arr(Mod_R)⥤Quotients(Mod_R), f↦(N↠coker(f)), and square ↦ actual induced epi-arrow square. | fun.arrows_modules.cokernel, meth.arrow_coker. |
| @0 | Coimage:Arr(Mod_R)⥤Quotients(Mod_R), f↦(M↠coim(f)); comparison:Arr(Mod_R)⥤Arr(Mod_R) sends f to the actual arrow coim(f)⟶im(f). Retain the chosen inverse comparison in Mod_R and the induced map of actual arrows. | fun.arrows_modules.coimage, fun.arrows_modules.coimage_image_comparison, meth.arrow_coim, meth.arrow_coimage_image_comparison, cell.modules.coimage_image. Module maps belong to Modules(R). |
| @0 | Given a commutative square f:M→N to g:M′→N′ with components a,b, the kernel map is a restricted to ker f, the image map is b restricted to im f, and cokernel/coimage maps are descended b/a respectively. Require actual factorization equations at the chosen inclusion/projection, with the actual natural comparison Coim≅Im. For f zero, mono, epi or iso compute the corresponding kernel/image/quotient comparisons and the respective predicates. | FOUNDATIONS §§54–57; actual abelian-category image/coimage package. |
| @0 | For an actual linear map f, rank is the cardinal rank of its image domain; nullity is cardinal rank of ker f, and defect rank that of coker f. For finite-dimensional vector spaces the two rank-nullity comparisons follow from the short exact sequences and additivity of basis cardinal. The determinant is only for a selected endomorphism of a finite projective object with the required determinant-line comparison, not for arbitrary arrows. | Core(Mod_R), actual exact sequences and rank; matrix finrank is a finite observation. |
| @0 | For short complexes f:M→N, g:N→P with gf=0 retain the actual image inclusion im(f)↪N and kernel inclusion ker(g)↪N. The image inclusion factors uniquely through the kernel inclusion by a map im(f)→ker(g) over N (because gf=0); exactness at N says that actual comparison map is an isomorphism, and when justified retain its endpoints, commuting equations and inverse. Equality of subobject classes/isomorphism classes is shorthand, not literal equality of chosen representatives or morphisms, and never equality of ranks. On admitted finite-dimensional field complexes compute H=ker(g)/im(f) with its projection and relation maps. | Actual short complexes, image-to-kernel comparison and ordinary heart homology; derived meaning retains the relevant comparison and inverse. |
| @0 | For a composable pair M--f→N--g→P with composite zero, homology at N on the admitted finite-dimensional field domain in the classical heart is ker(g)/im(f), with the actual image-to-kernel inclusion/comparison, quotient projection and induced map on chain-map squares. Exactness at N is the isomorphism of the selected image-to-kernel comparison over N (equivalently equality of the subobject classes), retaining the actual factor and inverse, not equality of isolated ranks or representative objects. This is the heart realization of the governing stable construction. | Actual short complexes, image/kernel/quotient and comparison map, FOUNDATIONS §§54–56,76–79. |
| @1 | Extend the same functors and squares to the selected polynomial-derivative and integral-presentation maps. | Same declarations, retaining the actual selected subquotient maps and their domains. |
| @1 | For maps between finitely presented ℤ-modules, compute the full kernel, image, coimage, cokernel and compatible mediator maps using the actual presentation descents; for a map of selected short complexes, compute the induced actual homology map by restriction then descent. Keep the relation submodules and any chosen changes of presentation. | FOUNDATIONS §§54,74–78,81; Modules@1 and FreeCover presentation calculus. |
| @1 | For selected finite integral presentations compute the same short-complex, kernel, image, quotient and solution-fibre operations on the actual relation maps. For a finite complex with specified degrees and differential, preserve all maps and degree; chain maps act componentwise and induce actual homology maps. | Modules@1 finite PID presentation calculus; not a claim of arbitrary derived category execution. |
| @2 | Extend the actual kernel/image/cokernel/coimage, relation lifts, short-complex homology and induced map computations to the exact polynomial-coefficient presentations of Modules@2, and the specified derived observations on their actual models. | Modules@2 and Ch(Mod_R); use the same actual map and quotient construction. |

## Version 0

Rank of the selected arrow is the composite through its actual
image subobject, domain, core and the cardinal rank functor.
This is a core invariant of arrows; it does not require that
rank be monotone for arbitrary commutative squares. Use the
same construction on the arrow obtained from a chosen matrix
presentation, with the actual finite-cardinal comparison.


Actual linear arrows and commutative squares over the rational finite-dimensional and selected scalar domains of Modules@0, including actual named integer residue maps and their rank-one quotient factorization required by [CyclicModules@0](../085-cyclic-modules/spec.md). Modules/Operations and Modules/Bilinear/Valued/Kernels register fun.arrows_modules.kernel, image, cokernel, coimage and coimage_image_comparison. Return the actual subobject or quotient with defining inclusion/projection and map on a square where demanded. Use the same native map for composition, kernel and subsequent application. Co-develop the selected Subobjects(Modules) and Quotients(Modules) outputs. Ordinary rational matrix kernels/images do not require bilinear-form lifts.

## Version 1

Extend all ordinary arrow and short-complex operations to finite integral presentations, retaining actual kernel, image, cokernel, coimage, homogeneous solution fibre and induced maps. The selected ℚ-linear polynomial derivative and its constants kernel remain the separate polynomial-module domain of Modules@1 when its derivative is available.

## Version 2

Extend the same selected arrow and short-complex interfaces to the polynomial coefficient domains of Modules@2 and to the original #7/#9 specified Tor/Ext and relation-map continuations. Their ordinary integral kernel/image/quotient computations are already required at @1; keep the actual resolution, homology object and induced maps in the later derived observations.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
