# Schemes category implementation

Category: `cat.schemes`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Spec(R)∈Ob(Schemes) for R∈Ob(CommutativeRings); for φ:R⟶_CommRing S, Spec.map(φ):Spec(S)⟶_Schemes Spec(R), the action of the actual contravariant Spec functor. Use formal interpretation for the selected affine placements. | obj.schemes.spec_base and actual Mathlib Spec functor. Expose the map action where demanded; formal placement uses Lean, with no fabricated leaf call. |
| @0 | On affine presentations X=Spec A, Y=Spec B, Hom_Sch(X,Y)≃Hom_CommRing(B,A), with the actual inverse comparison using global sections and the affine counit. Compose actual scheme arrows contravariantly. A point over a field k is a map Spec k→X, corresponding to A→k; topological points are prime ideals of A, with the actual residue field κ(p) and its map Spec κ(p)→X. Do not identify k-points with all prime ideals. | Actual Spec/Γ adjunction on affines and residue-field construction; FOUNDATIONS §§30–33. |
| @1 | For a finitely generated ideal I⊆A, closed subscheme Spec(A/I)→Spec A retains the quotient ring map. For f∈A, basic open D(f) has affine presentation Spec(A[f⁻¹]) and actual inclusion; restriction of an affine map uses the pullback of ideal or localized denominator. Compute actual inclusion and comparison for these presentations, with no arbitrary scheme equality from equal point sets. | Actual quotient/localization and open/closed immersion maps; Stacks Project, Morphisms of Schemes. |
| @1 | For affine maps Spec A→Spec R←Spec B, fibre product is Spec(A⊗_R B) with both projection arrows and universal mediator. The selected derived affine fibre product uses the corresponding derived algebra pushout; use the classical tensor only on the admitted classical observation or under the appropriate comparison hypotheses. Compute dimension of affine schemes as Krull dimension of A, not size of prime set.  | Actual affine anti-equivalence and pushout/pullback comparison, Algebras. |

## Version 0

The declared affine Spec constructions of the selected polynomial/commutative ring parents, with actual contravariant morphism action where selected. Use Algebra/Schemes and obj.schemes.spec_base; retain the selected coordinate ring and map. The existing affine scheme typing judgments are formal. Expose native affine computations only for actual declared computational obligations, not an ad hoc scheme representation for formally settled questions.

## Version 1

Finite affine presentations with specified exact coefficient rings, finitely generated ideals, and finitely many localization denominators. Closed/basic open immersions, fibre products, dimension and actual residue maps at supplied primes use the corresponding commutative-ring operations. For rational points require a supplied compatible ring morphism, not an algorithm deciding rational-point existence for arbitrary varieties.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
