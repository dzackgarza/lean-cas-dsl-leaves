# Sets with a selected group action

Category family: `Fun(BG,Sets)`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md). This is a mathematical family expression, not a claim that a registry identifier already exists. Establish its actual formal construction and registration at the owner.

## Workload and dependency closure

Basic group action, fixed-point and orbit machinery; these are first-order categorical constructions, not specialized lattice stabilizers. Depends on Groups@0, Sets@1, Subobjects(Groups)@0.

## Mathematical API

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For selected G, objects are functors BG→Sets, i.e. actions ρ:G→Aut(X); maps are natural transformations, the equivariant functions. Evaluate action and map, identity and composition. Restrict along a selected group hom by precomposition. | FOUNDATIONS §34 and actual action category. Do not identify different actions on the same carrier. |
| @0 | Orbit:Fun(BG,Sets)→Sets is colimit, Fix is limit, and Triv:Sets→Fun(BG,Sets) is the constant trivial action. Retain orbit projection, fixed inclusion and both adjunctions Orbit⊣Triv⊣Fix. For x compute orbit, stabilizer subgroup and transporter fibre, with G/Stab(x)≅G·x. | Ordinary action and orbit/fixed-point universal properties; homotopy quotient is the action groupoid, not its component set. |
| @0 | For U forgetting action, Free_G(X)=G×X and Cofree_G(X)=Map(G,X) give Free_G⊣U⊣Cofree_G. Use actual generator/unit and counit maps and both hom transposes. Products and coproducts have componentwise action, and invariant subsets/quotients inherit the action. | Actual free/cofree action adjunctions and diagram limit/colimit, with chosen action on Map(G,X). |

## Version 0

Finite G and finite X with a selected action, actual equivariant maps, finite orbits and stabilizers, and finite free/cofree constructions. The higher action groupoid is retained when the homotopy quotient is requested.
