# Finite Sets category implementation

Category: `cat.finite_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For n∈ℕ, finiteFin(n)=FintypeCat.of(Fin n)∈Ob(FiniteSets). Admitted finite carrier X with its actual Fintype structure is a FintypeCat object in FiniteSets; its forgetful functor to Sets returns the carrier X and sends a finite-set morphism to its actual function. | obj.finite_sets.fin; clf.sets.finite and its forgetful action; formal finite witness. |
| @0 | For X,Y∈Ob(FiniteSets) with decidable equality on U(X), and L∈List(U(X)×U(Y)) listing each first coordinate exactly once, graph.finite_sets denotes f:X⟶_FiniteSets Y with the prescribed function graph. | graph.finite_sets; actual total graph and finite endpoints. |
| @0 | Finiteness is the mathematical property Finite X of X∈Ob(Sets); evaluate the selected declared decision and admit the refinement using the actual formal finite structure. | prop.is_finite; source mathematical classification; decision and proof admission distinct. |
| @0 | For selected finite product/coproduct diagrams in FiniteSets, return their actual finite apex objects and projections/injections in FiniteSets, and the selected mediating arrows. Use the actual inherited/created finite limit data. | Selected created/inherited constructions; no duplicate generic set arithmetic. |
| @0 | For X finite, select a point of Iso(Fin(n),U(X)) when a finite enumeration is demanded, and retain both maps. The finite function object Y^X and power objects carry their actual finite refinement. Enumerate only through the selected finite structure. | Core(Sets), EnumeratedSets and FintypeCat. |
| @0 | All finite diagram limits/colimits, images, fibres, equalizers, coequalizers and finite equivalence-relation quotients of Sets@1 have their actual finite lifts, including mediators and forgetful comparison maps. | Finite classifier on ordinary Sets constructions. |
| @1 | For f:X⟶_FiniteSets Z,g:Y⟶_FiniteSets Z, return the selected pullback cone in FiniteSets and its mediator, with the actual underlying cone and finite data. A bounded-square predicate on ℤ has the registered finite extent and inclusion into ℤ. | `lift.finite_sets.pullbacks`, Limits/Lifts and Foundation/IntegerSquareBounds: selected creates-limits evidence and registered square-bound extent; actual finite output, not enumeration-as-proof. |
| @1 | FiniteToCountable : FiniteSets⥤CountableSets with the actual carrier and map actions. | fun.sets.finite_to_countable; actual finite witness supplies the countability property. |
| @1 | Extend finite admission, graph construction and forgetful actions to the named finite objects and the actual finite limit outputs. | Same declarations. |
| @1 | Extend these lifts to the named finite algebraic carriers of Sets@2, including actual fibre and image factorizations, and choose finite fibre enumerations only when requested. | Actual finite graph/subobject and countable forgetting. |

## Version 0

Finite labeled extents of Sets@0/1, including empty extents, Fin(n) and finite products/coproducts, with selected finite witness. Use clf.sets.finite, its classifier forget, prop.is_finite, obj.finite_sets.fin and graph.finite_sets in Foundation/FiniteObjects and Finiteness. The finite graph data are the actual function, not an enumeration-dependent index function.

## Version 1

Extend to finite named domains and selected finite limit constructions of Sets@2, in particular pullbacks of finite graphs, with actual legs and selected mediators, and the registered integer square-bound extent with its finite witness and actual forgetting. The classifier uses mathematical evidence, not the success of a native enumeration.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
