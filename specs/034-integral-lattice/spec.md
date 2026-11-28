# Integral Lattice category implementation

Category: `cat.integral_lattice`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the mathematical signature at the stated supported domain, or extends an earlier signature's domain. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Mathematical operation and typed result | Formal interface |
| --- | --- | --- |
| @0 | E8() → IntegralLattice(Z); integral lattice object from admitted carrier/form, with actual integer lattice evidence; forgetForm(L),forgetForm(f) → BilinModule. | obj.integral_lattice.e8, fam.integral_lattice, fun.integral_lattice.forget_form; expose actual IntegralLattice constructor when required. Existing rootA constructors in BilWForm do not become IntegralLattice ports by spelling. |
| @0 | rank(L),cardinality(L),pairing(L,x,y) use the selected carrier/form actions and actual module/set APIs. | Existing rank/cardinality and pairing declarations at their respective owners; no duplicated lattice rank operation. |
| @1 | Actual metricDual(L),discriminant(L),toMetricDual(L),toDiscriminant(L) through the declared variable-value form interface; extend admitted integral-lattice maps and selected continuations on these forms. | BilWForm@1 operations with actual selected L and defining maps. Integer elementary divisors/invariants computed via their admitted quotient/group interfaces. Do not identify lattice with an arbitrary same-rank form. |

## Version 0

The selected A_n integral lattice objects (the existing named A_n construction is registered at BilWForm; expose the corresponding integral-lattice object if needed) and registered E8 integral lattice objects on their selected free integer modules and Gram/form data, including rank, actual form and underlying module maps. Use fam.integral_lattice, fun.integral_lattice.forget_form, the actual integral lattice constructors and their selected comparisons. Co-develop BilWForm/BilinModule and ordinary integer module interfaces. Return actual lattice values and maps, not rank alone.

## Version 1

The selected dual/discriminant and quotient continuations through BilWForm@1 and actual formed-module/lattice comparisons. Preserve the supplied form, defining inclusion, ambient and quotient map; compute exact integer elementary divisors and invariants on the actual input. Broader isometry groups, lattice gluing and research consumers have their own explicitly admitted later domain requirements; no general indefinite isometry implementation is claimed here.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
