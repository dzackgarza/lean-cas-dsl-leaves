# Algebras category implementation

The [concrete implementation tasks](tasks.md) must decompose every version below into
native construction, arrow/continuation and complete-version publication work.
Those full-version tasks are gated by [cas-dsl T172](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md#core-transport-gate).
The earlier [core witness](../089-core-transport-witnesses/spec.md) is a separate
bounded computational restriction and does not establish this version's completion.
Every version uses the [same public-API composition rule](../README.md#implementation-task-rules);
no later mathematical leaf gains a separate inheritance or saved-constructor mechanism.


Category: `cat.algebras`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public implementation interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). Engine selection and native APIs: [research.md](research.md). Follow the [project constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

Implement the specified category versions through their complete accepted interfaces and return the actual declared objects, maps, parameters and dependent results. Obtain their precise typed signatures and admitted forms from the released contract generated from the accepted mathematical declarations. Each version extends the previous version's supported domain.

## Workload and dependency closure

The [original statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md#catalgebras-algebras) records the concrete consumers of the mathematical rows, with the full [source statement routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json) and [spike computations](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.json). The old schedule and route-home convention are historical evidence, not the present owner or version rule. Use the actual accepted declaration and its retained map/parameter dependencies in the API below.

**Basic categorical foundation.** The ordinary constructions in the API table at each selected early domain are required independently of particular downstream research examples. Implement their actual universal maps and actions as part of the same category version.

**@0.** [algebras_schemes.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/algebras_schemes.cas). Required closure: Actual base and coefficient morphism → algebra or affine Spec, including actual placement. [022-commutative-rings](../022-commutative-rings/spec.md) and [023-fields](../023-fields/spec.md).

**@1.** [#9](https://github.com/dzackgarza/cas-dsl/issues/9) and [original variety specifications](https://github.com/dzackgarza/research/tree/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/variety_spec); [affine_varieties.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/variety_spec/affine_varieties.sage), [families.sage](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/variety_spec/families.sage). Required closure: Actual ring quotient/localization and tensor pushout → affine fibre product and base change → maps at the specified points. Differential relation/Jacobian → actual ideal/locus and induced immersion. [022-commutative-rings](../022-commutative-rings/spec.md)@3, [047-ideals-r](../047-ideals-r/spec.md)@1, [025-modules-r](../025-modules-r/spec.md)@2.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For R,A∈Ob(CommutativeRings), φ:R⟶_CommRing A gives Under.mk φ∈Ob(Algebras(R)) (the under category of R). Polynomial and multivariate polynomial algebras are Under.mk of the actual coefficient maps R⟶Polynomial R and R⟶MvPolynomial(Fin n,R). | obj.algebras.scalar_extension, obj.algebras.polynomials, obj.algebras.mv_polynomials; use the actual scalar-extension declaration and its parameters. |
| @0 | The actual named scalar algebras (ℤ⟶ℝ), (ℚ⟶ℝ), (ℤ⟶ℂ), (ℚ⟶ℂ), (ℝ⟶ℂ), each an object of the under category at its selected base. | obj.algebras.real_integer, obj.algebras.real_rational, obj.algebras.complex_integer, obj.algebras.complex_rational, obj.algebras.complex_real. |
| @0 | For A=(φ:R⟶A₀), B=(ψ:R⟶B₀), a map A⟶_Algebras(R)B is f:A₀⟶_CommRing B₀ with f∘φ=ψ. Forget:Algebras(R)⥤CommutativeRings sends A↦A₀ and the map to f. The structure map is the actual φ. | Actual algebra hom and coefficient map; fun.algebras.forget. Formal construction and forgetful interpretation may suffice without a computed leaf port. |
| @0 | For base R, the polynomial algebra on a finite variable set S is free commutative R-algebra with actual variable map S→U(A). Hom_Alg_R(R[S],B)≃U(B)^S by evaluation and its unique inverse extension. | Actual polynomial free-algebra adjunction (FOUNDATIONS §13.9 and Addendum Free Objects). |
| @0 | For commutative R, coproduct of polynomial R-algebras on finite variable sets is the free algebra on their disjoint union, with both inclusions and actual universal descent; for general admitted commutative R-algebras A,B the coproduct is A⊗_R B with its maps. Base change R→S is the corresponding algebra pushout, preserving coefficient and generator maps. | Ordinary free commutative algebra adjunction, relative tensor/pushout; initial polynomial presentations, including scalar extension of free polynomial algebras; general finite quotient presentations are @1. |
| @1 | Quotient by an ideal gives a presented R-algebra with actual coefficient/variable maps and projection; maps out correspond to variable images killing its defining relations. Compute these maps and compare two actual presentations when a selected iso is supplied. | FOUNDATIONS §13.9, §49 and Addendum Free Objects §10; actual polynomial and quotient algebra universal properties. |
| @1 | For A,B over R, their coproduct is A⊗_R B as a commutative algebra, with both algebra maps and descent of pairs of R-algebra maps. For q:R→S, restriction views an S-algebra as R-algebra via q, and extension sends A to S⊗_R A with actual unit and adjunction transposes. For affine geometry these are the ordinary coordinate-ring operations; the derived pushout uses the actual derived algebra model where requested. | Actual relative tensor/pushout of commutative algebras, FOUNDATIONS §§13,31,96; affine base-change comparison. |
| @1 | For A over R, Ω_{A/R}∈Mod_A with universal R-derivation d:A→U(Ω) (additive, Leibniz, zero on R); Hom_A(Ω,M)≃Der_R(A,M). For a polynomial presentation P=R[x_s:s∈S] and A=P/I, use the conormal sequence I/I²→Ω_{P/R}⊗_P A→Ω_{A/R}→0 with its actual conormal map, cokernel and universal derivation. Given a chosen generating family (r_j)_{j∈J} of I, the map A^{(J)}→I/I² (e_j↦r_j mod I²) factors the conormal presentation; only after choosing bases of A^{(J)} and Ω_{P/R}⊗_P A does the composite have its Jacobian matrix presentation, so the generating family itself is not a linear-map domain and the Jacobian matrix is not identified with the intrinsic conormal morphism. Retain the actual relations, generator images, dx_s, derivative map and comparison to the cotangent complex under its stated hypotheses. | [Stacks Project Differentials 02AT and conormal sequence 00RU](https://stacks.math.columbia.edu/tag/00RU); actual Kähler module, universal derivation, conormal map and coordinate comparison. |
| @1 | For selected finitely presented affine algebras, compute Krull dimension from the actual commutative ring and defining ideal. For the named finite polynomial extension the coefficient/generator maps are the actual algebra structure. | several_variables.cas; #9 affine_varieties.sage and families.sage; actual ring and module invariants. |

## Version 0

The actual selected commutative base ring and structure map R -> A, initially the polynomial and multivariate polynomial algebras over Q and C required by the source, and the registered scalar-extension examples. Use obj.algebras.polynomials/mv_polynomials/scalar_extension and fun.algebras.forget in Algebra/Algebras, and the named coefficient-map algebras in NamedCommutativeRings. Formal placements are settled by their actual structure and need no invented computational call. When a computation demands the actual constants or coefficient maps, preserve the selected morphism and ring parent.

## Version 1

For arbitrary selected commutative R-algebra structure maps R→A and R→B on the admitted finite polynomial presentations, the pushout has both actual maps and their equality on R. For supplied maps to C agreeing on R, return the unique algebra map from the pushout; for unequal restrictions reject before descent. Base change must transport relation coefficients through the supplied base map and retain the quotient projection; no reduction, radicalization, or field-of-fractions coercion. The same selected pushout realizes the affine fibre product. In particular R=ℚ[t], A=ℚ[x] with t↦x², and S=ℚ with t↦0 give ℚ[x]/(x²), whereas t↦x gives ℚ[x]/(x). The first has a nonzero square-zero class; neither identical underlying carriers before base change nor the number of geometric points determines the result.

Finite presentations of commutative algebras over the named exact fields and ℤ: polynomial quotient, algebra morphism descent, relative tensor/pushout, scalar extension and Kähler differentials. For norm and trace use finite free algebras with a chosen or computable basis. The quotient and relation computations use Ideals@1 and Modules@2 on exact polynomial-coefficient presented domains (Modules@1 supplies the ordinary integral/field cases).

## Implementation and verification

Use the accepted typed declarations at the stated domains. Bind the actual computational ports to the native APIs in research.md, retaining complete outputs and selected maps. Formal-only obligations use their declared formal path. Independent literal mathematics and continuations belong to the common kernel.
