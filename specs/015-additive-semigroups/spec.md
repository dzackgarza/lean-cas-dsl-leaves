# Additive Semigroups category implementation

Category: `cat.additive_semigroups`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For a:X×X⟶X associative, construct the corresponding AdditiveSemigroup object. Actual maps in AdditiveSemigroups preserve the chosen addition. | Actual AdditiveSemigroups; required finite-table exposure. |
| @0 | Forget:AdditiveSemigroups⥤AdditiveMagmas; use the chosen add_A:U(A)×U(A)⟶U(A) through that actual object/map action. | Required actual typed projection and agreement if not registered; reuse AdditiveMagmas@0. No zero or inverses from associativity. |
| @0 | Nonempty ordered finite sums, positive multiples and the free additive semigroup of nonempty words with its generator map and unique evaluation. For finite additive semigroups compute generated additive subsemigroup, left/right translation maps and their actual images, idempotents and compatible congruence quotients, with the selected additive law.  | Actual additive associative structure; transport Semigroups@0 by its role comparison. |

## Version 0

The associative structure supplies the nonempty ordered finite additive fold. Empty sum requires the chosen zero. The higher associative coherences are part of the actual refinement.

The associative finite additive tables and selected additive semigroup structures of the initial scalar/vector parents. Use the accepted AdditiveSemigroups declaration and the actual operation-preserving projection to AdditiveMagmas; complete the typed structural action if absent. Addition is the selected underlying additive map, not a second local evaluator. No zero or inverse follows from associativity.

The finite-table constructors admit the actual total operation map, with the applicable formal laws, chosen identity and inverse maps. Homomorphism inputs carry their actual domain, codomain and operation-preservation evidence.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
