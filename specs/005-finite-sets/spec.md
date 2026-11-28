# Finite Sets category implementation

Category: `cat.finite_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | fin(n) → finite object with carrier Fin(n); admitFinite(X;Finite X) → FiniteSets; forget(X,h) → X and forget(f) → its actual set map. | obj.finite_sets.fin; clf.sets.finite and its forgetful action; formal finite witness. |
| @0 | graph(X,Y,L) → f:X→Y in FiniteSets; first coordinates list X exactly once. | graph.finite_sets; actual total graph and finite endpoints. |
| @0 | isFinite(X) → Prop at admitted set domains, with actual refinement evidence for admission. | prop.is_finite; source mathematical classification; decision and proof admission distinct. |
| @0 | product/coproduct of finite extents → finite apex with actual projections/injections, obtained from selected set construction and finite witnesses. | Selected created/inherited constructions; no duplicate generic set arithmetic. |
| @1 | pullback(f:X→Z,g:Y→Z) → finite cone (P,p,q); forget and mediating maps use the same actual cone; finite square-bound extent with supplied bound and finite evidence. | `lift.finite_sets.pullbacks`, Limits/Lifts and Foundation/IntegerSquareBounds: selected creates-limits evidence and registered square-bound extent; actual finite output, not enumeration-as-proof. |
| @1 | finiteToCountable(X),finiteToCountable(f) → CountableSets, retaining the actual map. | fun.sets.finite_to_countable; actual finite witness supplies the countability property. |
| @1 | Extend graph, finite admission and forget actions to named finite domains and these finite limit outputs. | Same declarations. |

## Version 0

Finite labeled extents of Sets@0/1, including empty extents, Fin(n) and finite products/coproducts, with selected finite witness. Use clf.sets.finite, its classifier forget, prop.is_finite, obj.finite_sets.fin and graph.finite_sets in Foundation/FiniteObjects and Finiteness. The finite graph data are the actual function, not an enumeration-dependent index function.

## Version 1

Extend to finite named domains and selected finite limit constructions of Sets@2, in particular pullbacks of finite graphs, with actual legs and selected mediators, and the registered integer square-bound extent with its finite witness and actual forgetting. The classifier uses mathematical evidence, not the success of a native enumeration.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
