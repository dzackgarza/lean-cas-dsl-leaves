# Additive Groups category implementation

Category: `cat.additive_groups`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | additiveGroup(X,add,z,neg;additive group laws) → AdditiveGroups; additiveGroupMap(A,B,f;preserves add,zero) → Hom(A,B). | Actual AddGrpCat; required finite-table and homomorphism constructor exposure. |
| @0 | negate(A,x:U(A)) → U(A); toAdditiveMonoid(A),toAdditiveMonoid(f); toGroup(A),toGroup(f) with multiplication the selected addition. | Required selected negation exposure; fun.additive_groups.additive_monoid, fun.additive_groups.to_groups; inverse uses actual group presentation if so derived. |
| @0 | carrierComparison(A) and its inverse between the two declared carrier routes; transport along the actual maps. | cell.additive_groups.carrier. Compare the carriers, not ring addition with multiplication. |

## Version 0

The additive groups of integers, rationals, finite residue and rational vector spaces with actual inverse and additive maps. Use fun.additive_groups.additive_monoid and fun.additive_groups.to_groups, with cell.additive_groups.carrier (Algebra/AdditiveOperations) and the actual admitted operation agreement. The explicit presentation as a multiplicatively written group may carry addition as its product; its actual map action must be retained. A ring's multiplication and addition remain different selected operations, even where the carrier comparison is an identity. Resolve the ambiguity with the declared operation bindings/comparisons or explicit selection, not an engine convention.

The finite-table constructors admit the actual total operation map, with the applicable formal laws, chosen identity and inverse maps. Homomorphism inputs carry their actual domain, codomain and operation-preservation evidence.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
