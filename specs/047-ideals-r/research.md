# Ideals: native implementation research

Use the existing Sage/passagemath regular-ring ideal implementations,
not a parallel ideal or gcd algebra. For the first integer domain,
`ZZ.ideal([a_1,...,a_n])` constructs the actual generated ideal;
`ZZ.ideal(0)` is the zero ideal. Use native ideal equality, inclusion,
sum, `gens()` and the integer principal generator interface, normalizing
the integer generator to the nonnegative one. Retain the actual ring
and ideal throughout. For a requested generating family, its native
generators define the actual free cover by the selected basis and
linear-combination map. A returned native tuple is merely its
representation. Retain the original generating family if that actual
presentation was selected. Use native ring quotient and ideal
extension along the actual coefficient homomorphism when admitted.

For normalized gcd of a finite family, the engine may fuse
generation plus generator selection into its native integer gcd;
the required comparison is the generated ideal equality and
nonnegative normalization, not the private algorithm or its arity.
For a general commutative ring, Sage's ideal generator algorithms
have their actual coefficient-domain requirements. Singular and
Macaulay2 supply existing polynomial ideal/Gröbner algorithms for
the subsequent domains. Reuse the actual ideal and free cover;
a Gröbner basis is a selected generator presentation, and its
order/normalization are additional mathematical data.

Formal prior art: Mathlib `Ideal.span`, `Ideal.span_singleton_generator`,
`Finsupp.linearCombination`, `Finsupp.range_linearCombination`,
`IsBezout.span_gcd` and `span_gcd` in RingTheory/PrincipalIdealDomain,
and the existing [ideal category and functors](https://github.com/dzackgarza/lean-categories/blob/main/LeanCategories/Algebra/Ideals.lean).
See [the mathematical analysis](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/research.md#higher-categorical-semantics-and-intrinsic-invariants).

## Version-specific implementation choices

### Version 0

Use Sage integer ideals and the existing exact Sage module/map
implementation. The actual native ideal and selected free cover
give the declared inclusion and image factorization. Integer
annihilators of the restricted residue modules use the actual
scalar quotient kernel. A normalized principal generator is
a separate choice in the declared mathematical interface;
native integer and ideal encodings preserve that distinction.
