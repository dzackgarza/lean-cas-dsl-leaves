# Modules R category implementation

Category: `cat.modules_r`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Version 0

Fixed scalar ring R, initially Q (finite-dimensional vector spaces), Z (regular and finite free modules) and selected finite residue-ring regular modules. Include actual restriction of a regular residue-ring module along the integer quotient, with the resulting Z-module, not a free Z-module. Use fam.modules, obj.modules.regular, obj.modules.vectors, obj.modules_r.restricted_regular, op.modules.zero/scalar_action and the actual additive-group and fibre-inclusion actions. Include actual finite-dimensional coordinate-linear maps via mor.modules.matrix_linear_map/row_linear_map and the declared linearity evidence for formula-defined maps; all source/target/scalar parameters are retained. Addition uses the selected additive structure. Keep native basis/coordinate data and actual maps for later application/composition.

## Version 1

Extend to the polynomial module over Q, its actual constants inclusion and linear derivative, and selected exact finitely presented integral modules (including finite cokernels) needed by lattice and subquotient workloads. Establish the actual polynomial-module objects and derivative/constant morphisms at the formal owner. Include actual submodule, quotient and map representations and the comparison maps with their selected inputs. Use the module-arrow, subobject and quotient interfaces on the admitted domains; no general module classification is implied.

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
