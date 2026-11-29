# Arrows Bilin Module category implementation

Category: `cat.arrows_bilin_module`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For f:B⟶_BilinModule(R,W)C, Arrow.mk f is an object of Arr(BilinModule(R,W)); a morphism is the actual square (a,b) with g∘a=b∘f. | Actual Arrow category; preserve both actual formed endpoints and maps. |
| @0 | Arr(Forget):Arr(BilinModule(R,W))⥤Arr(Mod_R) and Arr(FixedValue):Arr(BilinModule(R,W))⥤Arr(BilWForm(R)) with actual arrow and square actions. | Constructor action ctor.arrow on fun.bilin_module.forget and fun.bilin_module.fixed_value, not independent recomputed maps. |
| @0 | For the selected forget functor U:C⥤D, B∈Ob(C) and mono i:K↪U(B) in D, the declared lift computation yields B'∈Ob(C), j:B'⟶_C B, s:U(B')⟶_D K and t:K⟶_D U(B'), with inverse equations and U(j)=i∘s. For Y∈Ob(C), g:U(Y)⟶K, f:Y⟶B, U(f)=i∘g, return h:Y⟶_C B' satisfying s∘U(h)=g and j∘h=f. Use the actual selected lift. | lift.bilin_module.restrict on ctor.arrow(fun.bilin_module.forget), with its actual MonoLiftComputation/MonoLiftFactorComputation, with all four callable components and actual factor. Keep monicity and universality as formal evidence/laws. |
| @0 | For fixed-value formed f:(M,b)→(N,c), its ordinary module kernel has b restricted equal to zero: b(x,y)=c(fx,fy), so restriction along the actual kernel mono gives the selected formed subobject with zero pairing. The kernel here is a lift of the underlying-module kernel; a categorical pointed-kernel assertion in the form category requires the actual zero-arrow/admission domain. Return actual kernel, restriction and compatible square, not a zero form on a guessed carrier. | FOUNDATIONS §§15,54 and actual restriction lift along Forget; no presumption that every fixed-value form category is pointed. |
| @0 | For a selected formed map f, compute its actual image in the carrier N with restricted form c; the coimage quotient M/ker f carries the descended b because ker f lies in both radicals. Return the actual coimage→image formed isomorphism, with projection/inclusion and induced maps of commuting squares. This is the ordinary selected image factorization, not an arbitrary categorical cokernel in a nonadditive form category. | Actual Module image/quotient and fixed-value form pullback/descent. |
| @1 | Arr(ChangeValue_α):Arr(BilinModule(R,W))⥤Arr(BilinModule(R,W')); Arr(BaseChange_q):Arr(BilinModule(R,W))⥤Arr(BilinModule(S,S⊗_R W)), on actual arrows and commutative squares. | Constructor action on fun.bilin_module.change_value/base_change with their actual parameters; reuse actual lift/mediator arrows. |
| @1 | Extend the same arrow objects, square and functor actions to full composed lifts and integral carrier/value domains. | Same mathematical arrow structure; selected lift computations remain at their declared owners. |
| @1 | For the selected F=ChangeValue_α:C⥤D, B∈Ob(C), mono i:K↪F(B), return B'∈Ob(C), j:B'⟶_C B, s:F(B')⟶_D K, t:K⟶_D F(B'), with inverse equations and F(j)=i∘s. On actual compatible f:Y⟶B and g:F(Y)⟶K, return h:Y⟶_C B' satisfying j∘h=f, s∘F(h)=g. | lift.bilin_module.change_value_restriction on ctor.arrow(fun.bilin_module.change_value); F=changeValue(α), keep the actual selected input i and all four results, not only an isomorphic carrier. |
| @1 | For U:C⥤D and V:D⥤E with the selected lift data, lift i:K↪V(U(X)) along V at U(X), obtaining Y∈Ob(D), j:Y⟶U(X), s:V(Y)⟶K and inverse t. Lift the admitted mono j along U at X, obtaining X′∈Ob(C), k:X′⟶X, a:U(X′)⟶Y and inverse b. The composite defining arrow is k, the comparison is s∘V(a):V(U(X′))⟶K with inverse V(b)∘t. Retain both stages. On a compatible f:Z⟶X and g:V(U(Z))⟶K, factor U(f) along the selected V-lift and then factor f along the selected U-lift using the first factor as the base arrow. | Compose the registered MonoLift computations and factor operations according to their typed declarations. A generic composition, not a second category-specific operation with a fabricated ID. Extend fixed-value/forget/restriction and their actions to admitted integral carriers. |
| @1 | For change of value α and extension of scalars q, compute the transformed arrow and the actual comparison from its underlying module diagram; lifted kernels/images use the actual newly selected data, and composite lift mediators satisfy both comparison and defining-map equations. Admit only the stated mathematical lift domains (e.g. forget and change value over fixed carrier), not a lift along every functor. | Actual lift classifiers and their composition laws (FOUNDATIONS §§31,57). |

## Version 0

Actual arrows between the selected rational formed modules and commutative squares preserving their pairing compatibility. Use the registered arrow constructor and its action along fun.bilin_module.forget and fixed_value. Retain actual carrier/value maps and endpoints, and the induced square for ordinary-kernel restriction.

## Version 1

Actual arrow actions for BilinModule@1 change-value/base-change and full composed lifts, with all dependent maps, inverses and compatibility from the previous stage. Use the declared arrow functor actions and the actual selected factorization maps. The full source-comparison and prescribed-stage continuations exercise the same retained maps.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
