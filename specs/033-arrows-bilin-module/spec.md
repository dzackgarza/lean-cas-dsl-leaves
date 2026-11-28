# Arrows Bilin Module category implementation

Category: `cat.arrows_bilin_module`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | arrow(f:B→C) → Arr(BilinModule(R,W)); square(f,g,a,b;g∘a=b∘f) → Hom_Arr(f,g). | Actual Arrow category; preserve both actual formed endpoints and maps. |
| @0 | arrowForget(f),arrowForget(square) → Arr(Mod_R); arrowFixedValue(f),arrowFixedValue(square) → Arr(BilWForm(R)). | Constructor action ctor.arrow on fun.bilin_module.forget and fun.bilin_module.fixed_value, not independent recomputed maps. |
| @0 | liftForForget(B,i:K↪U(B)) → (B',j:B'→B,forward:U(B')≅K forward,backward:K→U(B')) where U(j)=i∘forward; factorForForget(actual lift,Y,g:U(Y)→K,f:Y→B;U(f)=i∘g) → Y→B'. | lift.bilin_module.restrict on ctor.arrow(fun.bilin_module.forget), with its actual MonoLiftComputation/MonoLiftFactorComputation, with all four callable components and actual factor. Keep monicity and universality as formal evidence/laws. |
| @1 | arrowChangeValue(α,f),arrowChangeValue(α,square); arrowBaseChange(q,f),arrowBaseChange(q,square) → selected arrow category in the new fibre. | Constructor action on fun.bilin_module.change_value/base_change with their actual parameters; reuse actual lift/mediator arrows. |
| @1 | Extend arrow and square operations to full composed-lift and integral-domain continuations using the actual selected maps. | Same mathematical arrow structure; selected lift computations remain at their declared owners. |
| @1 | liftForChangeValue(α,B,i:K↪F(B)) → (B',j:B'→B,forward:F(B')→K,backward:K→F(B')) and factorForChangeValue(actual lift,Y,g,f;F(f)=i∘g) → Y→B'. | lift.bilin_module.change_value_restriction on ctor.arrow(fun.bilin_module.change_value); F=changeValue(α), keep the actual selected input i and all four results, not only an isomorphic carrier. |
| @1 | compositeLift(selected lift sequence,B,i) → actual sequence and composite object, defining map and both comparison maps; factor through the selected composite with its actual stages and mediator. | Compose the registered MonoLift computations and factor operations according to their typed declarations. A generic composition, not a second category-specific operation with a fabricated ID. Extend fixed-value/forget/restriction and their actions to admitted integral carriers. |

## Version 0

Actual arrows between the selected rational formed modules and commutative squares preserving their pairing compatibility. Use the registered arrow constructor and its action along fun.bilin_module.forget and fixed_value. Retain actual carrier/value maps and endpoints, and the induced square for ordinary-kernel restriction.

## Version 1

Actual arrow actions for BilinModule@1 change-value/base-change and full composed lifts, with all dependent maps, inverses and compatibility from the previous stage. Use the declared arrow functor actions and the actual selected factorization maps. The full source-comparison and prescribed-stage continuations exercise the same retained maps.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
