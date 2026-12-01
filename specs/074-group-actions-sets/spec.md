# Sets with a selected group action

Category family: `Fun(BG,Sets)`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md). This is a mathematical family expression, not a claim that a registry identifier already exists. Establish its actual formal construction and registration at the owner.

## Workload and dependency closure

Basic group action, fixed-point and orbit machinery; these are first-order categorical constructions, not specialized lattice stabilizers. Co-develop Groups@0, Arrows(Groups)@0, Subobjects(Groups)@0 and Sets@1 with the finite subobject, diagram and map interfaces. No research-grade subgroup or coset algorithm is required.

**Concrete native-source demand.** [test_g_sets_torsor_archive.sage](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/groups/test_g_sets_torsor_archive.sage) and the independent [group-actions-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/group-actions-v0.cas): Distinguish regular and trivial action on three points, their equivariant mapping objects, and the actual unique transporter.

## Mathematical API

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For selected G, objects are functors BG→Sets, i.e. actions ρ:G→Aut(X); maps are natural transformations, the equivariant functions. Evaluate action and map, identity and composition. For every selected group hom q:H→G (not necessarily injective), restriction q* is one functor independent of the acted object: it takes (X,ρ) to (X,ρq) and takes an equivariant f to the same underlying f on the restricted endpoints. Admit a supplied map on the full action equation f(gx)=gf(x). | FOUNDATIONS §34 and actual action category. Do not identify different actions on the same carrier. |
| @0 | Orbit:Fun(BG,Sets)→Sets is colimit, Fix is limit, and Triv:Sets→Fun(BG,Sets) is the constant trivial action. Retain orbit projection, fixed inclusion and both adjunctions Orbit⊣Triv⊣Fix. For x compute the actual orbit inclusion and action evaluation a_x:U(G)→X, g↦gx. For y∈X the transporter fibre is the selected finite set pullback of a_x along y:*→X, with its inclusion into U(G); it can be empty. The stabilizer is the subgroup ({g:gx=x}↪G) at Subobjects(Groups)@0; its carrier compares by the defining maps to the fibre over x. If t belongs to the fibre over y, tG_x is the entire fibre, via h↦th with inverse g↦t⁻¹g. The equivariant comparison G/G_x≅G·x retains both directions. Do not return a single witness instead of the fibre or a stabilizer in the permutation image. | Ordinary action and orbit/fixed-point universal properties; homotopy quotient is the action groupoid, not its component set. |
| @0 | For U forgetting action, Free_G(X)=G×X and Cofree_G(X)=Map(G,X) give Free_G⊣U⊣Cofree_G. Use actual generator/unit and counit maps and both hom transposes. Products and coproducts have componentwise action, and invariant subsets/quotients inherit the action. | Actual free/cofree action adjunctions and diagram limit/colimit, with chosen action on Map(G,X). |

## Version 0

Finite G and finite X with a selected action, actual equivariant maps, finite orbits and stabilizers, and finite free/cofree constructions. Execute [finite-action-restriction-v0.cas](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/finite-action-restriction-v0.cas) in addition to the original group-actions-v0.cas. In particular restrict the regular C₂ and trivial two-point actions along C₄→C₂; preserve their distinct action objects, actual map action, stabilizer inclusion and both transporter fibres. Reject the carrier identity from the restricted trivial action to the restricted regular action. The fibre is the existing selected pullback; no second coset/set engine. The higher action groupoid is retained when the homotopy quotient is requested.
