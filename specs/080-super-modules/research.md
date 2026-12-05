# Super modules and signed tensor — implementation research

## Version 0

The demand is the actual Sage Super and SignedTensorProducts construction classes in the versioned construction census, together with the existing graded tensor/exterior algebra interfaces. The ordinary [graded module](../078-graded-modules/research.md) and [tensor](../025-modules-r/research.md) computations already supply the homogeneous components and pure tensor maps; the additional categorical choice is the actual parity and its symmetry.

**Native call path.** Sage [SuperAlgebras](https://doc.sagemath.org/html/en/reference/categories/sage/categories/super_algebras.html) has the signed tensor constructor `tensor_signed` and the parent `tensor` method; the installed source explicitly falls back to the ordinary tensor if a parent has no signed structure. Do not take that fallback as the required signed realization: select the signed construction for admitted homogeneous parents and preserve the selected parity. [Graded algebras with basis](https://doc.sagemath.org/html/en/reference/categories/sage/categories/graded_algebras_with_basis.html) implements `SignedTensorProducts.ParentMethods.product_on_basis`. For the elementary native exterior algebra, if a and b are odd generators in the two factors, then (1⊗b)(a⊗1)=−(a⊗b), while (a⊗1)(1⊗b)=a⊗b. Retain actual tensor maps/injections and compute those products, not only a dimension. On supplied graded free modules without a native signed parent, use the existing degree projections, ordinary module tensor and scalar multiplication to implement the declared symmetry on each homogeneous summand. Its square is identity because the two signs multiply to (−1)^(2ij)=1; the coherence on triple tensors follows from i(j+k)=ij+ik modulo 2. The even morphisms preserve the chosen projections and commute with that symmetry. In characteristic two the sign equals one; an odd element's square vanishes in an exterior algebra by its alternating quotient relation, not from signed commutativity alone.

**Comparison.** Sage native signed tensor is an actual implementation of the required multiplication, unlike an unsigned coordinate tensor. Macaulay2 exterior/graded modules provide alternative exterior algebra computations, but an exterior-algebra implementation alone does not give the selected general parity symmetry and degree maps; use the maintained graded module and tensor interfaces for the latter. Native exact arithmetic in FLINT, Sagebrush, Symox, Symplex and Oscar can perform the coefficient sign operation, but does not replace the parity-family and signed comparison. The existing selected Sage native and graded/power interfaces cover the specified initial domains without another supermodule evaluator.

**Selected symmetry and map action.** Sage's installed
`GradedAlgebrasWithBasis.SignedTensorProducts.ParentMethods.product_on_basis`
computes the product by multiplying native basis elements and using
`degree_on_basis` to count crossings; see the
[signed construction](https://doc.sagemath.org/html/en/reference/categories/sage/categories/signed_tensor.html)
and [basis implementation](https://doc.sagemath.org/html/en/reference/categories/sage/categories/graded_algebras_with_basis.html).
It is suitable only when the parity of that degree agrees with the actual
selected parity of the basis. Sage's `ExteriorAlgebra.lift_morphism`
([native API](https://doc.sagemath.org/html/en/reference/algebras/sage/algebras/clifford_algebra.html#sage.algebras.clifford_algebra.ExteriorAlgebra.lift_morphism))
extends a rectangular column-convention generator matrix to the exterior
algebra map, producing a target parent. Compare that parent with the selected
target via its actual generator correspondence, not equality of rank. Reuse
this map and the ordinary tensor map on the actual selected underlying
tensors. The signed symmetry is obtained by scaling the homogeneous
summands of the ordinary swap by the scalar signs. There is no need for a
new tensor implementation. Do not call an unsigned fallback or assume
native word degree equals an independently chosen parity.

For homogeneous a,b of parities i,j the map c(a⊗b)=(-1)^(ij)b⊗a
is even. Its reverse composite is multiplication by (-1)^(2ij)=1.
Even maps preserve i,j, so c(f⊗g)=(g⊗f)c by the pure-tensor
equation; generation by pure tensors extends this to all points. The two
hexagon signs agree by distributivity of i(j+k) and (i+j)k in ℤ/2.
For homogeneous a',b' of parities k,l, applying c to the signed product
has sign jk+(i+k)(j+l); multiplying the two swapped tensors has sign
ij+kl+il. These exponents agree modulo two, so c is also an algebra map
on the signed algebra tensors. The unit has parity zero. For the free
rank-one and rank-two exterior algebras over ℤ, the tensor of their first
generators is a nonzero basis point; the two exterior extensions scaling
those generators by 2 and 3 send that point to six times itself. The
symmetry gives its negative in the reversed tensor. Over ℤ/2 the same
sign becomes one but the exterior relation a²=0 remains; signed
commutativity alone only implies 2a²=0 for odd a. These equations are
independent expectations, not derived from Sage's returned answers.

The earlier [tensor coherence regression](https://github.com/dzackgarza/sage-categories/commit/ed97a9cda3a33769fd36b7dd6470977a8dad059d)
compared actual tensor maps and coherence arrows, and the
[relative tensor simplification](https://github.com/dzackgarza/sage-categories/commit/3edc29b4c666841eae1b03d1c39ba5a2d7e7780d)
removed a redundant abelian-specific factor wrapper. These are evidence
for reusing the existing selected tensor constructions, not evidence
that the previous implementation supplied super symmetry. Keep the
same map ownership while supplying the parity signs at the actual owner.

The direct predecessor's September decisions are especially relevant:
[5c7d47b](https://github.com/dzackgarza/research/commit/5c7d47b866d26cfe4409e491d1489b71b2477f7c)
made parity a selected homomorphism of the grading monoid and refused a
supercommutative refinement without parity;
[8ec20b9](https://github.com/dzackgarza/research/commit/8ec20b945a1477d34a6ba9af8b80936a47e4e252)
separately recorded the owner's alternating-graded-algebra terminology
(Bourbaki, Algebra III §4.9). Both commits explicitly marked their old
implementation unverified. The distinction is mathematically necessary:
over ℤ/2, the group algebra on the order-two group, with identity in
degree zero and the nonidentity basis unit u in degree one, satisfies
signed commutativity (ordinary commutativity in characteristic two), but
u²=1. This rules out automatically adding the alternating property to
all supercommutative algebras. The present typed interface uses a selected
parity map, not the old Sage axiom hierarchy or another algebra class for
each conjunction of laws.
