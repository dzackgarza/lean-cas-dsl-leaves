# Arrows Modules R category implementation

Category: `cat.arrows_modules_r`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For f:M⟶_Mod_R N, Arrow.mk f∈Ob(Arr(Mod_R)). For f,g with endpoints M,N and M',N', a:M⟶M',b:N⟶N' satisfying g∘a=b∘f, (a,b) is the actual arrow Arrow.mk f⟶_Arr(Mod_R)Arrow.mk g. | Actual Arrow construction and commutative-square type. |
| @0 | Kernel:Arr(Mod_R)⥤Subobjects(Mod_R), f↦(ker(f)↪M), and a square ↦ the induced actual square on these mono arrows. | fun.arrows_modules.kernel, meth.kernel, meth.arrow_ker. |
| @0 | Image:Arr(Mod_R)⥤Subobjects(Mod_R), f↦(im(f)↪N), and the induced map of actual mono-arrow objects. | fun.arrows_modules.image, meth.arrow_im. |
| @0 | Cokernel:Arr(Mod_R)⥤Quotients(Mod_R), f↦(N↠coker(f)), and square ↦ actual induced epi-arrow square. | fun.arrows_modules.cokernel, meth.arrow_coker. |
| @0 | Coimage:Arr(Mod_R)⥤Quotients(Mod_R), f↦(M↠coim(f)); comparison:Arr(Mod_R)⥤Arr(Mod_R) sends f to the actual arrow coim(f)⟶im(f). Retain the chosen inverse comparison in Mod_R and the induced map of actual arrows. | fun.arrows_modules.coimage, fun.arrows_modules.coimage_image_comparison, meth.arrow_coim, meth.arrow_coimage_image_comparison, cell.modules.coimage_image. Module maps belong to Modules(R). |
| @0 | Given a commutative square f:M→N to g:M′→N′ with components a,b, the kernel map is a restricted to ker f, the image map is b restricted to im f, and cokernel/coimage maps are descended b/a respectively. Require actual factorization equations at the chosen inclusion/projection, with the actual natural comparison Coim≅Im. For f zero, mono, epi or iso compute the corresponding kernel/image/quotient comparisons and the respective predicates. | FOUNDATIONS §§54–57; actual abelian-category image/coimage package. |
| @0 | For a composable pair M→N→P with composite zero, homology at N in the classical heart is ker(g)/im(f), with actual inclusion of im(f) into ker(g), quotient projection and induced map on chain-map squares. Exactness at N is the equality im(f)=ker(g) as subobjects. This is the heart realization of the governing stable construction, not equality of isolated ranks. | Actual short complexes, image/kernel/quotient, FOUNDATIONS §§54–56,76–79. |
| @0 | For an actual linear map f, rank is the cardinal rank of its image domain; nullity is cardinal rank of ker f, and defect rank that of coker f. For finite-dimensional vector spaces the two rank-nullity comparisons follow from the short exact sequences and additivity of basis cardinal. The determinant is only for a selected endomorphism of a finite projective object with the required determinant-line comparison, not for arbitrary arrows. | Core(Mod_R), actual exact sequences and rank; matrix finrank is a finite observation. |
| @1 | Extend the same functors and squares to the selected polynomial-derivative and integral-presentation maps. | Same declarations, retaining the actual selected subquotient maps and their domains. |
| @1 | For maps between finitely presented ℤ- or K[t]-modules, compute the full kernel, image, coimage, cokernel and compatible mediator maps using the actual presentation descents; for a map of selected short complexes, compute the induced actual homology map by restriction then descent. Keep the relation submodules and any chosen changes of presentation. | FOUNDATIONS §§54,74–78,81; Modules@1 and FreeCover presentation calculus. |

## Version 0

Rank of the selected arrow is the composite through its actual
image subobject, domain, core and the cardinal rank functor.
This is a core invariant of arrows; it does not require that
rank be monotone for arbitrary commutative squares. Use the
same construction on the arrow obtained from a chosen matrix
presentation, with the actual finite-cardinal comparison.


Actual linear arrows and commutative squares over the rational finite-dimensional and selected scalar domains of Modules@0. Modules/Operations and Modules/Bilinear/Valued/Kernels register fun.arrows_modules.kernel, image, cokernel, coimage and coimage_image_comparison. Return the actual subobject or quotient with defining inclusion/projection and map on a square where demanded. Use the same native map for composition, kernel and subsequent application. Co-develop the selected Subobjects(Modules) and Quotients(Modules) outputs. Ordinary rational matrix kernels/images do not require bilinear-form lifts.

## Version 1

Extend to the selected polynomial derivative arrow and exact finitely presented integral module arrows of Modules@1. Use actual kernel, image, cokernel, coimage and comparison maps; for the derivative the kernel is the actual constants submodule. Preserve the selected defining maps and mediators into later formed and integral workloads.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
