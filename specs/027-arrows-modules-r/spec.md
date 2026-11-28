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
| @1 | Extend the same functors and squares to the selected polynomial-derivative and integral-presentation maps. | Same declarations, retaining the actual selected subquotient maps and their domains. |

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
