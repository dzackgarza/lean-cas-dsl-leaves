# Arrows Modules R category implementation

Category: `cat.arrows_modules_r`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | arrow(f:M→N) → Arr(Mod_R); square(f,g,a:M→M',b:N→N';g∘a=b∘f) → Hom_Arr(f,g). | Actual Arrow construction and commutative-square type. |
| @0 | kernel(f) → Subobjects(Mod_R) with inclusion K→M; kernel(square) → induced square between kernel subobjects. | fun.arrows_modules.kernel, meth.kernel, meth.arrow_ker. |
| @0 | image(f) → Subobjects(Mod_R) with inclusion I→N; image(square) → induced subobject map. | fun.arrows_modules.image, meth.arrow_im. |
| @0 | cokernel(f) → Quotients(Mod_R) with projection N→Q; cokernel(square) → induced quotient map. | fun.arrows_modules.cokernel, meth.arrow_coker. |
| @0 | coimage(f) → Quotients(Mod_R) with projection M→Coim(f); coimage(square) → induced quotient map; coimageImageComparison(f) → actual coimage-to-image arrow and selected inverse. | fun.arrows_modules.coimage, fun.arrows_modules.coimage_image_comparison, meth.arrow_coim, meth.arrow_coimage_image_comparison, cell.modules.coimage_image. Module maps belong to Modules(R). |
| @1 | Extend arrow, square and all five functor actions to selected polynomial derivative and exact integral presentation arrows of Modules@1. | Same declarations, retaining the actual selected subquotient maps and their domains. |

## Version 0

Actual linear arrows and commutative squares over the rational finite-dimensional and selected scalar domains of Modules@0. Modules/Operations and Modules/Bilinear/Valued/Kernels register fun.arrows_modules.kernel, image, cokernel, coimage and coimage_image_comparison. Return the actual subobject or quotient with defining inclusion/projection and map on a square where demanded. Use the same native map for composition, kernel and subsequent application. Co-develop the selected Subobjects(Modules) and Quotients(Modules) outputs. Ordinary rational matrix kernels/images do not require bilinear-form lifts.

## Version 1

Extend to the selected polynomial derivative arrow and exact finitely presented integral module arrows of Modules@1. Use actual kernel, image, cokernel, coimage and comparison maps; for the derivative the kernel is the actual constants submodule. Preserve the selected defining maps and mediators into later formed and integral workloads.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
