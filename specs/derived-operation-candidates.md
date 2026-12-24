# Candidate derived operations in the native task lists

This file records one inspection of the 91 specification directories at revision `c754eab`, made on 2026-12-17. The inspection read each `spec.md` in full and the version texts of each `tasks.md`. It looked for three classes of text:

| Class | Meaning | Candidates |
| --- | --- | ---: |
| R | A native binding, port or task for an operation that other published operations of the same or an earlier version derive. | 202 |
| A | Provider data that is not part of the stated mathematical interface. | 7 |
| N | A binding of an operation that a different leaf owns or binds. | 32 |

A row is a candidate. It is not a decision. **The [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces) now decides:** an operation is derived exactly if its item has the field `origin: derived` with the items from which it is obtained, and then no program is written for it. This file remains as the record of the places in the task lists that the inspection found.

The derivations below quote the specifications at the inspected revision. Three of the quoted statements have since been corrected in the specifications and are not to be used in the quoted form: the realized positions of an enumerated set (directory 046), the property of being finite free, there called `IsFiniteRank` (directory 059), and the finiteness hypothesis for tensor products of complexes (directory 081).

At the time of the inspection the following procedure applied. The formal action task of the version decides each candidate at lean-categories. When that task publishes the checked derived body, the native task binds no port for the operation ([implementation task rules](README.md#implementation-task-rules)). A candidate with low confidence names what is uncertain. Each quoted text was compared with its line at that revision. The check is an acceptance criterion of [cas-dsl#29](https://github.com/dzackgarza/cas-dsl/issues/29).

Paths are relative to the directory of each section.

## specs/000-feedback-loop
- rows read: 0 (no Mathematical API table); native tasks read: 4
- how this spec marks derived operations: no marking found (feedback-loop spec; no mathematical ports)
- findings: none

## specs/001-sets
- rows read: 78; native tasks read: 27
- how this spec marks derived operations: explicit per-port sentences in tasks, e.g. tasks.md:724 "`mor.sets.kaehler_coordinate` and `mor.sets.kaehler_from_coordinate` (...) and `mor.sets.polynomial_derivative`=coordinate∘d are kernel-evaluated composites with no native handler"; also the generic spec.md:38 sentence.
- findings:
  1. R, tasks.md:75, "`meth.contains`, `meth.set_eq`, `meth.cardinality`" (T001 native constructor/primitive list). Operations: membership, subset equality and cardinality. Derivation: contains = member_X∘⟨x,A⟩ (a field of pow.sets, bound in the same task) or the point-predicate functor; set_eq = equality on 𝒫(X); cardinality = object action of card: Core(Sets)⥤Cardinals. spec.md:133 says "For cardinality on that extent, the operation belongs to Core(Sets)". tasks.md:1004–1005 lists the same three families and says a "derived family is evaluated by the common kernel, not given a synthetic native" port. Confidence: medium.
  2. N, tasks.md:75 (same quote). meth.cardinality is also a native port of Core(Sets) (002 tasks.md:75 "`cat.core_sets@0`, including `meth.cardinality`"). meth.contains/meth.set_eq are also native ports of Subobjects(Sets) (006 tasks.md:75). So three leaves implement one published operation. Confidence: medium.
  3. R, tasks.md:104, "`mor.sets.equality`, `fun.sets.whole_subset`, `mor.sets.terminal`, `cmp.sets.singleton_terminal`" (T002 arrow-action bindings). (a) whole: X↦id_X, f↦(f,f) (spec.md:58) is fully determined by the published identity and the supplied f. tasks.md:1031 says "whole/domain actions execute their checked public bodies". Confidence: medium. (b) cmp.sets.singleton_terminal: Fin(1)→T is mor.sets.terminal. T→Fin(1) is the point finPoint(1,0) (num.sets.fin, bound in T001). Both are published in @0. Confidence: low.
  4. R, spec.md:64 "The latter is the object of functions Fin(k) ⟶ ZMod(n)." with tasks.md:197 "`obj.sets.integers_mod_power`" (T004 native list). Object: ZMod(n)^Fin(k). Derivation: obj.sets.maps(Fin(k), ZMod(n)) (@0 function object) applied to obj.sets.fin and obj.sets.integers_mod. Confidence: high.
  5. R, tasks.md:197, "`lim.sets.product`, `lim.sets.diagram`, `colim.sets.coproduct`, `colim.sets.diagram`, `obj.sets.two_subsets`, `obj.sets.permutations`, `lim.sets.pullback`". Operations: binary product, binary coproduct and pullback, bound as separate native constructors. Derivation: lim.sets.diagram/colim.sets.diagram evaluated at the discrete two-object shape and at the cospan shape. spec.md:73 requires those general finite (co)limits "including ... products/coproducts ... and pullbacks/pushouts". The spec's own gcd row (spec.md:86) treats a fixed-arity specialization as "not the primitive". Confidence: medium.
  6. R, tasks.md:227, "`mor.sets.diagram_limit_map`, `mor.sets.diagram_colimit_map`" (T005), and T023 tasks.md:944 "natural-transformation actions, image corestrictions and". Operations: lim(α) and colim(α). Derivation: lim(α) = diagram_limit_lift of the cone (α_j∘π_j) over lim D′. colim(α) = diagram_colimit_desc of (ι′_j∘α_j). Both use lift/desc, projections/injections and composition from the same version. Confidence: medium.
  7. R, tasks.md:227, "`mor.sets.direct_image`, `fun.sets.power_set`, `fun.sets.finite_subsets.direct_image`". Operation: the arrow actions of the covariant power-set functors. Derivation: they are mor.sets.direct_image, which is bound in the same list. Uncertain: the functor entries may be only registrations. Confidence: low.
  8. N, tasks.md:227, "`fun.core_sets.two_subsets`" in the Sets T005 list. This Core(Sets) functor is also bound by 002 T005 (002 tasks.md:226). Its arrow action is mor.sets.direct_image along e.forward, restricted to TwoSubsets (002 spec.md:42). Likewise obj.sets.two_subsets (tasks.md:197) and 002's meth.two_subsets (002 tasks.md:197) are the same object, required natively in two leaves. Confidence: medium.
  9. R, tasks.md:352, "`mor.sets.divide`". Operation: divide_M(a,u)=a·u⁻¹ (spec.md:81). Derivation: Monoids multiplication ∘ (id × (unit inclusion ∘ group inverse on U(M)^×)). Confidence: medium.
  10. N, tasks.md:352, "`fun.monoids.units`" in the Sets T008 binding list. spec.md:81 says "fun.monoids.units is Monoids-owned". Confidence: high.
  11. R, tasks.md:352, "`mor.sets.automorphism_forward`, `mor.sets.automorphism_backward`, `mor.sets.automorphism_evaluation`, `mor.sets.automorphism_inverse_evaluation`". Derivation: forward/backward are the two projections of the returned isomorphism datum a∈Aut(X). evaluation = ev∘(U(forward(a))×id), and inverse evaluation uses U(backward(a)). spec.md:82 itself says "use U(a) and U(a⁻¹)". Confidence: medium.
  12. R, tasks.md:476, "`mor.sets.polynomial_own_evaluation`, `mor.sets.polynomial_selected_evaluation`". Operation: eval_R. Derivation: eval_φ with φ = id_R (spec.md:90). Confidence: medium.
  13. R, tasks.md:476, "`mor.sets.polynomial_factorization_unit`, `mor.sets.polynomial_factorization_factors`" (T011 arrow bindings). spec.md:92 defines unit_R as "first projection followed by unit inclusion" and factorMultiset_R as "the second projection" of F_R. These are projections of the returned factorization datum. Confidence: medium.
  14. R, tasks.md:476, "`mor.sets.nat_prime_factors`, `mor.sets.nat_multiplicity`". Derivation: support_F∘fac and multiplicity_F∘(fac×id), restricted along ℕ⁺↪Z* (spec.md:88, same @3). support and count are Multiset.toFinset/count (spec.md:93). Uncertain: the integer fac and its maps are "Required upstream", so their publication at @3 is not yet established. Confidence: low.
  15. R, spec.md:101, "quadratic_B:U(M)⟶U(W), x↦B(x,x). For selected restriction N≤M, restrictedPairing:U(N)×U(N)⟶U(W)." This row registers formed_quadratic, restricted_form_pairing and formed_form_map as separate mor.sets ports. Derivation: quadratic_B = pairing_B∘Δ. restrictedPairing = pairing_B∘(incl×incl). formMap_B = the curried transpose of pairing_B (currying is published at @1, spec.md:75). formed_pairing = bilin_module_pairing at formMap_B. Confidence: medium.
  16. R, spec.md:102, "each constants map U(R)⟶U(AdjoinRoot(p))". This row registers mor.sets.f9_x_constants, f9_y_constants, rational_dual_x_constants and rational_dual_y_constants. Derivation: the forgetful functor U applied to the ring map R→AdjoinRoot(p). The row says "actual ring comparisons at CommutativeRings". Uncertain: whether CommutativeRings publishes that ring map. Confidence: low.
  17. R, spec.md:95, "rows_{n,R}:V_n(V_n(U(R)))⟶M_n(R)" (mor.sets.matrix_rows). This is a coordinate conversion. M_n(R)=Matrix(Fin n,Fin n,R) is by definition Fin n→Fin n→U(R) = V_n(V_n(U(R))), so rows is the identity/currying comparison (spec.md:75). Confidence: low.
  18. R, spec.md:96, "mor.sets.matrix_rank is the existing natural-valued finite observation (require explicit finrank reading and the public cardinal-valued rank construction)". The same holds for mor.sets.span_dim (spec.md:97). Derivation: finite natural observation ∘ (cardinal rank of the image submodule). The row itself defines rank as that composite but keeps the natural-valued port as a separate registration. Confidence: low.
  19. R, tasks.md:955, "image/coimage data of f, return the actual comparison c:Q→I with" (T023). Derivation: c = diagram_colimit_desc of the coequalizer q:X↠Q (kernel pair) applied to e, which is constant on the kernel pair. This uses the desc bound in the same task. The inverse d is not claimed derivable. Confidence: low.
  20. R, tasks.md:600, "`mor.sets.complex_abs`". Derivation: real_sqrt∘(re²+im²), using re, im and real_sqrt from the same task and real ring operations. Uncertain: the ring operations are owned by Rings, not this leaf. Confidence: low.

## specs/002-core-sets
- rows read: 9; native tasks read: 9
- how this spec marks derived operations: only the generic sentence, spec.md:30 "formal constructions or already selected composites require no extra native operation"; row text such as spec.md:41 "use ordinary composition and inverse".
- findings:
  1. R, tasks.md:226, "`mor.core_sets.fin_rev`, `cmp.sets.fin_reversal`, `fun.core_sets.two_subsets`, `fun.core_sets.automorphisms`". (a) coreRev_n = mor.core_sets.specified_iso applied to (mor.sets.fin_rev, mor.sets.fin_rev): the @0 constructor applied to the Sets@1 map. (b) two_subsets arrow action = mor.sets.direct_image along e.forward, restricted to TwoSubsets (spec.md:42). (c) the Aut arrow action is conjugation a↦e∘a∘e⁻¹ (spec.md:44): composition and inverse. Confidence: medium.
  2. R, tasks.md:348, "`fun.core_sets.automorphisms`, `fun.core_sets.endomorphisms`, `cell.core_sets.automorphisms_units`, `fun.sets.cardinality`". (a) The End/Aut arrow actions are conjugation (spec.md:45). Confidence: medium. (b) Aut(X)≅Units(End(X)) is fun.monoids.units applied to End(X), with the point comparison. Confidence: low. (c) The fun.sets.cardinality arrow action (also tasks.md:104 "`mor.core_sets.specified_iso`, `fun.sets.cardinality`") sends e to the unique equality arrow of Disc(Cardinal). The object action fully determines it. Confidence: low.
  3. N, tasks.md:197, "`cat.core_sets@1`, including `meth.two_subsets`". The TwoSubsets object is also a native port of Sets (001 tasks.md:197 obj.sets.two_subsets). See 001 finding 8. Confidence: medium.

## specs/003-cardinals
- rows read: 6; native tasks read: 6
- how this spec marks derived operations: generic sentence spec.md:26 "formal constructions or already selected composites require no extra native operation"; spec.md:41 "These are formal invariant computations".
- findings:
  1. R, tasks.md:102, "`cat.cardinals@0`, including `fun.cardinals.to_cardinalities`". Operation: CardinalsToCardinalities (spec.md:37). Derivation: the object action ⟨κ⟩↦κ is a projection of the discrete object. The arrow action is the unique reflexive arrow of the thin target. No native computation exists. Confidence: medium.
  2. R, tasks.md:77, "Sage ZZ arbitrary-precision values for finite cardinal data, exact product/sum/power." spec.md:38 says "Finite cardinal sum and product are induced by disjoint union and cartesian product of representatives." Exponentiation is induced by function objects. Derivation: card∘(⊔ / × / function object)∘(Fin representative). The text does not state the native integer arithmetic as a realization of that composite. Uncertain: the spec may intend native arithmetic as the realization. Confidence: low.

## specs/004-cardinalities
- rows read: 4; native tasks read: 3
- how this spec marks derived operations: owner attribution, spec.md:33 "fun.cardinals.to_cardinalities is Cardinals-owned; no duplicate ordering based on wire tags."
- findings:
  1. N, tasks.md:102, "`cat.cardinalities@0`, including `fun.cardinals.to_cardinalities`". This leaf binds a functor that its own spec.md:33 assigns to Cardinals. 003 T002 (003 tasks.md:102) binds the same functor. Confidence: high.

## specs/005-finite-sets
- rows read: 11; native tasks read: 6
- how this spec marks derived operations: spec.md:39 "no duplicate generic set arithmetic"; tasks.md:201 "FiniteToCountable is a formal action on that same object/map."
- findings:
  1. R, tasks.md:75, "`obj.finite_sets.fin`, `clf.sets.finite`, `graph.finite_sets`, `prop.is_finite`". (a) finiteFin(n) = clf.sets.finite applied to obj.sets.fin(n) (Sets@0). (b) graph.finite_sets = graph.sets on U(X),U(Y), admitted through the full classifier (spec.md:36–37: forget returns the carrier and the actual function). Confidence: medium.
  2. R, tasks.md:197, "`obj.finite_sets.integer_square_bound`, `clf.sets.finite`". Derivation: clf.sets.finite applied to the Sets@2 object obj.sets.integer_square_bound. Confidence: medium.
  3. N, same task as finding 2. Sets T008 also binds the admission of the same extent to FiniteSets: 001 tasks.md:352 "`mor.sets.integer_square_bound_subset`, `mor.sets.integer_square_bound_admitted`" (001 spec.md:84 "its actual admission to FiniteSets"). Two leaves implement one classifier lift. Confidence: medium.

## specs/006-subobjects-sets
- rows read: 8; native tasks read: 12
- how this spec marks derived operations: spec.md:41 "Use Sets@1 image/pullback/mono factor, existing power-object classification and BooleanAlgebras@0; no duplicate subobject lattice evaluator."
- findings:
  1. R, tasks.md:75, "`cat.subobjects_sets@0`, including `meth.contains`, `meth.set_eq`". spec.md:40 says "Obtain them through the actual core and predicate-element functors" (fun.subsets.* at Core(Subobjects)). contains = image membership of i_S. The same methods are also native ports in 001 T001 (see 001 finding 2). Confidence: medium.
  2. N, tasks.md:105, "`fun.subobjects_sets.domain`, `fun.subsets.contains`, `fun.subsets.set_eq`". spec.md:40 places fun.subsets.contains/set_eq at Core(Subobjects) (the 042 leaf), but this Subobjects(Sets) task binds them. Confidence: medium.
  3. R, tasks.md:105 (same quote), fun.subobjects_sets.domain. Derivation: a projection of the mono-arrow datum, S=(i:E↪X)↦E and (a,b)↦a (spec.md:38–39). 001 tasks.md:1031 says whole/domain actions "execute their checked public bodies". Confidence: medium.
  4. R, tasks.md:79, "Reuse Sage Set on decoded values, native intersection/union and the inclusion map from actual extent to ambient". spec.md:41 defines "intersection is pullback, union is image of the coproduct map" and forbids a duplicate lattice evaluator. The text does not present the native routines as a realization of those Sets@1 composites. Confidence: medium.
  5. R, tasks.md:202, "Use native finite maps, Set membership, direct image by application and inverse-image filtering on the actual finite domains". spec.md:43 defines f_! as the image factorization of f∘i and f^* as the selected pullback, and says to reuse Sets@1. So Subobjects(Sets) gets its own direct-image and preimage algorithms. Confidence: medium.

## specs/007-boolean-algebras
- rows read: 6; native tasks read: 6
- how this spec marks derived operations: the general clause at spec.md:26 ("formal constructions or already selected composites require no extra native operation") and per-row text, e.g. spec.md:36 "Derive complement by the registered difference; no new port."
- findings:
  1. R, tasks.md:75 (with spec.md:35, tasks.md:79, tasks.md:201): "`op.boolean_algebras.diff`, `op.boolean_algebras.symm_diff`, `op.boolean_algebras.subset`". Operation: symm_diff. Composite: symmDiff(A,B)=union(diff(A,B),diff(B,A)). union and diff are @0 ports. Native work binds Sage symmetric_difference (v0) and SymPy SymmetricDifference (v1) as a separate port. Confidence: high.
  2. R, tasks.md:75 (spec.md:35): "`op.boolean_algebras.union`, `op.boolean_algebras.inter`, `op.boolean_algebras.diff`". Operation: inter. Composite: inter(A,B)=diff(A,diff(A,B)) in every Boolean algebra. Only one of {inter, diff} is needed with union. Confidence: medium. The text can choose either one as the primitive, but it does not need both.
  3. R, tasks.md:75 (spec.md:35 "subset_B:U(B)×U(B)⟶Ω, the selected order predicate"): Operation: subset. Composite: subset(A,B) iff diff(A,B) equals the bottom point. This uses the existing empty power-object point (spec.md:36) and extensional equality of power-object points (spec.md:43, "native extensional equality"). Confidence: low. The inspection could not confirm that an equality predicate on U(B) is a published @0 operation.

## specs/008-partial-orders
- rows read: 6; native tasks read: 6
- how this spec marks derived operations: only the general clause at spec.md:26: "formal constructions or already selected composites require no extra native operation."
- findings:
  1. R, tasks.md:201 (with spec.md:39): "**Native work:** Use the actual ZZ/QQ/AA comparison at the selected order; preserve underlying map and relation." Operation: le_P on P=LinearOrders⥤PartialOrders(L) for L∈{ℕ,ℤ,ℚ,ℝ_alg}, and its forgetful action. Composite: le_P equals op.linear_orders.le(L). The forgetful action equals fun.linear_orders.forget (009@1). Both are published by the image of fun.linear_orders.to_partial_orders. spec.md:43 asks for two independent families that must "agree as an entire typed operation family", which shows that the 008 leaf duplicates them. Confidence: medium.

## specs/009-linear-orders
- rows read: 5; native tasks read: 9 (T001-T006 and the narrow T007-T009)
- how this spec marks derived operations: the general clause at spec.md:26, and spec.md:37: "register the dual functor, `cmp.linear_orders.double_dual` from dualEquiv.unitIso, and needed finite constructor at the formal owner."
- findings:
  1. R, tasks.md:104 (spec.md:36): "`fun.linear_orders.to_partial_orders`, `fun.linear_orders.forget`". Operation: fun.linear_orders.forget. Composite: fun.partial_orders.forget ∘ fun.linear_orders.to_partial_orders. Both are published @0 (008 T002, 009 T002). Confidence: high.
  2. R, tasks.md:104: "`cmp.linear_orders.carrier`, `cmp.linear_orders.double_dual`". Operation: the carrier comparison and the double-dual unit, bound in a leaf arrow task. Composite: when forget is the composite of finding 1, every carrier component is an identity of the composite functors. spec.md:37 puts double_dual at the formal owner (dualEquiv.unitIso). Confidence: low. The leaf task can mean only wiring, not a native computation.
  3. R, tasks.md:75 (spec.md:36): "`op.linear_orders.le`, `op.linear_orders.lt`". Operation: lt_L. Composite: lt(x,y)=¬le(y,x) on a total order, or le(x,y)∧¬(x=y). Confidence: medium. This needs a published negation/conjunction on Ω, which the inspection did not confirm in this group.
  4. R, tasks.md:363-364: "signature, exact rational/real order and equality, and the genuine NNReal point admission/inclusion/zero/addition/maximum families." Operation: NNReal zero, addition and maximum. Composite: zero=admit(0_ℝ); a+b=admit(incl(a)+incl(b)); max(a,b)=select by le_ℝ(incl(a),incl(b)). The control at tasks.md:374 ("Addition/max commute with that inclusion") is this defining equation. Confidence: low. The inspection could not confirm that real addition is a published operation on this narrow domain.
  5. R, tasks.md:318-319: "Bind the actual rational-polynomial/rational-bound inputs and generated exact Isolates object, inclusion/projections and admission". Operation: the p/a/b projections of an Isolates point. Composite: product projections of Polynomial(Q)×Q×Q composed with the Isolates inclusion. Confidence: low. "generated" can mean that the contract supplies these projections.

## specs/010-magmas
- rows read: 6; native tasks read: 3
- how this spec marks derived operations: spec.md:53: "it is the selected classifier projection, not a further native operation or an independent object search."
- findings:
  1. N, tasks.md:79: "Use native scalar-parent multiplication when forgetting a ring." Operation: the magma operation of a ring after the forgetful functor. The published route Rings⥤Monoids⥤Semigroups⥤Magmas already gives this operation as op.rings.mul / op.monoids.mul, a public result of the ring leaf. Here the magma leaf must accept the ring leaf's native parent and multiply it again. Confidence: medium.

## specs/011-semigroups
- rows read: 6; native tasks read: 3
- how this spec marks derived operations: spec.md:37: "use Magmas@0, not a second multiplication algorithm."
- findings: none

## specs/012-monoids
- rows read: 8; native tasks read: 3
- how this spec marks derived operations: spec.md:38: "mor.sets.monoid_power is Sets-owned; no separate incompatible power."
- findings:
  1. R, tasks.md:75 and tasks.md:104 (spec.md:37): "`cat.monoids@0`, including `op.monoids.mul`, `op.monoids.one`, `meth.units`" / "`fun.monoids.semigroup`". Operation: op.monoids.mul and fun.monoids.semigroup are both bound. Composite: mul_M is the magma operation of forget(fun.monoids.semigroup(M)) (011 spec.md:37 "Use that morphism for multiplication"). Conversely, toSemigroup(M) is the Semigroups constructor applied to (U(M), mul_M). One of the two is derived. Confidence: medium.
  2. R, tasks.md:104 and tasks.md:79: "`mor.sets.monoid_power`" / "native positive/zero powers on table objects". Operation: natural power. Composite: power(a,0)=one, power(a,n+1)=power(a,n)*a. 021 tasks.md:162-163 classifies mor.sets.monoid_power as a public family where "a checked derived family is evaluated by the common kernel, not given a synthetic native port". Confidence: high.

## specs/013-groups
- rows read: 18; native tasks read: 6
- how this spec marks derived operations: the general clause at spec.md:28, and spec.md:45: "cardinality uses the selected underlying-set/core functor and returns a cardinal object."
- findings:
  1. R, tasks.md:77 and tasks.md:81 (spec.md:45): "`prop.is_finite`, `meth.cardinality`" / "Kernel, Size, IsAbelian". Operation: meth.cardinality. Composite: cardinality(U(G)), the forgetful functor then the Sets cardinality. This is the same pattern as control example 1, and spec.md:45 states this route. The task still binds GAP Size as a port. Confidence: high.
  2. R, tasks.md:77: "`prop.is_finite`". Operation: finiteness of G. Composite: Sets finiteness of U(G). Confidence: medium.
  3. R, tasks.md:77: "`prop.is_abelian`, `prop.is_commutative`". Operation: two native commutativity decisions. Composite: is_abelian(G)=is_commutative(fun.groups.monoid(G)), or the same proposition on the underlying magma. Confidence: medium.
  4. R, tasks.md:77 (spec.md:39 "for M∈Ob(Monoids), its units group (M^×)∈Ob(Groups)"): "`obj.groups.units`". Operation: obj.groups.units. Composite: the object action of fun.monoids.units, already bound in 012 tasks.md:104. Confidence: high.
  5. R, tasks.md:77 (spec.md:41): "`lim.groups.kernel`". Operation: kernel cone of f. Composite: the equalizer of f and trivial_{G,H}. spec.md:48 publishes equalizers of arbitrary parallel homomorphisms. Confidence: medium.
  6. R, tasks.md:106 (spec.md:41): "`mor.groups.identity`, `mor.groups.trivial`". Operation: trivial_{G,H}. Composite: G→1→H, from terminal and initial maps ("The trivial group is initial and terminal", spec.md:48), or the constant one_H. Confidence: medium.
  7. R, tasks.md:106 (spec.md:44): "`mor.groups.automorphism_forward`, `mor.groups.automorphism_backward`". Operation: backward_G(a). Composite: forward_G(inverse_{Aut(G)}(a)), with op.groups.inverse published @0. Confidence: high.
  8. R, tasks.md:106: "`mor.groups.identity`". Operation: identity arrow. Composite: the empty composite. This is generic categorical structure, not a leaf primitive. Confidence: low.
  9. R, tasks.md:77 (spec.md:39): "`obj.groups.cyclic`, `obj.groups.cyclic_quotient`". Operation: Multiplicative(ZMod n), Multiplicative(ℤ/nℤ). Composite: fun.additive_groups.to_groups ∘ fun.rings.additive_group applied to obj.rings.integers_mod(n), or to the quotient ring. Confidence: low. This depends on cross-category version order and on whether that composite is the selected object.
  10. N, tasks.md:205 (with tasks.md:178): "retain matrix representation from lattice provider." Operation: the elements of the integral orthogonal groups. Here the groups leaf must retain and read the lattice provider's matrix representation. It does not consume the lattice leaf's published group and element maps. This is the same pattern as control example 3. Confidence: low. The matrices can be the stated interface of an "integral matrix group".

## specs/014-additive-magmas
- rows read: 5; native tasks read: 3
- how this spec marks derived operations: only the general clause at spec.md:24: "formal constructions or already selected composites require no extra native operation."
- findings: none

## specs/015-additive-semigroups
- rows read: 5; native tasks read: 3
- how this spec marks derived operations: spec.md:44: "Addition is the selected underlying additive map, not a second local evaluator."
- findings: none

## specs/016-additive-monoids
- rows read: 6; native tasks read: 3
- how this spec marks derived operations: only the general clause at spec.md:26: "formal constructions or already selected composites require no extra native operation."
- findings:
  1. R, tasks.md:75: "`obj.additive_monoids.vectors`, `op.additive_monoids.add`, `bind.sets.finite_sum`". Operation: op.additive_monoids.add, bound again. Composite: the addition of the image under the AdditiveMonoids→AdditiveSemigroups→AdditiveMagmas projections (015 spec.md:33), already bound at 014 tasks.md:75. Confidence: medium.
  2. R, tasks.md:75 (spec.md:36): Operation: bind.sets.finite_sum. Composite: the fold of add with empty sum zero. 021 tasks.md:162-163 declares this family derived and evaluated by the kernel. spec.md:36 also puts it at the AdditiveCommutativeMonoids parameter, and 018 tasks.md:75 binds it again. Confidence: high.
  3. R, tasks.md:104 (spec.md:35): "`fun.additive_monoids.underlying`". Operation: forget AdditiveMonoids⥤Sets. Composite: AdditiveMagmas forget ∘ (AdditiveSemigroups→AdditiveMagmas) ∘ (AdditiveMonoids→AdditiveSemigroups). Confidence: medium.
  4. R, tasks.md:75 (spec.md:34): Operation: obj.additive_monoids.vectors, A^Fin(n). Composite: the n-fold product with componentwise operations (spec.md:38). Confidence: low. spec.md:38 states products only for admitted finite tables, so the composite may not exist on ℚ^n at this version.

## specs/017-additive-groups
- rows read: 7; native tasks read: 3
- how this spec marks derived operations: only the general clause at spec.md:26: "formal constructions or already selected composites require no extra native operation."
- findings:
  1. R, tasks.md:102 (spec.md:36; tasks.md:52 "the published actual identity-map family"): "`cell.additive_groups.carrier`". Operation: the carrier natural isomorphism, bound in a leaf arrow task. Composite: its components are the identity maps of the two composite carrier functors. This comparison is formal. Confidence: low.

## specs/018-additive-commutative-monoids
- rows read: 5; native tasks read: 3
- how this spec marks derived operations: spec.md:35: "Use add_A:U(A)×U(A)⟶U(A), zero_A:1⟶U(A) via the actual underlying additive monoid."
- findings:
  1. R, tasks.md:75 (spec.md:35): "`cat.additive_commutative_monoids@0`, including `op.additive_monoids.add`, `bind.sets.finite_sum`". Operation: op.additive_monoids.add, bound a third time. Composite: add of fun.additive_commutative_monoids.additive_monoid(A). spec.md:35 gives this route itself. Confidence: high.
  2. R, tasks.md:75, tasks.md:79 and tasks.md:104: "Use native sum of a finite indexed family at its selected parent and zero()" / "`mor.sets.finite_sum`". Operation: finite_sum / bind.sets.finite_sum. Composite: the commutative fold of add with zero. 021 tasks.md:162-163 says this is a kernel-evaluated derived family. Confidence: high.

## specs/019-semirings
- rows read: 4; native tasks read: 3
- how this spec marks derived operations: spec.md:41: "A nonnegative numeral is its admitted unit-sum map, and a natural power uses the selected multiplication."
- findings:
  1. R, tasks.md:73 (spec.md:32, spec.md:41): "`num.semirings`, `op.semirings.add`, `op.semirings.mul`, `op.semirings.pow`". Operation: op.semirings.pow (fixed k). Composite: pow_k(x)=mul(x,pow_{k-1}(x)), pow_0=one. Confidence: high.
  2. R, tasks.md:73 (spec.md:35 "the unique map ℕ→S sends n to the sum of n copies of one"): Operation: num.semirings. Composite: the k-fold add of one, with numeral 0 = zero. Confidence: high.
  3. R, tasks.md:73 and tasks.md:102: Operation: op.semirings.mul. Composite: op.monoids.mul(fun.semirings.monoid(S)), with fun.semirings.monoid bound in the same version. Confidence: medium.
  4. R, tasks.md:102 (spec.md:33): "`fun.semirings.monoid`, `fun.semirings.forget`, `cell.semirings.carrier`". Operation: fun.semirings.forget, and the carrier cell that compares it. Composite: Magmas forget ∘ Semigroups⥤Magmas ∘ fun.monoids.semigroup ∘ fun.semirings.monoid. When forget is this composite, the cell components are identities. Confidence: high for forget, low for the cell.

## specs/020-rings
- rows read: 17; native tasks read: 12
- how this spec marks derived operations: spec.md:41: "Subtraction is addition composed with negation."
- findings:
  1. R, tasks.md:104 (spec.md:43): "`fun.rings.multiplicative_monoid`, `fun.rings.additive_group`, `fun.rings.additive_commutative_monoid`, `fun.rings.semiring`". Operation: Rings⥤Monoids. Composite: fun.semirings.monoid ∘ fun.rings.semiring. Both are published @0. Confidence: high.
  2. R, tasks.md:75 (spec.md:41): "`num.rings`, `op.rings.add`, `op.rings.mul`, `op.rings.neg`, `op.rings.pow`". Operation: op.rings.add/mul/pow and num.rings (k∈ℕ). Composite: the semiring ports at fun.rings.semiring(R). In the same way, pow is the k-fold mul and numerals are the k-fold sum of one (019 findings 1-2). Confidence: medium.
  3. R, tasks.md:104 (spec.md:43): "`cmp.rings.carrier`". Operation: the carrier-route comparison. Composite: the identity components of composite forgetful functors. It exists because the multi-step forgets are separate ports. Confidence: low.
  4. R, tasks.md:203 (spec.md:50 "charpoly by det(tI−A) in R[t]"; "rank is the cardinal rank of the actual linear map"): "native coefficient maps/hom, determinant/trace/charpoly/rank/inverse calls with actual source/target." Operation: charpoly and rank as native calls. Composite: charpoly=det(t·I−A_{R[t]}), from det, the induced coefficient map, the variable, mul, neg and add. rank is the rank of the image of the linear map. Confidence: medium.
  5. N, tasks.md:203 against spec.md:48 "Matrix det/rank/etc remain Sets-owned.": Operation: det/trace/rank/charpoly in the Rings@1 native work. Here the Rings leaf must implement operations that the text gives to the Sets owner. Confidence: low.

## specs/021-commutative-monoids
- rows read: 7; native tasks read: 9 (T001-T003, the narrow selected-folds T004-T006 and selected-divisibility T007-T009)
- how this spec marks derived operations: spec.md:35 routes the operations "at the actual monoid". tasks.md:162-163 also states: "a checked derived family is evaluated by the common kernel, not given a synthetic native port."
- findings:
  1. R, tasks.md:75 (spec.md:35): "`cat.commutative_monoids@0`, including `op.monoids.mul`, `op.monoids.one`, `bind.sets.finite_product`". Operation: op.monoids.mul and op.monoids.one, bound again. Composite: the same ports at fun.commutative_monoids.monoid(M), already bound in 012 tasks.md:75. Confidence: high.
  2. R, tasks.md:75 and tasks.md:104: "`fun.commutative_monoids.monoid`, `mor.sets.monoid_power`, `mor.sets.finite_product`". Operation: bind.sets.finite_product, mor.sets.finite_product and mor.sets.monoid_power. Composite: the folds and powers of mul and one. The same file's tasks.md:162-163 calls these kernel-evaluated derived families. Confidence: high.
  3. R, tasks.md:311: "Use the selected native normalized gcd family, retaining the actual finite input maps into its parent." Operation: the finite-family gcd. Composite: the fold of a binary gcd (identity 0), then normalization. Confidence: low. The text names only mor.sets.gcd (tasks.md:261), so the binary gcd may not be a separate published operation.

## specs/022-commutative-rings
- rows read: 15; native tasks read: 12
- how this spec marks derived operations: derivations stated inline per row; example spec.md:70 "This follows from the polynomial and quotient universal properties."
- findings: 
  1. **R** — 022-commutative-rings/tasks.md:104 — "`fun.commutative_rings.ring`, `fun.commutative_rings.multiplicative_commutative_monoid`" — operation: native arrow-action binding (T002) of the forgetful functors CommutativeRings⥤Rings and CommutativeRings⥤CommutativeMonoids — derivation/non-interface data: CommutativeRings⥤Rings is the classifier projection (full replete refinement), not a computation; the monoid functor is that projection followed by the Rings multiplicative-monoid functor (spec.md:39 "Arithmetic via the selected Rings functor"). 023/spec.md:63 treats the analogous field classifier forget as "not a further native operation". — confidence: low: depends on whether the formal owner declares CommRing as a classifier refinement of Rings and publishes a Rings multiplicative-monoid functor
  2. **R** — 022-commutative-rings/tasks.md:197 — "`obj.commutative_rings.f9_x`, `obj.commutative_rings.f9_y`, `obj.commutative_rings.rational_dual_x`, `obj.commutative_rings.rational_dual_y`" — operation: native constructors (T004) for four named rings — derivation/non-interface data: each is a value of the same-version constructor obj.commutative_rings.polynomial_quotient (AdjoinRoot p, spec.md:43) at a fixed coefficient ring and polynomial; 023/spec.md:41 calls F9x/F9y "the two actual quotient rings" — confidence: medium: the exact defining polynomials are not stated in these files
  3. **R** — 022-commutative-rings/spec.md:40 — "Compute ideal-valued kernel, actual image and comparison R/ker φ≅im φ" — operation: comparison R/ker φ≅im φ — derivation/non-interface data: descent of the corestriction R→im φ along the published quotient map (the induced morphism R/I→S/J of the same row, with I=ker φ); the inverse is the inverse of that descended map — confidence: low: no task lists it as a separate port, and it is not stated whether CommutativeRings publishes the image corestriction

## specs/023-fields
- rows read: 8; native tasks read: 9
- how this spec marks derived operations: explicit "not a further native operation" for the classifier forget; example spec.md:63 "it is the selected classifier projection, not a further native operation"
- findings: 
  1. **R** — 023-fields/tasks.md:104 — "`cat.fields@0`, including `mor.sets.divide`" — operation: native arrow port (T002) for division divide:U(K)×U(K)^×⟶U(K) — derivation/non-interface data: multiplication of the Rings functor composed with id×(inclusion∘inverse); spec.md:39 itself gives "its composite with the inclusion gives U(K)^×⟶U(K)" — confidence: high
  2. **N** — 023-fields/tasks.md:75 — "`clf.commutative_rings.field`, `op.groups.inverse`" — operation: Fields leaf binds the Groups operation op.groups.inverse as a native primitive (T001) — derivation/non-interface data: spec.md:39 says inversion "is the Groups inverse map on the actual units group"; the Groups interface supplies inverse once the units group exists, and tasks.md:79 says the unit point already "includes inverse and underlying value" (a projection of the returned unit datum) — confidence: medium
  3. **N** — 023-fields/tasks.md:228 — "`cat.fields@1`, including `cmp.f9.translation`" — operation: Fields leaf connects cmp.f9.translation (T005); 022/tasks.md:226 (T005) binds the same declaration — derivation/non-interface data: spec.md:41: "comparison belongs to CommutativeRings, field evidence is actual"; the field isomorphism is the CommutativeRings isomorphism through the full classifier clf.commutative_rings.field — confidence: high
  4. **R** — 023-fields/tasks.md:345 — "Check conjugation and actual real/imaginary maps on1+i√2" — operation: real-part and imaginary-part maps ℂ→ℝ — derivation/non-interface data: Re z=(z+z̄)/2 and Im z=(z−z̄)/(2i) from conjugation, field arithmetic and the inclusion ℝ→ℂ — confidence: low: the corestriction of the result to ℝ needs a published factorization through ℝ→ℂ; no task names a separate port

## specs/024-core-groups
- rows read: 6; native tasks read: 6
- how this spec marks derived operations: only the generic per-spec sentence (also in every spec, e.g. 028 line 28), and tasks.md line 78 "derived compositions require no extra port"; example spec.md:28 "formal constructions or already selected composites require no extra native operation"
- findings: 
  1. **R** — 024-core-groups/tasks.md:104 — "`fun.core_groups.automorphisms`, `fun.core_groups.endomorphisms`" — operation: arrow action of Aut/End along e:G≅H (T002), realized natively per tasks.md:79 "conjugate by the supplied forward/inverse mapping" — derivation/non-interface data: a↦e∘a∘e⁻¹ (spec.md:37) is a composite of Groups composition with the selected maps e and e⁻¹ — confidence: medium
  2. **R** — 024-core-groups/spec.md:38 — "e↦its actual restriction to the center together with e on the ambient" — operation: arrow action of Center:Core(Groups)⥤Subobjects(Groups), bound as fun.core_groups.centers in T002 (tasks.md:104) — derivation/non-interface data: the unique factor of e∘ι_{Z(G)} through the mono ι_{Z(H)} — confidence: low: depends on Subobjects(Groups) publishing factorization through a mono

## specs/025-modules-r
- rows read: 29; native tasks read: 21
- how this spec marks derived operations: inline "the actual composite" and tasks.md:671 "Derived families execute in the common evaluator, not new native forwarding ports"; example spec.md:45 "coimageImageFactorization:M⟶N the actual composite"
- findings: 
  1. **R** — 025-modules-r/tasks.md:75 — "`obj.modules.subobject_domain`, `obj.modules.subobject_ambient`, `incl.modules.chosen_subobject`" — operation: native Modules primitives (T001; also the narrow interface at tasks.md:505) for domain, ambient and inclusion of a subobject — derivation/non-interface data: projections of the subobject datum (i:L↪M); 028 publishes them as fun.subobjects_modules.domain/inclusion and meth.submodule_domain/inclusion (028/tasks.md:75,104) — confidence: high
  2. **R** — 025-modules-r/tasks.md:104 — "`mor.modules.image_to_coimage`, `mor.modules.factor_thru_image`" — operation: native arrow port (T002) for factorThruImage; spec.md:45 also declares factor_thru_coimage — derivation/non-interface data: factorThruImage=coimageToImage∘coimageProjection and factorThruCoimage=imageInclusion∘coimageToImage, all published in the same row; spec.md:45 marks only coimageImageFactorization as "the actual composite" — confidence: high
  3. **R** — 025-modules-r/tasks.md:534 — "Keep both endpoints of the existing categorical-kernel/linearKernel comparison and both comparison maps." — operation: mor.modules.kernel_to_linear_kernel and mor.modules.linear_kernel_to_kernel, native ports in T002 (tasks.md:104) — derivation/non-interface data: linear_kernel_to_kernel is the factor of linear_kernel_inclusion through the chosen kernel (T014: "Supply the factor of every admitted zero composite through the chosen kernel"); the reverse is the factor of kernel_inclusion through the mono linear_kernel_inclusion — confidence: medium
  4. **R** — 025-modules-r/tasks.md:559 — "For a commuting square (a,b), return the kernel map k with i_g∘k=a∘i_f and the image map with j_g∘imMap=b∘j_f" — operation: native kernel map and image map of a square (T014) — derivation/non-interface data: k is the factor of a∘i_f through the chosen kernel of g (published in the same task); the image map is the factor of b∘j_f through the mono j_g; 027 T002 binds the same square actions as fun.arrows_modules.kernel/image — confidence: medium
  5. **N** — 025-modules-r/tasks.md:505 — "`fun.arrows_modules.image`, `fun.arrows_modules.kernel`, `fun.modules.rank`" — operation: the Modules narrow interface (selected-module-constructions) binds functors that 027 (fun.arrows_modules.*) and 030 (fun.modules.rank) publish — derivation/non-interface data: the same declarations are bound at 027/tasks.md:104 and 030/tasks.md:104 — confidence: medium
  6. **R** — 025-modules-r/tasks.md:668 — "Bind actual Hom and tensor arrow actions, evaluation," — operation: native binding (T017) of evaluation, curry/uncurry and the Hom/tensor arrow actions beside the closed-adjunction unit/counit — derivation/non-interface data: evaluation is the counit; curry/uncurry are the adjunction transposes built from unit/counit and the functor actions (026/spec.md:53: "The transpose maps are compositions using the selected functor actions and unit/counit, not new primitive ports"); Hom(u,v)=post_v∘pre_u (spec.md:48 publishes pre/postcomposition). The sentence "Derived families execute in the common evaluator" does not say which of these are derived — confidence: medium
  7. **A** — 025-modules-r/tasks.md:609 — "(m⊗n)_(i,j)=m_i n_j in the declared pair-index order" — operation: public checks on a flattened tensor coordinate layout, with frames as public inputs (tasks.md:613-614 "The selected frame, scalar parent and both endpoints remain actual public inputs"); T016 control tasks.md:645-646 requires "pair-coordinate values(3,4,5,6,8,10)" — derivation/non-interface data: the interface gives a tensor basis indexed by I×J (spec.md:50); a linear ordering of I×J and an mn-coordinate vector are native storage — confidence: medium
  8. **R** — 025-modules-r/spec.md:54 — "actual algebraic dual M*=Hom_R(M,R), evaluation M*⊗M→R, coevaluation R→M⊗M*, precomposition f* and double-dual comparison" — operation: dual map f*, evaluation and double-dual comparison — derivation/non-interface data: f*=Hom(f,R) (internal-Hom action, spec.md:61); evaluation is the tensor lift of Hom evaluation (spec.md:48); M→M** is the transpose of evaluation (spec.md:61 "evaluation at each point") — confidence: low: rows give no port names; @1 tasks are generic
  9. **R** — 025-modules-r/tasks.md:323 — "torsion_submodule(), torsion_free_quotient_projection()" — operation: native torsion-free quotient projection (T007) — derivation/non-interface data: cokernel (quotient) of the published torsion-submodule inclusion — confidence: medium
  10. **N** — 025-modules-r/tasks.md:197 — "`obj.modules.formed_carrier`, `obj.modules.formed_values`" — operation: Modules leaf binds carrier and value of BilWForm objects (T004) and their map actions formed_carrier_map/formed_value_map (T005, tasks.md:226) — derivation/non-interface data: 031 publishes Carrier:BilWForm(R)⥤Mod_R (031/spec.md:34; 031/tasks.md:104) and binds "actual carrier/value projections" (031/tasks.md:311); these are projections of the formed datum (M,W,b) — confidence: high
  11. **N** — 025-modules-r/tasks.md:431 — "scalar action and the actual underlying/additive/fibre-inclusion projections" — operation: Modules leaf binds fun.modules.underlying, fun.modules.additive_group and fun.modules.fibre_inclusion (T010, tasks.md:406); 026 T002 binds the same functors — derivation/non-interface data: 026/spec.md:39 declares underlying/additive_group with source TotalModules; on Mod_R they are the composite with fibre inclusion — confidence: medium

## specs/026-modules-total
- rows read: 8; native tasks read: 6
- how this spec marks derived operations: explicit "not new primitive ports"; example spec.md:53 "The transpose maps are compositions using the selected functor actions and unit/counit, not new primitive ports."
- findings: 
  1. **N** — 026-modules-total/tasks.md:104 — "`fun.modules.fibre_inclusion`, `fun.modules.projection`" — operation: TotalModules leaf connects fun.modules.fibre_inclusion (T002); 025 binds it too (025/tasks.md:104,431) — derivation/non-interface data: 026/spec.md:38: "Fibre inclusion is owned by Mod_R." — confidence: high

## specs/027-arrows-modules-r
- rows read: 13; native tasks read: 9
- how this spec marks derived operations: inline composite definitions; tasks.md:79 "no separate integer rank operation"; example spec.md:54 "Rank of the selected arrow is the composite through its actual"
- findings: 
  1. **R** — 027-arrows-modules-r/tasks.md:75 — "`meth.kernel`, `meth.arrow_ker`, `meth.arrow_im`, `meth.arrow_coker`, `meth.arrow_coim`, `meth.arrow_coimage_image_comparison`" — operation: native primitives (T001) for kernel, image, cokernel, coimage and the coimage–image comparison of an arrow — derivation/non-interface data: the values are 025@0 published maps (kernel_inclusion, image_inclusion, coimage_projection, coimage_to_image; 025/tasks.md:104) packaged as subobject/quotient/arrow objects; meth.kernel and meth.arrow_ker are two ports for one value; coimage is the cokernel of the kernel inclusion — confidence: high
  2. **R** — 027-arrows-modules-r/tasks.md:79 — "Induced square uses restriction of a,b and descent through the quotient." — operation: square actions of Kernel/Image/Cokernel/Coimage (T002 tasks.md:104) — derivation/non-interface data: kernel lift of a∘i_f and cokernel descent of π_g∘b (spec.md:43); 025 T014 (025/tasks.md:559) already requires the kernel and image square maps as ports — confidence: medium
  3. **R** — 027-arrows-modules-r/tasks.md:323 — "Homology is ker(g)/im(f) with both selected relation and projection maps." — operation: native homology object of a short complex (T007; spec.md:45) — derivation/non-interface data: cokernel of the image-to-kernel factor im(f)→ker(g), which is the kernel lift of the image inclusion; all published — confidence: medium
  4. **R** — 027-arrows-modules-r/spec.md:43 — "For f zero, mono, epi or iso compute the corresponding kernel/image/quotient comparisons and the respective predicates." — operation: mono/epi/iso/zero predicates — derivation/non-interface data: f mono iff ker f=0, epi iff coker f=0, iso iff both, zero iff im f=0, from the published kernel/cokernel/image — confidence: low: may be intended as formal predicates; no task names a port

## specs/028-subobjects-modules-r
- rows read: 10; native tasks read: 9
- how this spec marks derived operations: only the generic sentence; composites are given as definitions (line 39, 41) but tasks still bind them natively; example spec.md:28 "formal constructions or already selected composites require no extra native operation"
- findings: 
  1. **R** — 028-subobjects-modules-r/tasks.md:75 — "`obj.subobjects_modules.span`, `meth.submodule_domain`, `meth.submodule_inclusion`, `meth.subobject_dim`" — operation: native primitive span (T001) — derivation/non-interface data: spec.md:41: "span is im(F_R(S)→M) with free cover and inclusion": image of the published free extension (025/tasks.md:770) — confidence: high
  2. **R** — 028-subobjects-modules-r/tasks.md:75 — "`meth.subobject_dim`, on each port's complete declared" — operation: native primitive subobject rank/dimension (T001) and fun.subobjects_modules.rank in T002 (tasks.md:104) — derivation/non-interface data: spec.md:38: rank of the subobject's domain "through Domain:Subobjects(Mod_R)⥤Mod_R and the formal rank functor" (Domain then 030 meth.rank) — confidence: high
  3. **R** — 028-subobjects-modules-r/tasks.md:79 — "Sum/intersection are native submodule constructions on representatives at the same ambient." — operation: native sum and intersection — derivation/non-interface data: spec.md:39: "sum is the image of the copairing S⊕T→M and intersection the pullback S×_M T"; not stated as a realization of that composite — confidence: medium

## specs/029-core-subobjects-modules-r
- rows read: 4; native tasks read: 6
- how this spec marks derived operations: composite definitions inline; example spec.md:34 "Rank:Core(Subobjects(Mod_R))⥤Cardinals is Domain.core followed by module rank"
- findings: 
  1. **R** — 029-core-subobjects-modules-r/tasks.md:75 — "`cat.core_subobjects_modules_r@0`, including `meth.subobject_dim`" — operation: native primitive subobject rank (T001) and fun.subobjects_modules.rank in T002 (tasks.md:104) — derivation/non-interface data: spec.md:34: "Domain.core followed by module rank"; 028 T001/T002 bind the same declarations — confidence: high
  2. **R** — 029-core-subobjects-modules-r/tasks.md:79 — "obtain actual comparison of basis coordinates via native linear solve" — operation: comparison isomorphism between two subobjects with equal image — derivation/non-interface data: the unique factor of i_S through the mono i_T and its reverse, published by 028 (028/tasks.md:97-99) — confidence: medium
  3. **N** — 029-core-subobjects-modules-r/tasks.md:226 — "`cat.core_subobjects_modules_r@1`, including `fun.subobjects_modules.forget`" — operation: Core(Subobjects) leaf connects 028's functor fun.subobjects_modules.forget (T005) — derivation/non-interface data: spec.md:36: the core of that functor is a formal construction ("Core of fun.subobjects_modules.forget retains the actual core arrow"); 028/tasks.md:104 binds the functor — confidence: medium

## specs/030-core-modules-r
- rows read: 12; native tasks read: 9
- how this spec marks derived operations: explicit for index only; example spec.md:42 "derive the index composite rather than registering a module-core primitive"
- findings: 
  1. **R** — 030-core-modules-r/tasks.md:75 — "`meth.rank`, `meth.dim`, `meth.annihilator`" — operation: separate native primitive meth.dim (T001) — derivation/non-interface data: spec.md:39: "meth.dim, the vector-space rank, only on field coefficient sources": meth.rank restricted to field sources — confidence: medium
  2. **R** — 030-core-modules-r/tasks.md:104 — "`fun.core_modules_r.automorphisms`, `fun.core_modules_r.endomorphisms`" — operation: arrow action of Aut/End along U (T002); control tasks.md:97 "End conjugation sends B=diag(2,3) to UBU⁻¹" — derivation/non-interface data: B↦U∘B∘U⁻¹ is a composite of linear-map composition with the selected U and U⁻¹ — confidence: medium
  3. **R** — 030-core-modules-r/spec.md:49 — "On the selected spectrum return the fibre dimension p↦dim_{κ(p)}(κ(p)⊗_R M)" — operation: fibre dimension and fibre module at p (also tasks.md:314 "Request the fibre of QQ[x]⊕QQ[x]/(x) at x=0") — derivation/non-interface data: residue map R→κ(p) (022@3), extension of scalars along it (026), and rank (meth.rank); the strata V(Fitt_{d−1})∩D(Fitt_d) come from the published Fitting ideals — confidence: medium
  4. **R** — 030-core-modules-r/spec.md:46 — "compute actual isomorphism comparison via the intrinsic normalized invariant-factor ideals, free rank and torsion submodule, with the selected isomorphism and inverse" — operation: selected isomorphism M≅N between two presented modules — derivation/non-interface data: decision is equality of the published invariants; the map is dec_N⁻¹∘dec_M of the two published invariant-factor isomorphisms (spec.md:45) — confidence: low: the word "via" may already mean this composite
  5. **A** — 030-core-modules-r/spec.md:43 — "Supported explicitly selected coordinate presentations; no infinite-group enumeration implied." — operation: domain of Aut/End functors — derivation/non-interface data: the domain is given by coordinate presentations instead of admitted modules; the formal column repeats "explicitly supplied coordinate automorphism/endomorphism presentations" — confidence: low

## specs/031-bil-wform
- rows read: 10; native tasks read: 9
- how this spec marks derived operations: explicit in the narrow-interface tasks (T011) only; spec.md has only the generic sentence (line 26); example tasks.md:336 "Execute derived diagonal/restriction expressions through their checked public bodies, with no native route descriptors."
- findings: 
  1. **R** — 031-bil-wform/tasks.md:197 — "`obj.bil_wform.changed_values`, `obj.bil_wform.extended_scalars`" — operation: native constructor changed_values (T004) and arrow mor.bil_wform.to_changed_values (T005, tasks.md:226) — derivation/non-interface data: spec.md:38: changedValues(L,α)=(M,W',α∘b) is obj.bil_wform.formed applied to α∘b, and (id_M,α) is mor.bil_wform.from_module_maps, both @0 — confidence: high
  2. **R** — 031-bil-wform/tasks.md:197 — "`obj.bil_wform.root_lattice_a_dual`, `obj.bil_wform.root_lattice_a_discriminant`" — operation: native constructors (T004) and arrows root_lattice_a_to_dual/to_discriminant (T005, tasks.md:226) — derivation/non-interface data: metric_dual, discriminant, to_metric_dual and to_discriminant (same version, spec.md:40) applied to rootA(n) over ℤ — confidence: high
  3. **R** — 031-bil-wform/tasks.md:197 — "`obj.bil_wform.discriminant`, `obj.bil_wform.cokernel`" — operation: native discriminant object (T004) and to_discriminant (T005) — derivation/non-interface data: the formed cokernel (spec.md:41) of to_metric_dual and its projection; research.md:15 says to use the native module quotient and "ordinary quotient cardinality" — confidence: medium: requires that the formal discriminant equals this cokernel, which spec.md:43's value-quotient rule gives (ℚ/ℤ)
  4. **R** — 031-bil-wform/tasks.md:197 — "`obj.bil_wform.cokernel`, `colim.bil_w_form.cokernel`" — operation: two native ports for the formed cokernel — derivation/non-interface data: obj.bil_wform.cokernel is the apex projection of the colimit datum colim.bil_w_form.cokernel — confidence: medium
  5. **R** — 031-bil-wform/spec.md:38 — "baseChange(q):BilWForm(R)⥤BilWForm(S) with actual tensor-extended modules and pairing, and its actual map action" — operation: fun.bil_wform.base_change and obj.bil_wform.extended_scalars as native ports (tasks.md:197,226) — derivation/non-interface data: extension of scalars q_! (026) on carrier and value, with the pairing induced by the tensor lift, then obj.bil_wform.formed — confidence: low: needs the tensor-lift of the extended pairing as a published operation
  6. **A** — 031-bil-wform/spec.md:55 — "the actual rational submodule G⁻¹ℤ². For the ordinary mixed-term control" — operation: a public check that compares the provider's native dual coordinates with G⁻¹ℤ² (spec.md:54 "comparison of native dual coordinates"; tasks.md:247 "retain dual representative(-2/3,-1/3)") — derivation/non-interface data: the interface gives L# with its map to Hom(L,ℤ) (spec.md:36); a coordinate representative in a Gram basis is native data — confidence: low

## specs/032-bilin-module
- rows read: 15; native tasks read: 12
- how this spec marks derived operations: only the generic sentence; no row is marked derived, and every task repeats "derived compositions require no extra port" (tasks.md:78); example: "formal constructions or already selected composites require no extra native operation" (spec.md:28).
- findings:
  - R, tasks.md:75, "`obj.bilin_module.ordinary_kernel_restriction`". Operation: obj.bilin_module.ordinary_kernel_restriction (T001) and mor.bilin_module.ordinary_kernel_inclusion (T002, tasks.md:104) as separate native constructor/port. Derivation / non-interface data: lift.bilin_module.restrict (or obj.bilin_module.restriction with mor.bilin_module.restriction_inclusion) applied to the Mod_R kernel inclusion ker(f)↪U(X) of 027/028; spec.md:41 says "form the restriction to ker(f) and its inclusion into X" and 033 spec.md:39 says "lift its kernel inclusion to B by restricting the original pairing". Confidence: high.
  - R, tasks.md:75, "`obj.bilin_module.restriction`". Operation: obj.bilin_module.restriction (T001) and mor.bilin_module.restriction_inclusion (T002, tasks.md:104) bound beside lift.bilin_module.restrict. Derivation / non-interface data: the object B' and defining arrow j are the first two components of the returned lift.bilin_module.restrict datum (033 spec.md:38); equivalently obj.bilin_module.bilinear_form applied to (N, b precomposed with i⊗i), which spec.md:40 states as "precomposition along the actual f⊗f". Confidence: medium.
  - R, spec.md:42, "their admitted construction is an instance of the variable/fixed-value form and map interface". Operation: obj.bilin_module.rational_diagonal_2_3, degenerate_plane, degenerate_plane_target (T001, tasks.md:75), mor.bilin_module.degenerate_plane_map (T002, tasks.md:104), obj.bilin_module.degenerate_plane_with_dot (T004, tasks.md:197), mor.bilin_module.degenerate_plane_cone/paired_cone (T005, tasks.md:226) listed as native constructors/ports. Derivation / non-interface data: obj.bilin_module.bilinear_form and the form-map constructor applied to fixed carrier, value and Gram data; the spec itself calls each an instance of that interface. Confidence: medium.
  - R, tasks.md:104, "`mor.sets.restricted_form_pairing`". Operation: mor.sets.restricted_form_pairing as a 032 arrow port. Derivation / non-interface data: the published pairing U(B)×U(B)⟶U(W) precomposed with U(i)×U(i) for the restriction inclusion i (Sets composition and product of maps). Confidence: medium.
  - R, tasks.md:201, "compose selected restriction and comparison maps". Operation: native composition of restriction/comparison maps and lift.bilin_module.change_value_restriction (T005, tasks.md:226). Derivation / non-interface data: composition of published maps is kernel work; the change-value restriction composes fun.bilin_module.change_value (spec.md:45) with the restriction lift (spec.md:38-39), which the fixed control tasks.md:190 checks in both orders. Confidence: medium.
  - R, tasks.md:323, "Reuse Sage Extensions form_modules.py and lattice_morphisms.py actual adjoint kernel and quotient operations.". Operation: native adjoint-kernel operation (radicals, orthogonal complements) and the native vector isotropic_quotient (same line) for the V2 perpendicular quotient. Derivation / non-interface data: radical = Mod_R kernel of the published adjoint b_L/b_R (spec.md:43); orthogonal complement = kernel of the restricted adjoint (spec.md:44 states this); perpendicular quotient = fixed-value quotient of restrict(B, S^⊥) by im(j) (spec.md:50 states the composite); the text binds the fused native routine as an operation, not as a realization of that composite. Confidence: medium.
  - N, tasks.md:226, "`lift.bilin_module.change_value_restriction`". Operation: 032 T005 binds lift.bilin_module.change_value_restriction and 032 T002 (tasks.md:104) binds lift.bilin_module.restrict. Derivation / non-interface data: spec.md:39 and spec.md:46 name Arrows(BilinModule) (033) as "the source of" both lifts, and 033 T002/T005 bind the same IDs; one leaf re-implements the other leaf's published lift. Confidence: medium.
  - N, tasks.md:422, "Bind that existing quotient group as the actual". Operation: 032 binds Sage QmodnZ as the realization of the Z-module cokernels Res_Z(Q)/nZ. Derivation / non-interface data: tasks.md:405 says to "Apply the existing generic module-arrow cokernel, then the actual `fun.quotients_modules.projection` and `.codomain`"; the cokernel and projection are published by the Modules/Quotients(Modules) leaves (025/027/048), not by 032. Confidence: medium.
  - R, tasks.md:476, "Implement every admitted u_c descent, actual projection square,". Operation: T011 native u_c descent, identity/composition and comparison. Derivation / non-interface data: descent of u_c = universal factor of the Quotients(Modules) cokernel applied to pi_m∘u_c (tasks.md:434-437 derives it from the projection equation); identity and composition of descended maps are kernel composition. Confidence: medium.

## specs/033-arrows-bilin-module
- rows read: 11; native tasks read: 9
- how this spec marks derived operations: by a sentence in the formal-interface column or the row text; example: "A generic composition, not a second category-specific operation with a fabricated ID." (spec.md:44).
- findings:
  - R, tasks.md:52, "Represent actual arrows and commuting pairs of fixed-W bilinear maps.". Operation: native Arr(BilinModule) object/square constructors (T001) and square composition (T002 working case, tasks.md:99). Derivation / non-interface data: spec.md:36 defines Arrow.mk f and squares (a,b) with g∘a=b∘f; admission is equality of two BilinModule composites and square composition is componentwise BilinModule composition (formal Arrow category). Confidence: medium.
  - R, tasks.md:79, "native coordinate solve for the factor". Operation: native factor h:Y→B' of the restriction lift. Derivation / non-interface data: spec.md:38 fixes s∘U(h)=g and j∘h=f with s,t inverse; so U(h)=t∘g, a composite of the returned t and the supplied g, admitted as a formed map. Confidence: medium.
  - R, tasks.md:201, "The selected factorization h2 is obtained by solving the actual defining inclusion after transport of h1". Operation: native composite-lift factor h2 and "native compositions" (same line). Derivation / non-interface data: spec.md:44 states the composite lift and its factor as "a generic composition" of the registered MonoLift computations and factor operations. Confidence: medium.
  - N, tasks.md:104, "`fun.bilin_module.forget`, `fun.bilin_module.fixed_value`, `lift.bilin_module.restrict`". Operation: 033 T002 binds 032 functors fun.bilin_module.forget/fixed_value; 033 T005 (tasks.md:226) binds fun.bilin_module.change_value. Derivation / non-interface data: 032 T002/T005 bind these functor IDs; spec.md:37 and spec.md:41 say Arr(F) is the constructor action ctor.arrow on those functors, "not independent recomputed maps". Confidence: medium.
  - R, tasks.md:226, "`lift.bilin_module.change_value_restriction`". Operation: lift along ChangeValue_α. Derivation / non-interface data: because Forget∘ChangeValue_α = Forget on carriers, the lift at i may be lift.bilin_module.restrict at the carrier mono of i plus the published comparisons mor.bilin_module.pulled_back_forward/backward (032 spec.md:48); uncertain that this composite gives the selected s,t on the full stated domain. Confidence: low.

## specs/034-integral-lattice
- rows read: 10; native tasks read: 9
- how this spec marks derived operations: by a sentence in the formal-interface column or the row text; example: "no duplicated lattice rank operation" (spec.md:37).
- findings:
  - R, tasks.md:79, "Compute actual module rank and pairing by the native lattice/module methods.". Operation: native lattice rank and pairing. Derivation / non-interface data: spec.md:37: rank = declared core rank functor after carrier selection ("no duplicated lattice rank operation"); pairing = the BilinModule pairing after fun.integral_lattice.forget_form. Confidence: high.
  - R, tasks.md:201, "Native IntegralLattice.dual_lattice(), discriminant_group(), Gram matrices and integer Smith transforms supply the dual and quotient comparison.". Operation: native metric dual, discriminant group and quotient comparison in 034. Derivation / non-interface data: spec.md:39: "Use actual BilWForm(R) metric dual/discriminant objects and their defining formed morphisms ... as specified by BilWForm@1", i.e. the 031 operations applied to the forgotten form; the discriminant is the Mod cokernel of L↪L#. Confidence: medium.
  - R, spec.md:40, "Its cardinality is abs det G for a chosen integral basis, as a cardinal object; invariant factors use the actual Smith quotient iso.". Operation: cardinality and invariant factors of A_L (also Domain tasks.md:152 "compute exact integer elementary divisors and invariants"). Derivation / non-interface data: cardinality = core cardinality of the underlying set of the returned A_L (control 1); invariant factors = the intrinsic invariant-factor decomposition of the module A_L (control 3), not a Smith form of a chosen Gram matrix; spec.md:39 itself says "computed via their admitted quotient/group interfaces". Confidence: medium.
  - A, spec.md:38, "retain the actual carrier, form and selected Gram presentation, the rank invariant and its finite-cardinal comparison. A basis comparison transforms G by PᵀGP.". Operation: selected Gram presentation and matrix basis comparison as retained output. Derivation / non-interface data: a Gram matrix in a chosen basis and the PᵀGP transform are coordinate storage; the interface data are the carrier, the form and lattice isometries. Confidence: low.
  - R, tasks.md:323, "stable_orthogonal_group(), stable_positive_orthogonal_group()". Operation: native discriminant kernel / stable orthogonal groups and induced discriminant action (spec.md:42, spec.md:44). Derivation / non-interface data: discriminant kernel = Groups kernel (039 fun.arrows_groups.kernel) of the discriminant representation O(L)→O(q_L); the induced discriminant action is the quotient descent of the dual action along L#↠A_L. Confidence: medium.
  - R, tasks.md:323, "overlattice()". Operation: native overlattice and glue construction. Derivation / non-interface data: spec.md:43 states the construction: preimage of H under π:L#↠A_L (module pullback) with the form restricted from L# (032 restriction); glue = the same pullback of the graph in A_L⊕A_M for L⊕M; the discriminant H^⊥/H is the 032 perpendicular quotient. Confidence: medium.
  - R, tasks.md:323, "isotropic reductions". Operation: native lattice isotropic reduction. Derivation / non-interface data: spec.md:44: "refine the actual BilinModule@2 fixed-value quotient P^⊥/P to an integral lattice", i.e. the 032@2 perpendicular quotient followed by lattice admission. Confidence: medium.
  - R, spec.md:45, "For the supplied swap involution compute fixed/anti-fixed submodules and the index/quotient of their sum.". Operation: fixed/anti-fixed submodules and their index. Derivation / non-interface data: fixed/anti-fixed = Mod kernels of σ−1 and σ+1; index = cardinality of the underlying set of the cokernel of the sum inclusion (control 1). Confidence: medium.
  - R, spec.md:42, "compute primitivity via torsion-free cokernel, orthogonal complement ker(M→Hom_Z(L,ℤ))". Operation: primitivity and orthogonal complement of an embedding. Derivation / non-interface data: primitivity = torsion-freeness of the Mod cokernel; complement = BilinModule@2 orthogonal complement (032 spec.md:44, 50) after forget_form; uncertain whether these are bound as separate 034 ports or only stated. Confidence: low.

## specs/035-algebras
- rows read: 9; native tasks read: 6
- how this spec marks derived operations: by a sentence in the formal-interface column or the row text; example: "Formal construction and forgetful interpretation may suffice without a computed leaf port." (spec.md:38).
- findings:
  - R, tasks.md:75, "`obj.algebras.scalar_extension`, `obj.algebras.polynomials`, `obj.algebras.mv_polynomials`, `obj.algebras.real_integer`". Operation: eight algebra objects listed as native constructors. Derivation / non-interface data: spec.md:36-37: each is Under.mk of a CommRing coefficient map; tasks.md:79 and spec.md:48 say the Under-category placement is formal; uncertain only that every coefficient map is published at 022/NamedCommutativeRings. Confidence: medium.
  - R, tasks.md:104, "`fun.algebras.forget`". Operation: fun.algebras.forget as an arrow port. Derivation / non-interface data: Under projection A↦A₀, f↦f; spec.md:38 says "Formal construction and forgetful interpretation may suffice without a computed leaf port". Confidence: low.
  - R, spec.md:42, "For q:R→S, restriction views an S-algebra as R-algebra via q, and extension sends A to S⊗_R A with actual unit and adjunction transposes.". Operation: restriction of scalars and adjunction transposes. Derivation / non-interface data: restriction = precomposition of the structure map with q (CommRing composition); transposes = composites of the unit with the extension functor action; neither is stated as derived. Confidence: medium.
  - A, tasks.md:201, "compute the Jacobian matrix only as the coordinate presentation after choosing a generating family of I and bases of A^{(J)}, Ω_{P/R}⊗_P A, retaining the comparison to the intrinsic conormal object.". Operation: Jacobian presentation and its coordinate comparison (also spec.md:43 formal interface "coordinate comparison"). Derivation / non-interface data: the matrix presentation is the conormal map composed with chosen basis isomorphisms; a retained coordinate comparison is a coordinate convention outside the intrinsic Kähler interface (control 2). Confidence: medium.
  - R, spec.md:44, "compute Krull dimension from the actual commutative ring and defining ideal". Operation: Krull dimension of an algebra. Derivation / non-interface data: Krull dimension of Forget(A) at CommutativeRings@3; uncertain that 022 publishes Krull dimension. Confidence: low.
  - R, spec.md:54, "For norm and trace use finite free algebras with a chosen or computable basis.". Operation: norm and trace. Derivation / non-interface data: det and trace of the R-linear multiplication endomorphism of the underlying module; uncertain that det/trace are published at Modules. Confidence: low.

## specs/036-schemes
- rows read: 4; native tasks read: 6
- how this spec marks derived operations: by a sentence in the formal-interface column or the row text; example: "formal placement uses Lean, with no fabricated leaf call." (spec.md:32).
- findings:
  - R, tasks.md:75, "`cat.schemes@0`, including `obj.schemes.spec_base`". Operation: obj.schemes.spec_base as native constructor. Derivation / non-interface data: spec.md:32: Spec of a published ring by the Mathlib Spec functor, "formal placement uses Lean, with no fabricated leaf call"; uncertain whether spec_base needs a computational binding. Confidence: low.
  - R, tasks.md:201, "Use the existing Sage Extensions affine_spec.py, singularities.py and relative_proj.py as the native geometric implementation". Operation: native principal opens, closed immersions, fibre products, dimension. Derivation / non-interface data: spec.md:43: these "use the corresponding commutative-ring operations": Spec of 022 localization/quotient maps, Spec of the 035@1 pushout, Krull dimension of the coordinate ring. Confidence: medium.
  - R, spec.md:34, "compute the singular locus via the actual Jacobian/Fitting ideal construction". Operation: singular locus. Derivation / non-interface data: Fitting ideal (Modules/Ideals) of Ω_{A/R} (035@1) followed by the closed subscheme Spec(A/I); bound natively through singularities.py (tasks.md:201). Confidence: low.

## specs/037-schemes-over-ring
- rows read: 5; native tasks read: 6
- how this spec marks derived operations: by a sentence in the formal-interface column or the row text; example: "The fixed placements are formal, not new numerical leaf methods." (spec.md:35).
- findings:
  - R, tasks.md:75, "`obj.schemes_over.spec_polynomials`, `obj.schemes_over.spec_mv_polynomials`". Operation: relative polynomial schemes as native constructors. Derivation / non-interface data: spec.md:34-35: Over.mk(Spec.map φ) of the 035 coefficient map; "The fixed placements are formal, not new numerical leaf methods.". Confidence: medium.
  - R, tasks.md:201, "Reuse Sage Extensions relative_spec.py, relative_proj.py, base_change.py, families.py on admitted actual presentations. Compute tensor pushout of coordinate algebras". Operation: native base change, fibres and cartesian square. Derivation / non-interface data: relative Spec of the 035@1 algebra pushout and its maps (spec.md:37 "selected affine algebra pushout"; spec.md:46 "using the contravariant Spec of the corresponding algebra pushout maps"). Confidence: medium.

## specs/038-hausdorff-topological-commutative-monoids
- rows read: 4; native tasks read: 3
- how this spec marks derived operations: only the generic sentence; no row is marked derived; example: "formal constructions or already selected composites require no extra native operation" (spec.md:24).
- findings:
  - N, tasks.md:75, "`obj.sets.summable_families`, `bind.sets.real_series`, `bind.sets.complex_series`, `bind.sets.power_series_sum`". Operation: 038 T001 binds Sets IDs. Derivation / non-interface data: spec.md:33 calls summableFamilies "the declared Sets object" and the sums "the Sets-owned binders"; the Sets leaf owns them. Confidence: medium.

## specs/039-arrows-groups
- rows read: 5; native tasks read: 6
- how this spec marks derived operations: only the generic sentence; no row is marked derived; example: "formal constructions or already selected composites require no extra native operation" (spec.md:28).
- findings:
  - R, tasks.md:104, "`fun.arrows_groups.codomain`". Operation: Codomain functor as an arrow port. Derivation / non-interface data: projection of the arrow datum: f↦H and (a,b)↦b (spec.md:37). Confidence: medium.
  - R, tasks.md:75, "`meth.group_arrow_kernel`". Operation: meth.group_arrow_kernel beside fun.arrows_groups.kernel (T002, tasks.md:104). Derivation / non-interface data: the method and the functor object action are the same kernel; the square action is the factor of a∘ι_f through the mono ι_g (subgroup lift, 040 spec.md:40). Confidence: medium.
  - R, tasks.md:201, "induced comparison G/ker→im from generator images and its inverse via actual lifts". Operation: native comparison G/ker f≅im f. Derivation / non-interface data: quotient descent (spec.md:38 "the quotient descent") of the corestriction G↠im f along G↠G/ker f. Confidence: medium.

## specs/040-subobjects-groups
- rows read: 11; native tasks read: 6
- how this spec marks derived operations: by a sentence in the formal-interface column or the row text; example: "Reuse product, finite action, orbit and set quotient interfaces; no parallel double-coset evaluator or quotient group." (spec.md:42).
- findings:
  - R, tasks.md:75, "`prop.is_abelian`, `prop.is_commutative`, `prop.is_finite`, `meth.cardinality`". Operation: subgroup predicates and cardinality as native primitives. Derivation / non-interface data: spec.md:39: decided "via the selected group and set interfaces; card of the underlying domain is an object of Cardinals via the declared core functor" and "no separate subgroup arithmetic": Groups predicates and core cardinality applied to Domain(H). Confidence: high.
  - N, tasks.md:75, "`obj.subgroups.kernel`". Operation: obj.subgroups.kernel as a 040 native constructor (GAP Kernel, tasks.md:79). Derivation / non-interface data: fun.arrows_groups.kernel / meth.group_arrow_kernel of 039@0 applied to Arrow.mk f. Confidence: medium.
  - R, tasks.md:104, "`fun.subobjects_groups.domain`, `fun.subobjects_groups.inclusion`". Operation: Domain and Inclusion functors and meth.inclusion (T001, tasks.md:75). Derivation / non-interface data: projections of the selected mono datum (H↪G): its domain and the mono itself. Confidence: medium.
  - R, spec.md:41, "On finite G compute normalizer, centralizer, normal closure and stabilizer of the actual subgroup-conjugation action.". Operation: normalizer, centralizer and subgroup image (spec.md:43). Derivation / non-interface data: normalizer/centralizer = obj.subgroups.action_stabilizer of the conjugation action; image of H along f = 039@1 image of f∘ι_H; uncertain that the conjugation action on subgroups is published. Confidence: low.
  - R, tasks.md:201, "For finite discriminant subgroup loci combine the native finite subgroup enumeration with the actual bilinear/quadratic predicate.". Operation: isotropic subgroup locus. Derivation / non-interface data: subset by predicate of the subgroup set, with the 034 discriminant quadratic map as predicate. Confidence: low.

## specs/041-arrows-sets
- rows read: 5; native tasks read: 3
- how this spec marks derived operations: by a sentence in the formal-interface column or the row text; example: "it does not introduce another map evaluator." (spec.md:29).
- findings:
  - R, tasks.md:79, "compute equality/composition using FiniteSetMaps and selected native map action". Operation: native square equality and composition, and endpoint projections (spec.md:28 "Expose selected projections"). Derivation / non-interface data: square equation = equality of the Sets composites g∘a and b∘f; composition = componentwise Sets composition; endpoints are projections of the arrow datum. Confidence: medium.
  - N, tasks.md:79, "For selected image or pullback use Sets@1/2 native routines and actual square.". Operation: 041 provider calls Sets native routines. Derivation / non-interface data: image and pullback are published by Sets; the published interface gives them to the kernel, so 041 needs no access to Sets routines (graph = image of ⟨id,f⟩, spec.md:31). Confidence: low.

## specs/042-core-subobjects-sets
- rows read: 7; native tasks read: 6
- how this spec marks derived operations: by a sentence in the formal-interface column or the row text; example: "formal constructors and proof discharge do not require synthetic calls." (spec.md:48).
- findings:
  - R, tasks.md:79, "Image under the actual ambient bijection by applying it to selected elements; inverse is actual inverse graph. Predicate transport is composition with this inverse.". Operation: native subset transport and predicate transport (fun.subsets.point_predicates/subset_predicates actions, T002). Derivation / non-interface data: Sets direct image along ambient(e); Sets composition p∘ambient(e)⁻¹ (spec.md:33); inverse from Core(Sets). Confidence: medium.
  - R, spec.md:34, "Map actions are the actual lifted core isomorphism arrows preserving these predicates.". Operation: fun.subsets.contains / fun.subsets.set_eq arrow actions (T002). Derivation / non-interface data: the action returns the same core arrow e; the object action is the characteristic predicate of range(i_S) from Subobjects(Sets). Confidence: low.

## specs/043-subsets-point-predicates
- rows read: 6; native tasks read: 6
- how this spec marks derived operations: by a sentence in the formal-interface column or the row text; example: "do not compute an unrelated predicate." (spec.md:31).
- findings:
  - R, spec.md:30, "Required evaluation/port exposure where needed.". Operation: predicate evaluation p∘x. Derivation / non-interface data: Sets composition/application of the published p and x. Confidence: medium.
  - N, tasks.md:104, "`fun.subsets.contains`". Operation: 043 T002 binds fun.subsets.contains. Derivation / non-interface data: 042 T002 binds the same functor (042 spec.md:34 declares it on Core(Subobjects(Sets))). Confidence: medium.
  - N, tasks.md:201, "Sage exact polynomial root and module subobject membership". Operation: membership in module subobjects. Derivation / non-interface data: membership in a Subobjects(Modules) object is published at the Modules subobject leaf (028). Confidence: low.

## specs/044-subsets-subset-predicates
- rows read: 6; native tasks read: 6
- how this spec marks derived operations: by a sentence in the formal-interface column or the row text; example: "formal constructors and proof discharge do not require synthetic calls." (spec.md:47).
- findings:
  - R, spec.md:32, "Required evaluation/port exposure where needed.". Operation: subset-predicate evaluation P∘A. Derivation / non-interface data: Sets composition/application of the published P and A. Confidence: medium.
  - R, tasks.md:79, "Native Sage finite set equality/issubset". Operation: native set equality beside inclusion. Derivation / non-interface data: spec.md:35: "equality is both inclusions", the conjunction of two inclusion decisions. Confidence: medium.
  - N, tasks.md:104, "`fun.subsets.set_eq`". Operation: 044 T002 binds fun.subsets.set_eq. Derivation / non-interface data: 042 T002 binds the same functor. Confidence: medium.
  - N, tasks.md:201, "native exact polynomial/module subset comparison". Operation: module subset comparison. Derivation / non-interface data: comparison of Subobjects(Modules) objects is published at the Modules subobject leaf (028). Confidence: low.

## specs/045-countable-sets
- rows read: 6; native tasks read: 6
- how this spec marks derived operations: by a sentence in the formal-interface column or the row text; example: "no independent product algorithm." (spec.md:34).
- findings:
  - R, tasks.md:75, "`clf.sets.countable`, `meth.cardinality`". Operation: meth.cardinality as a native primitive (research.md:15 confirms native Sage cardinality bindings). Derivation / non-interface data: spec.md:32: "Cardinality uses Core(Sets)⥤Disc(Cardinal) on the actual forgotten carrier": core cardinality ∘ forget. Confidence: high.
  - N, tasks.md:104, "`fun.sets.finite_to_countable`, `fun.sets.enumerated_to_countable`". Operation: 045 T002 binds the two source functors. Derivation / non-interface data: spec.md:31: "whose actions belong to their respective source categories"; 046 T002 binds fun.sets.enumerated_to_countable. Confidence: medium.
  - R, spec.md:35, "the selected module-to-carrier comparison". Operation: module-to-carrier comparison. Derivation / non-interface data: the underlying set of a module is the Modules forgetful functor; a separate comparison duplicates it (control 2). Confidence: low.

## specs/046-enumerated-sets
- rows read: 9; native tasks read: 6
- how this spec marks derived operations: by a sentence in the formal-interface column or the row text; example: "it is the selected classifier projection, not a further native operation" (spec.md:54).
- findings:
  - R, tasks.md:75, "`op.enumerated_sets.ranked.le`". Operation: op.enumerated_sets.ranked.le. Derivation / non-interface data: spec.md:35: "the comparison of the two selected indices": ≤ on ℕ composed with indexMap×indexMap. Confidence: high.
  - R, tasks.md:75, "`op.enumerated_sets.ranked.rank`, `op.enumerated_sets.ranked.index_of`". Operation: rank and index_of as two ports. Derivation / non-interface data: spec.md:35: "rank/indexOf denote its action at a point": both are application of the one map indexMap_E. Confidence: medium.
  - R, tasks.md:75, "`obj.enumerated_sets.realized_positions`". Operation: realized positions object. Derivation / non-interface data: spec.md:35: Pos(E)=im(enc_E), the Sets image of the encoder with the ranking induced from ℕ; uncertain that the induced enumerated structure is published. Confidence: low.
  - R, tasks.md:75, "`clf.sets.enumerated`, on each port". Operation: clf.sets.enumerated as a native primitive. Derivation / non-interface data: spec.md:54: the forget edge is "the selected classifier projection, not a further native operation"; uncertain whether the binding covers a separate admission. Confidence: low.
  - A, spec.md:26, "transported module rankings use the actual BasedModule carrier comparison". Operation: BasedModule carrier comparison. Derivation / non-interface data: a basis-coordinate comparison of a module carrier, used only to transport a ranking; ranking transport (spec.md:42) needs only a selected equivalence c. Confidence: low.

## specs/047-ideals-r
- rows read: 18; native tasks read: 9
- how this spec marks derived operations: workload paragraph, line 28: "formal constructions or already selected composites require no extra native operation"; tasks.md:78 "derived compositions require no extra port"
- findings:
  - R, tasks.md:79, "Use Sage ZZ.ideal(list of actual generator values), I.gen() normalized nonnegative, I.gens(), native inclusion/equality, I+J, actual ideal quotient and coefficient hom." — operation: generatedIdeal_R(S,a) from a finite family; composite: image of the R-linear free extension R^(S)→R (spec.md:49; tasks.md:285-291 "do not add a native forwarding/image/quotient algorithm"), i.e. FreeCover@0 extension plus Modules@0 image; confidence: medium
  - R, spec.md:59, "On integer and selected finite residue ideals compute zero/unit, sum, intersection, product and powers by the actual ideal operations." — operation: zero ideal, unit ideal and powers as separate computations; composite: zero = generatedIdeal_R(∅) (spec.md:49 "Empty S gives zero"); unit = principalIdeal_R(1); I^n = iterated product I·…·I. Sum of generated ideals = image of the free extension on the concatenated covers (low confidence for sum); confidence: medium
  - R, spec.md:60, "compute sum, intersection, product and the admitted colon via their actual operations" — operation: colon ideal I:J; composite: I:J = Ann_R((I+J)/I), i.e. fun.modules.annihilator (spec.md:56) applied to a module quotient of 048; uncertain whether 048@? quotient of submodules is published at this version; confidence: low
  - N, tasks.md:104, "`cat.ideals_r@0`, including `fun.modules.annihilator`." — operation: fun.modules.annihilator connected by the ideals leaf; interface already given: the port is named and owned by Modules (spec.md:56 "fun.modules.annihilator and the actual core comparison"); the ideals leaf only needs the core comparison to Ideal(R); confidence: medium

## specs/048-quotients-modules-r
- rows read: 10; native tasks read: 9
- how this spec marks derived operations: line 24: "formal constructions or already selected composites require no extra native operation"
- findings:
  - R, tasks.md:75, "`cat.quotients_modules_r@0`, including `meth.quotient_projection`, `meth.quotient_codomain`, on each port's complete declared" — operation: quotient projection and quotient codomain as native methods (also tasks.md:104 fun.quotients_modules.projection/codomain); composite: the object is the epi p itself (spec.md:32), so Projection is the full-subcategory inclusion into Arr(Mod_R) (projection of the selected datum) and Codomain is Arr codomain ∘ that inclusion; confidence: high
  - R, tasks.md:79, "Use native Sage finite vector subspace quotient and actual projection, with source and relation submodule." — operation: quotient M/S of a relation submodule; composite: cokernel of S↪M, which spec.md:38 and spec.md:45 assign to Arrows(Mod_R) (fun.arrows_modules.cokernel); confidence: medium
  - R, spec.md:35, "For S⊆T⊆M, the successive quotient comparison (M/S)/(T/S)≅M/T retains both projections and its inverse." — operation: successive quotient comparison and square descent [m]↦[a(m)]; composite: each direction is the quotient mediator desc of spec.md:33 applied to a composite of projections (desc(p_T∘a) along p_S, etc.); confidence: low
  - R, spec.md:39, "For finite integral quotients compute underlying cardinal, annihilator and invariant factors in their actual categories." — operation: underlying cardinal, annihilator, invariant factors of a quotient; composite: cardinality(U(Codomain p)); fun.modules.annihilator(Codomain p); invariant-factor decomposition of the intrinsic module Codomain p (Modules) — compositions with Codomain; confidence: medium

## specs/049-module-points
- rows read: 5; native tasks read: 6
- how this spec marks derived operations: line 22: "formal constructions or already selected composites require no extra native operation"
- findings:
  - R, tasks.md:79, "Native point in actual Sage parent, regular-module map r↦rx and evaluation at one implement the chosen generalized-element comparison." — operation: regular-module comparison x↦x̃ and evaluation at 1; composite: x̃ is the free-module-adjunction extension of the one-point family (spec.md:32, FreeCover@0); evaluation at 1 is map application in Mod_R; confidence: medium
  - R, tasks.md:104, "`cat.module_points@0`, including `fun.module_points.projection`." — operation: fun.module_points.projection in the native arrow task; composite: projection of the elements construction; tasks.md:79 itself says "The element-category projection is formal"; confidence: medium
  - R, spec.md:34, "For actual quotient or subobject points, compute image under inclusion/projection" — operation: image of a point under an inclusion/projection; composite: U(f)∘x, i.e. linear-map application, which spec.md:38 keeps "in their registered owners"; confidence: low

## specs/050-subobjects-bilin-module
- rows read: 6; native tasks read: 9
- how this spec marks derived operations: line 33: "Lift remains owned by its declared source interface, not a duplicate subobject computation."
- findings:
  - R, tasks.md:75, "`cat.subobjects_bilin_module@0`, including `meth.bilin_module.inclusion`, on each port's complete declared" — operation: meth.bilin_module.inclusion (and tasks.md:104 domain/inclusion functors); composite: the object is the selected mono j (spec.md:32); Inclusion is the full-subcategory inclusion into Arr(C) and Domain is Arr domain ∘ Inclusion — projections of the selected datum; confidence: high
  - R, tasks.md:79, "Use native module subobject and pull back the actual pairing along inclusion; reuse sage_bilinear_lift.py." — operation: restricted form on a submodule; composite: the registered lift at the arrow interface (spec.md:33 "Lift remains owned by its declared source interface, not a duplicate subobject computation"); confidence: medium
  - R, tasks.md:323, "Use Sage Extensions form/lattice subobject operations, adjoint kernels, actual restricted form and isotropic_reduction at selected inclusion." — operation: orthogonal complement as native subobject operation; composite: spec.md:37: lift (033) of the kernel (027) of the adjoint of b; uncertain whether the adjoint map is a published BilinModule operation; confidence: low

## specs/051-free-cover-indexed
- rows read: 8; native tasks read: 6
- how this spec marks derived operations: line 32: "formal constructions or already selected composites require no extra native operation"
- findings:
  - R, tasks.md:75, "`cat.free_cover_indexed@0`, including the actual finite free extension/image epi q, relation kernel, coefficient solution fibre and selected finite cover, on each port's complete declared" — operation: relation kernel and coefficient solution fibre as native primitives; composite: ker(q) and q⁻¹(y) are the Arrows(Mod_R) kernel and fibre of the selected map q; the image epi is the Modules image of the free extension (spec.md:38); confidence: medium
  - R, tasks.md:104, "including the public forgetful map, kernel inclusion, selected index-bijection comparison, compatible free lifts and quotient descent with rA=fq." — operation: forgetful map, compatible free lifts, quotient descent; composite: Forget is the codomain projection of q; descent f is the quotient mediator (048@0 spec.md:33) of r∘A along q; a lift A is the free extension of selected r-fibre points of f(q(e_s)) (spec.md:38, 40); index-bijection comparison is the free functor on a bijection; confidence: medium
  - R, tasks.md:197, "including the integral/polynomial relation submodules, chosen relation generators, syzygy presentations and coefficient lifts" — operation: chosen relation generators and syzygy presentations; composite: a selected free cover (spec.md:39) of ker q (spec.md:40), iterated; confidence: medium
  - N, tasks.md:79, "Choose finite generator family from actual native image basis/ideal gens, retain the cover and target." — operation: reading native ideal generators; interface already given: the ideal leaf publishes the generated-ideal free cover (047 spec.md:52); the free-cover leaf reads native ideal gens instead; confidence: low

## specs/052-free-cover
- rows read: 5; native tasks read: 6
- how this spec marks derived operations: line 33: "register the actual specialization/comparison at the mathematical owner rather than repeat the algorithm."
- findings:
  - R, tasks.md:75, "`cat.free_cover@0`, including the Fin(n)-indexed free cover including n=0, relation kernel, selected coefficient lift and quotient comparison to the actual coker d, on each port's complete declared" — operation: all FreeCover(R,Fin n) primitives; composite: the 051 operations at S=Fin(n) (spec.md:33 "register the actual specialization/comparison at the mathematical owner rather than repeat the algorithm"); tasks.md:79 says "Reuse", but T001 still binds separate ports; confidence: medium
  - R, tasks.md:104, "including the finite-index finite-support comparison, actual augmentation/relation maps, matrix lift A with A(ker q) contained in ker r, and quotient descent." — operation: finite-index finite-support comparison R^(Fin n)≅R^n; composite: a formal coordinate conversion (Finsupp.linearEquivFunOnFinite, cf. 054 spec.md:31); control example 2 forbids it as a primitive; confidence: medium
  - R, spec.md:35, "compute the quotient comparison to coker d." — operation: comparison coker d ≅ M; composite: cokernel of d (Arrows(Mod_R)) and the quotient mediator (048@0 spec.md:33) of q through the cokernel projection, with the inverse mediator; confidence: medium

## specs/053-based-module-indexed
- rows read: 3; native tasks read: 3
- how this spec marks derived operations: line 18: "formal constructions or already selected composites require no extra native operation"
- findings: none

## specs/054-based-module
- rows read: 3; native tasks read: 3
- how this spec marks derived operations: line 18: "formal constructions or already selected composites require no extra native operation"
- findings:
  - R, tasks.md:79, "Use the same native chosen basis and actual coordinate comparison Fin(n); rank is cardinal of basis index, with explicit finite observation." — operation: native rank and the Fin(n) specialization; composite: rank = cardinality of the index Fin(n) (a parameter projection); all operations are 053 at I=Fin(n) (spec.md:28); confidence: low

## specs/055-coord-indexed
- rows read: 3; native tasks read: 3
- how this spec marks derived operations: line 18: "formal constructions or already selected composites require no extra native operation"
- findings:
  - R, tasks.md:79, "Use native matrix of f in the two selected frames; evaluate e_N⁻¹ f e_M, and reconstruct actual map by e_N A e_M⁻¹." — operation: coordinate representative and its inverse; composite: e_N⁻¹∘f∘e_M and e_N∘A∘e_M⁻¹ are composites of selected 053 frames and Mod_R composition (spec.md:27); the text names the composite but requires a native matrix routine; confidence: low

## specs/056-coord
- rows read: 2; native tasks read: 3
- how this spec marks derived operations: line 18: "formal constructions or already selected composites require no extra native operation"
- findings:
  - R, tasks.md:79, "Composition, inversion and rank use actual abstract-map endpoints/rank. Matrix det/trace/charpoly are native square-matrix operations on explicitly selected matrices" — operation: rank of a linear map; charpoly; composite: rank(f) is an Arrows(Mod_R) invariant of the image; charpoly(A)=det(tI−A) is det over R[t]; all other operations are 055 at Fin(n) (spec.md:26); confidence: low

## specs/057-free-modules
- rows read: 2; native tasks read: 3
- how this spec marks derived operations: line 18: "formal constructions or already selected composites require no extra native operation"
- findings:
  - R, spec.md:27, "over ℤ and polynomial PIDs use the actual invariant-factor comparison (no nonzero nonunit torsion summands for a free finitely presented module)." — operation: freeness decision on PID presentations; composite: invariant-factor decomposition of the intrinsic module (Modules@1) followed by a test that no factor is a nonzero nonunit; confidence: medium
  - N, tasks.md:79, "for finite presented PID examples use actual Smith presentation and relation/torsion comparison (Modules@1/2)." — operation: reading Modules presentation storage; interface already given: the Modules leaf publishes the intrinsic invariant-factor decomposition; control example 3 forbids another provider from reading its Smith storage; confidence: medium

## specs/058-finitely-generated-modules
- rows read: 2; native tasks read: 3
- how this spec marks derived operations: line 18: "formal constructions or already selected composites require no extra native operation"
- findings:
  - R, tasks.md:79, "if a selected generating family is demanded choose native gens of the actual image/quotient and retain the augmentation." — operation: generating cover of an image or quotient; composite: image factorization of f∘q (051 spec.md:38) and p∘q for quotients (spec.md:27 "quotients retain projected generators"); confidence: medium

## specs/059-finite-rank-modules
- rows read: 2; native tasks read: 3
- how this spec marks derived operations: line 18: "formal constructions or already selected composites require no extra native operation"
- findings:
  - R, tasks.md:79, "or native PID Smith comparison on admitted finite presentations when Modules@1/2 is available." — operation: IsFiniteRank admission; composite: freeness classifier of 057@0 together with a selected Fin(n) framing (054@0) or finite generation (058@0); the Smith route also reads Modules storage (as 057); confidence: medium

## specs/060-slice-sets
- rows read: 3; native tasks read: 3
- how this spec marks derived operations: no marking found (rows give definitions only, e.g. line 32 "product is pullback over B")
- findings:
  - R, tasks.md:105, "`cat.slice_sets@0`, including `fun.slice_sets.forget`." — operation: fun.slice_sets.forget; composite: domain projection p:X→B ↦ X of the selected datum (spec.md:30); confidence: medium

## specs/061-coslice-sets
- rows read: 3; native tasks read: 3
- how this spec marks derived operations: no marking found (rows give definitions only, e.g. line 32 "coproduct in the coslice is pushout over B")
- findings: none

## specs/062-pointed-sets
- rows read: 4; native tasks read: 3
- how this spec marks derived operations: line 32: "no additivity or second pointed-specific solver."
- findings:
  - R, tasks.md:104, "`cat.pointed_sets@0`, including `fun.pointed_sets.projection`." — operation: fun.pointed_sets.projection; composite: carrier projection (X,x)↦X (spec.md:30, "the forgetful functor returns the carrier X"); confidence: medium

## specs/063-core-pointed-sets
- rows read: 2; native tasks read: 3
- how this spec marks derived operations: no marking found
- findings:
  - R, tasks.md:104, "`cat.core_pointed_sets@0`, including `fun.core_pointed_sets.stabilizer`, `cell.core_pointed_sets.stabilizer_ambient`." — operation: stabilizer functor and stabilizer_ambient cell; composite: stabilizer_ambient is a formal declaration (research.md:21); the stabilizer is Aut of (X,x) in Core(PointedSets) mapped by the forgetful functor into Aut_Set(X), and its action is conjugation e∘g∘e⁻¹ (composition and inverse). Uncertain whether Aut(-) of a core object is published at Core(Sets)@1; confidence: low

## specs/064-endofunctors-sets
- rows read: 5; native tasks read: 6
- how this spec marks derived operations: line 34: "triangle/naturality laws are formal."
- findings:
  - N, tasks.md:226, "`cat.endofunctors_sets@1`, including `fun.sets.list`, `cell.sets.list.unit`, `cell.sets.list.join`, `cell.sets.list.reverse`." — operation: fun.sets.list connected by the endofunctors leaf; interface already given: spec.md:19 "@1 co-develops with Sets@2 for List"; research.md:35 "Sets@2 owns the list map"; confidence: medium

## specs/065-well-ordered-sets
- rows read: 2; native tasks read: 3
- how this spec marks derived operations: no marking found
- findings:
  - R, spec.md:33, "For a finite selected well-order use its actual unique order isomorphism to Fin(n) with increasing order" — operation: order isomorphism X≅Fin(n); composite: position of x = cardinality of the subobject {y<x} (Cardinalities@0); uncertain whether that subobject construction is published on this domain; confidence: low

## specs/066-core-well-ordered-sets
- rows read: 2; native tasks read: 3
- how this spec marks derived operations: no marking found (only research.md:5 says "no distinct native order-type solver")
- findings:
  - R, tasks.md:104, "`cat.core_well_ordered_sets@0`, including `fun.well_ordered_sets.order_type`." — operation: OrderType functor; composite: codomain of the 065 selected iso X≅Fin(n) sent to the Ordinals@0 finite ordinal; on arrows the unique arrow of the thin category; research.md:5 "no distinct native order-type solver"; confidence: medium

## specs/067-enumerated-monotone-sets
- rows read: 2; native tasks read: 3
- how this spec marks derived operations: line 33: "The inclusion into EnumeratedSets acts identically on the underlying actual maps"
- findings:
  - R, tasks.md:104, "`cat.enumerated_monotone_sets@0`, including `fun.enumerated_monotone_sets.well_ordered_sets`." — operation: functor to WellOrderedSets (and spec.md:33 rank/unrank); composite: order pulled back along the selected ranking r, maps unchanged (spec.md:32-33); rank/unrank are EnumeratedSets@0 data through the identity-on-maps inclusion; confidence: medium

## specs/068-ordinals
- rows read: 4; native tasks read: 3
- how this spec marks derived operations: no marking found
- findings:
  - R, tasks.md:79, "the natural operations also act on actual inequality arrows via natural_sum_morphism and natural_product_morphism." — operation: natural sum/product and Card on arrows (also tasks.md:104 fun.ordinals.card); composite: Ordinals and Cardinalities are thin: the arrow is the unique arrow between the computed endpoints (object operation plus le / unique_morphism); confidence: low

## specs/069-magmas-with-two-operations
- rows read: 2; native tasks read: 3
- how this spec marks derived operations: line 33: "use the finite magma/quotient interface twice on the same carrier."
- findings: none

## specs/070-division-rings
- rows read: 2; native tasks read: 3
- how this spec marks derived operations: line 32: "the right quotient a/b is a b⁻¹" (definition as a composite)
- findings: none

## specs/071-modules-over-rings-ext
- rows read: 3; native tasks read: 3
- how this spec marks derived operations: no marking found (only research.md:5 says "The cocartesian comparison is formal")
- findings:
  - R, tasks.md:104, "`cat.modules_over_rings_ext@0`, including `fun.modules_ext.ring`, `fun.modules_ext.regular_section`." — operation: fun.modules_ext.ring and regular_section; composite: ring is the projection (R,M)↦R of the Grothendieck construction; regular_section is (R, regular module) with the formal comparison S⊗_R R≅S (research.md:5 "The cocartesian comparison is formal"); confidence: medium

## specs/072-torsion-free-modules
- rows read: 2; native tasks read: 3
- how this spec marks derived operations: no marking found
- findings:
  - R, spec.md:31, "On the admitted integral PID presentation compute the torsion-free quotient with actual projection and its universal factorization through torsion-free targets." — operation: torsion-free quotient and its factorization; composite: cokernel of the torsion-submodule inclusion (Modules@1, Arrows(Mod_R)); factor = quotient mediator of 048@0 spec.md:33; research.md:5 binds native torsion_free_quotient_projection; confidence: medium

## specs/073-quotients-sets
- rows read: 4; native tasks read: 3
- how this spec marks derived operations: line 19: "no new primitive computation is needed solely to change the category of an admitted epi arrow."
- findings: none

## specs/074-group-actions-sets
- rows read: 5; native tasks read: 3
- how this spec marks derived operations: line 35: "The fibre is the existing selected pullback; no second coset/set engine."
- findings: none

## specs/075-associative-unital-algebras
- rows read: 5; native tasks read: 3
- how this spec marks derived operations: the spec does not mark them; only the tasks template does: "derived compositions require no extra port" (tasks.md:78).
- findings:
  1. R, tasks.md:79, "[T014](...), algebra functor, unit and Hom transposes, after T013". Operation: the Hom transposes of Sym/T ⊣ U, required as a separate native child. Composite: the direction g ↦ U(g)∘η is the forgetful action on g composed with the selected unit η. The other direction is the universal extension that spec.md:37 already states. 076 spec.md:39-40 states the same transposes as "the generic adjunction compositions". Confidence: high.
  2. R, spec.md:28, "with actual insertion, word multiplication and adjunction Hom_Alg(T_R(R^(S)),A)≃Map(S,U(A))". Operation: both sides of the free-algebra adjunction bijection as an API row. Composite: Map(S,U(A)) side = U(g)∘insertion (forgetful map action and composition). Only the extension direction is primitive. The text does not mark the restriction direction as derived. Confidence: medium.
  3. R, tasks.md:79 ("algebra functor") with spec.md:29, "compute induced algebra maps of linear maps on the selected source and target quotients". Operation: Sym(f), Λ(f) and T(f) as a native algebra-functor child (sage-extensions T014). Composite: spec.md:37 itself states "The induced algebra map of f:M→N is that extension of the target unit composed with f", i.e. ext(η_N∘f). This uses the universal extension, the unit and composition. Confidence: medium.
  4. R, tasks.md:79, "[T016](...), homogeneous inclusion, degree maps and products, after T014/T015", with spec.md:29 "(and their degree components)". Operation: the degree-n maps of induced algebra maps, as a native child. Composite: π_n∘Sym(f)∘ι_n, i.e. the Graded(Mod_R)@0 degree inclusion/projection (078 row 1) and composition with the graded induced map. Γ(f) is the same case: spec.md:31 says "hence its actual degree maps". Confidence: medium.
  5. A, spec.md:35 (repeated in tasks.md:30), "Finite free algebras with supplied multiplication table". Data: structure constants in a chosen basis as the constructor input. The API row (spec.md:27, :30) gives the algebra by its multiplication map A⊗A→A and its unit, which are maps of Modules@0. Uncertain: Modules@0 maps on based finite free modules may be defined by matrices, and then this table is interface data. Confidence: low.

## specs/076-bialgebras-and-hopf-algebras
- rows read: 3; native tasks read: 3
- how this spec marks derived operations: inline. Example: "both transposes are the generic adjunction compositions, not a second evaluator" (spec.md:39-40).
- findings:
  1. R, spec.md:28, "A monoid hom f induces R[f] by linear extension [m]↦[f(m)]; retain its map on all four operations." Operation: the functor action R[f]. Composite: the underlying linear map is the free R-module functor of Modules@0 applied to U(f), then bialgebra admission. Uncertain: Modules@0 may not publish the free-module functor's map action on arbitrary finite set maps (noninjective f). Confidence: low.

## specs/077-bimodules
- rows read: 3; native tasks read: 3
- how this spec marks derived operations: inline. Example: "Reuse the same finite rational relation quotient and its mediator; no central tensor over K, additional formed category, specialized evaluator" (spec.md:33).
- findings: none

## specs/078-graded-modules
- rows read: 3; native tasks read: 3
- how this spec marks derived operations: no marking in spec.md; only the tasks template: "derived compositions require no extra port" (tasks.md:78).
- findings:
  1. R, spec.md:27, "A supplied underlying linear map admits a graded lift precisely when it preserves each selected degree; retain its actual component f_i with iota_N,i f_i = f iota_M,i.", with tasks.md:52, "Use the actual degree family and public component/injection/projection maps". Operation: a public component map f_i next to the injection and projection. Composite: f_i = π_{N,i}∘f∘ι_{M,i}, from the degree inclusions/projections of the same row and composition. Only the degree-preservation admission is a decision. Confidence: medium.

## specs/079-filtered-modules
- rows read: 3; native tasks read: 3
- how this spec marks derived operations: inline. Example: "Identity and composition follow by uniqueness of descent" (spec.md:28). Also tasks.md:52: "Associated graded and tensor filtration use the actual image, sum and quotient maps".
- findings: none

## specs/080-super-modules
- rows read: 3; native tasks read: 3
- how this spec marks derived operations: inline, as an allowed fused realization. Example: "The native implementation must either use the actual parity on the native graded parent or compose the existing homogeneous-component, tensor-map and scalar operations" (spec.md:33).
- findings: none

## specs/081-complexes-modules
- rows read: 4; native tasks read: 3
- how this spec marks derived operations: inline. Example: "The cone, shift and augmentation accessors use the retained actual biproduct/complex constructions rather than separate computational ports." (spec.md:50-51). Also spec.md:38: "rather than a separate homology-map evaluator".
- findings:
  1. R, spec.md:29, "For bounded finite-free complexes, the tensor complex has degree n the direct sum over i+j=n and differential d⊗id+(−1)^i id⊗d on degree i." Operation: the tensor complex (terms and differential). Composite: Modules@0 biproducts of module tensors, with the differential as the biproduct matrix of tensor maps and sign scalars. This is the same type of construction that spec.md:50-51 marks as derived for the cone, but the text does not mark the tensor complex. Uncertain: Ch(Mod_R) may intend the tensor complex as a primitive object constructor. Confidence: low.

## specs/082-topological-spaces
- rows read: 3; native tasks read: 3
- how this spec marks derived operations: inline. Example: "No independent topological quotient algorithm." (spec.md:28). Also tasks.md:125: "Exact set mediators supply uniqueness; no separate quotient engine."
- findings:
  1. R, spec.md:27, "Evaluate the open-subset predicate, interior and closure, and forget to Sets." Operation: closure. Composite: closure(S) = X \ interior(X \ S), i.e. interior and the BooleanAlgebras@0 complement (a named co-dependency, spec.md:19). Interior is the join of the stored opens contained in S. Confidence: medium.
  2. R, spec.md:28, "Subspace along a selected set mono j:J→U(T) has exactly the distinct inverse images of the open subsets of T, with continuous inclusion over j. Retain the unique continuous lift of any h:W→T whose underlying map factors through j". Operation: the subspace topology and its continuous lift. Composite: the family {j⁻¹(U)} is the set preimage action on the stored opens, given to the topology constructor. The lift is the Sets factor through the mono j, then continuity admission. Uncertain: the text names subspace as a native repair (spec.md:33), and the Sets@1 publication of preimage/image of a family is not verified. Confidence: low.

## specs/083-metric-spaces
- rows read: 6; native tasks read: 3
- how this spec marks derived operations: inline, for finite limits only. Example: "No separate native solver or additional leaf-specific cone interface." (spec.md:31).
- findings:
  1. R, spec.md:29, "Subspace along a selected mono j:J→U(M) restricts the distance to d_M(jx,jy) on J and returns the isometric inclusion over j. A nonexpansive h into M has a unique nonexpansive factor precisely when its image lies in that of j.", and spec.md:30, "Retain the selected set product, nonexpansive projections, and unique nonexpansive pairing with the specified projections." Operations: the subspace metric, its factor, the product projections and the pairing. Composite: the metric constructor applied to d_M∘(j×j) (or the max of the component distances), with the Sets@1 mono factor and pairing, then nonexpansive admission. research.md:12-21 confirms this realization. These rows are not marked like the equalizer row. Confidence: medium.
  2. R, spec.md:29, "Retain the comparison of the induced topology with the topological subspace along j, with both inverse arrows and the inclusion equation." Operation: the comparison Top(Sub_metric(j)) ≅ Sub_top(j, Top(M)) and its inverse. Composite: the unique continuous lift of Top(inclusion) through the 082 subspace (082 spec.md:28), and its inverse is the same carrier identity admitted as continuous. Confidence: medium.
  3. R, spec.md:32, "OpenBall(M,x,r) is the actual subset of the selected carrier with d(x,y)<r, for admitted nonnegative exact radii." Operation: open ball. Composite: the subset of the carrier cut out by the strict order predicate (LinearOrders@1/Fields@2) applied to d(x,−). research.md:15 says "Bind ... strict ball predicates through the existing finite map/subset operations". So it is bound as a port that is a composite. Confidence: medium.
  4. R, spec.md:32, "The topology functor gives the induced metric topology and sends a nonexpansive arrow to the same underlying continuous map. On finite separating metrics the induced topology is discrete". Operation: the topology functor on the V0 domain. Composite: Discrete∘Forget (082 row 3). The arrow action is the same underlying set map. Uncertain: the equality needs the formal discreteness theorem, and the general functor is not Discrete∘Forget. Confidence: low.

## specs/084-group-modules
- rows read: 4; native tasks read: 3
- how this spec marks derived operations: inline. Example: "These are applications of the ordinary module diagram calculus, not new invariant algorithms." (spec.md:28).
- findings:
  1. R, spec.md:27, "Evaluate and compose actual maps, restrict along a group hom on objects and arrows, and retain the comparison with a module over R[G] via the actual monoid algebra." Operation: restriction along φ:H→G. Composite: ρ∘φ (group hom composition of the published action homomorphism with φ) given to the action constructor. On arrows it is the same underlying linear map, re-admitted. research.md:7 lists a native restrict_action. Confidence: medium.
  2. R, same line spec.md:27 (the "comparison with a module over R[G]" clause). Operation: the action-module to R[G]-module comparison. Composite: the transpose of ρ under the monoid-algebra adjunction of 076 (spec.md:29 there). Uncertain: End_R(M) as a published algebra object is not verified. Confidence: low.
  3. R, spec.md:30, "Retain the actual underlying module comparisons, unit/counit and transposes". Operation: the transposes of the lifted extension⊣restriction adjunction. Composite: the generic adjunction compositions of unit/counit with the functor actions (076 spec.md:39-40 states this pattern). The row says "lift ... pointwise", but it does not mark the transposes as derived. Confidence: low.

## specs/085-cyclic-modules
- rows read: 3; native tasks read: 3
- how this spec marks derived operations: inline. Example: "This is the module quotient factor, not a new cyclic-category port." (spec.md:24).
- findings: none

## specs/086-torsors
- rows read: 3; native tasks read: 3
- how this spec marks derived operations: partial inline. Example: "τ(x,y) is the group projection of the inverse action comparison" (spec.md:23).
- findings:
  1. R, spec.md:24, "The evaluation map Hom_G(X,Y)→Y at any selected x is a bijection; its inverse sends y to (g x↦g y)." Also tasks.md:97: "Evaluation at the chosena and extension from its image are inverse on the full mapping object." Operation: the inverse of evaluation. Composite: y ↦ φ_{Y,y}∘φ_{X,x}⁻¹. The comparison G≅X, g↦gx, and its inverse y↦τ(x,y) are row 2 of the same table (spec.md:23). Confidence: medium.
  2. R, spec.md:22, "any such map between torsors is an isomorphism since choosing x identifies both torsors with the regular action by g↦gx and g↦g f(x).", with tasks.md:97, "the equivariant map witha↦v sendsb↦w,c↦u and has its actual inverse." Operation: the inverse of a torsor map. Composite: f⁻¹ = φ_{X,x}∘φ_{Y,f(x)}⁻¹, from the row 2 comparisons. Confidence: medium.

## specs/087-mono-sets
- rows read: 4; native tasks read: 3
- how this spec marks derived operations: no marking in spec.md; only the tasks template: "derived compositions require no extra port" (tasks.md:78).
- findings:
  1. R, spec.md:23, "The image of a finite A is bijective to A by the restriction of f; if f[A]=f[B], injectivity gives A=B. The selected restriction and inverse on the image are the actual maps." Also tasks.md:52: "Direct-image maps and inverse restrictions on each image use actual point maps". Operation: the restriction A→f[A] and its inverse. Composite: the Sets@1 image factorization of f∘(A↪X). The inverse is the Core(Sets)@0 inverse of that bijection. Confidence: medium.
  2. R, spec.md:23, "For n∈ℕ the object Sub_n(X)={A∈𝒫(X): A has cardinal n} and its direct image under a mono f form a functor MonoSets→MonoSets." Operation: the arrow action Sub_n(f). Composite: the factor of 𝒫(f)∘(Sub_n(X)↪𝒫(X)) through the mono Sub_n(Y)↪𝒫(Y). This uses the power-object direct image (spec.md:16 "Co-develop the corresponding power-object ... operations") and the row 3 inclusion. Uncertain: the power-object direct image on monos may not be published at Sets@1. Confidence: low.

## specs/088-abelian-groups
- rows read: 5; native tasks read: 3
- how this spec marks derived operations: inline, for the limit rows. Example: "Use the selected additive equivalence; equality is checked on the actual generating family of D." (spec.md:28). Also spec.md:27: "or their transported construction via the selected equivalence with ℤ-modules".
- findings:
  1. R, spec.md:25, "compute the finite biproduct (the direct product) with actual inclusions and projections, including the empty biproduct." Operation: the biproduct with inclusions, projections and mediators in AbelianGroups. Composite: the Modules@0/1 biproduct transported along the retained equivalence with ℤ-modules (spec.md:24). The coequalizer and equalizer rows state this transport, but this row does not. Uncertain: the transport of mediators through the multiplicative/additive equivalence may not be published. Confidence: low.

## specs/089-core-transport-witnesses
- rows read: 0 (no "Mathematical API" table); native tasks read: 8
- how this spec marks derived operations: inline. Example: "These are compositions of public mathematical APIs, evaluated generically by cas-dsl." (spec.md:98-99). Also FR-003 (spec.md:176-178).
- findings:
  1. R, tasks.md:74, "Include public finite extent/count, selected finite isomorphisms with both inverse conditions, the finite-cardinal constructor and cardinality action on isomorphisms for the existing first-call regression." Operation: the cardinality action on isomorphisms, in the native T001 "Bind" task. Composite: the identity of finiteCardinal(count(extent X)). Count and the finite-cardinal constructor are the bound primitives. research.md:28 calls it "the formal finite-cardinal constructor/action". Confidence: medium.
  2. R, tasks.md:74, "Bind already generic parameterized arrow-domain and square-component accessors wherever initial checked bodies need them", and tasks.md:176, "The single focused request calls the already qualified generic square left-component port." Operation: Arrow(C) domain and square-component accessors, bound in the leaf's native T001 (Paths backends/**) and tested as a port. Composite: the projection of a returned datum, i.e. the components of an Arrow-category morphism, which the generic Arrow construction supplies. Uncertain: "already generic" can mean a contract-level binding that the leaf does not implement. Confidence: medium.

## specs/090-independent-extension-trials
- rows read: 0 (no "Mathematical API" table; the "Full mechanism matrix" has 10 rows); native tasks read: 3
- how this spec marks derived operations: inline. Example: "Realize all derived operations through existing checked bodies and existing primitives, with no derived ports, forwarding methods, private evaluator" (spec.md:173-175, FR-005).
- findings: none
