# Quotients of Sets

Category family: `Quotients(Sets)`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories).
[Native implementation research](research.md). This is a mathematical family expression, not a claim that a registry identifier already exists. Establish its actual formal construction and registration at the owner.

## Workload and dependency closure

Sage Quotients/Subquotients and the existing Sets quotient and image computations supply a basic category independent of any research consumer. Depends on Sets@1 and Arrows(Sets)@0, with the fixed-ambient subobject interface for a selected subquotient. The full epi-arrow subcategory uses the same actual mapping objects and square composition; no new primitive computation is needed solely to change the category of an admitted epi arrow.

## Mathematical API

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | Object q:X↠Q is an epi arrow in Sets; a morphism to r:Y↠P is a commuting square (f,g) with r f=g q. At fixed X the relation is refinement of kernel pairs. | Use the actual full epi-arrow subcategory of Arr(Sets); register the generic quotient constructor, not a host quotient token. |
| @0 | Given equivalence relation E on X, form q:X→X/E, retain E≅X×_Q X and the two projections. For a compatible f:X→Y the unique descent Q→Y sends [x] to f(x). A selected class lift is a point of q⁻¹(y), not a canonical inverse. When the input is a generating pair rather than an equivalence relation, its coequalizer generates the equivalence closure; the effective relation is the actual kernel pair of that projection. | Sets@1 effective equivalence relations and coequalizer, actual quotient comparison. |
| @0 | For f:X→Y compute the induced map on selected quotients only on the relation-preserving domain, with the defining square. Reject a proposed descent that is not constant on each source class, even if the target has the right cardinality. For the image factorization use the kernel-pair quotient and actual comparison to im(f). | Actual quotient descent and image functor; no conflation of relation and chosen representative. |
| @0 | A selected subquotient of X is a mono i:S↪X followed by epi q:S↠Q, retaining both arrows. A compatible square of inclusions and quotient relations gives the unique descended map on the selected Q. A subquotient may have many selected presentations; compare actual diagrams rather than equating the quotient carrier with its ambient. | Compose actual subobject and quotient constructions; Sage Subquotients evidence. Do not infer an arbitrary map between such presentations from an isomorphism of Q. |

## Version 0

Finite labeled sets and supplied finite equivalence relations, actual projection and maps; no arbitrary infinite quotient equality decision.

The independent [finite quotient control](https://github.com/dzackgarza/cas-dsl/blob/main/tests/category-versions/finite-quotient-actions-v0.cas) checks a transitive closure with an isolated point, the actual kernel-pair comparison in both directions, and two distinct induced squares on the same quotient arrows. Reject a nonconstant factor through the selected quotient. The full API above remains required.
