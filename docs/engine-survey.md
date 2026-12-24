# What computer algebra systems provide for sets, orders, magmas to groups, rings and modules

Date of the inspection: 2026-12-23. The text extracts the mathematics: what each operation takes, what it returns (object and maps), where it decides. It does not prescribe data structures.

**Status.** This survey helps a leaf author to choose a native routine and to know its defects. It is not a specification. The meaning of an operation is stated in the [interface catalogue](https://github.com/dzackgarza/lean-categories/tree/main/specs/012-category-interfaces), its published form in `api/obligations` of the [contract repository](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts), and the order of the work in the [version plan](../README.md#version-plan). Names such as `BasedMod_R` are used in this text only.

## 0. How to read this

**Evidence marks.** `[run]`: executed for this survey. `[src]`: the source or documentation text was read at the linked revision. `[unverified]`: neither; recalled, or taken from an earlier record of the project. An operation row without a mark is `[src]`.

| System | Read | Executed |
|---|---|---|
| Sage | 10.9 (tag `10.9`, commit 686dc1a) | passagemath 10.8.17 (modular Sage distribution). It is not 10.9. Where a link to the 10.9 source stands beside a Sage defect, the code responsible was read there and is unchanged, unless the text says that 10.9 differs (5.4). A Sage defect without such a link was observed on 10.8.17 only. |
| GAP | master 4947b6e (2026-12-23) | 4.16.1 |
| CAP packages | CAP_project a6563ad, FinSetsForCAP eab5001, CategoricalTowers 6e7e1c9 | the same checkouts, in GAP 4.16.1 |
| Oscar, AbstractAlgebra, Hecke | bdfb8c1, b1c3da7, 5b51e91 | not executed (no Julia was installed) |
| Catlab | v0.17.7 | not executed |
| SymPy | b3c6251 | 1.14.0 |
| Macaulay2 | 79ddd0b (1.26.11) | 1.22 (Ubuntu package; not current) |
| Singular | no source read except where linked | 4.3.2 (Ubuntu package; not current) |
| PARI/GP | no source read | 2.15.4 (Ubuntu package; not current) |
| Magma | proprietary; documentation host not reachable | names are `[unverified]` |

The hosts `doc.sagemath.org` and `docs.oscar-system.org` could not be reached during the inspection. All links therefore go to the public source, whose docstrings are the text of the reference manuals.

**Scope tiers.** *Early*: needed by the first pass over a category, and cheap (a finite, total, already implemented algorithm). *Later*: wanted, but it needs an extra hypothesis, a second engine or a normal form that must be fixed first. *Long tail*: specialised, expensive, or partial.

**Four statements that hold in every section.** They are the main lesson of the comparison.

1. *A limit is a cone with its mediator, not an object.* CAP, Catlab and Oscar return the maps. Sage returns the object, and for most categories only some of the maps. SymPy and Singular return the object or a generating set only.
2. *Limits in sets, posets, magmas, monoids, groups, rings and modules are computed on underlying sets.* The forgetful functor creates them, so one set-level algorithm plus "lift the operation componentwise" is enough where the carriers are finite. For infinite carriers with generators (`ℤ^n`, polynomial rings) the same limit needs a structure-specific algorithm (kernels, elimination), because the carrier cannot be filtered. Colimits are never created: each category needs its own.
3. *Existence and choice are different inputs.* Finite is not enumerated; countable is not equipped with a ranking; free is not based; finitely generated is not equipped with generators. Every algorithm below that needs the chosen data is marked **needs choice**. Engines hide the choice (generator order, basis, monomial order, first iterator), and that hidden choice is what makes two engines disagree on a "same" result.
4. *The engines do not check the hypotheses of universal maps.* The caller must check the cone or cocone equation before asking for the mediator (evidence in 1.6, 1.8).

## 1. Sets

Notation: `Fin(n) = {0,…,n−1}`. A *counted* set is a finite set with a chosen bijection to `Fin(n)`; an *enumerated* set is a set `X` with a chosen injection `rank: X → ℕ` whose partial inverse is computable (`unrank`). A set has *decidable equality* if `x = y` is computable; every construction in this section needs it unless stated.

### 1.1 Finite sets, maps, composition, equality

**Mathematics.** Object: a finite set `X` given by its elements. Arrow `f: X → Y`: a total single-valued graph `{(x, f(x))}` with `f(x) ∈ Y`. Output of `compose(g,f)`: the arrow `X → Z`. Equality of arrows with equal endpoints: pointwise, `|X|` comparisons.

| System | Implementation |
|---|---|
| Sage | [`FiniteEnumeratedSet`](https://github.com/sagemath/sage/blob/10.9/src/sage/sets/finite_enumerated_set.py#L27), [`Set`](https://github.com/sagemath/sage/blob/10.9/src/sage/sets/set.py#L85), [`FiniteSetMaps(X,Y).from_dict(d)`](https://github.com/sagemath/sage/blob/10.9/src/sage/sets/finite_set_maps.py#L38) |
| CAP | [`FinSet`, `MapOfFinSets(X, graph, Y)`](https://github.com/homalg-project/FinSetsForCAP/blob/eab50015556470da2bf0243993d4657538b4ceaf/gap/FinSets.gd#L120), `PreCompose(f,g)` = `g∘f`, `IsWellDefined`; skeletal version [`SkeletalFinSets`](https://github.com/homalg-project/FinSetsForCAP/blob/eab50015556470da2bf0243993d4657538b4ceaf/gap/SkeletalFinSets.gd#L150) with objects `0,1,2,…` and arrows as value lists |
| Catlab | [`SkelFinSet`](https://github.com/AlgebraicJulia/Catlab.jl/blob/d1ea121e76d39c323c60a8a8fa9da5fa813f2988/src/categorical_algebra/setcats/skelfinsetcat/SkelFinSetCat.jl) (`FinSetInt`, `FinFunction`), [`FinSetC`](https://github.com/AlgebraicJulia/Catlab.jl/blob/d1ea121e76d39c323c60a8a8fa9da5fa813f2988/src/categorical_algebra/setcats/finsetcat/FinSetCat.jl) for labelled sets |
| GAP core | `GeneralMappingByElements` with `IsMapping`, `IsInjective`, `IsSurjective` `[run]` |
| Macaulay2 | `set`, equality, no arrow type |
| SymPy | [`FiniteSet`](https://github.com/sympy/sympy/blob/b3c62513209a5cee01d08b83d6877fa71794b6e2/sympy/sets/sets.py#L1986); arrows only as `Lambda`/`FiniteSet` of pairs; [`sympy.categories`](https://github.com/sympy/sympy/blob/b3c62513209a5cee01d08b83d6877fa71794b6e2/sympy/categories/baseclasses.py#L41) holds formal diagrams and computes nothing |

Total and decidable on finite sets with decidable equality.

**Defects.**
- Sage, composition: `g*f` exists only in the endomorphism monoid. `[run]` For `f: X→Y`, `g: Y→Y`, `g*f` raises `TypeError`. `[run]` Even `FiniteSetMaps(F,F)` is not recognised as an endomorphism parent, because [only an omitted codomain](https://github.com/sagemath/sage/blob/10.9/src/sage/sets/finite_set_maps.py#L174) selects that class; the product of two maps `F→F` then also raises `TypeError`. The composite must be formed from the two graphs.
- Sage, `FiniteEnumeratedSet` is a list, not a set: `[run]` `FiniteEnumeratedSet([1,1,2]).cardinality() = 3`, and `FiniteEnumeratedSet([1,2]) ≠ FiniteEnumeratedSet([2,1])`. `Set([1,2]) = Set([2,1])` is right. So `FiniteEnumeratedSet` on distinct labels is a *counted* set, and `Set` is a finite set.
- CAP `FinSets` compares elements with [object identity](https://github.com/homalg-project/FinSetsForCAP/blob/eab50015556470da2bf0243993d4657538b4ceaf/gap/FinSets.gi#L67) unless they are integers, characters, strings, or lists and records of these. `[run]` `1/2 in FinSet([1/2])` is `false` and `FinSet([(1,2)]) = FinSet([(1,2)])` is `false`. Use `SkeletalFinSets` (or integer/string labels) and keep the labels on the caller's side.
- Index base: Sage `Fin(n)` and CAP skeletal sets start at 0; Catlab and CAP `SkeletalFinSets1` start at 1.

**Recommendation.** Early. Primitive operations: constructor from graph, application, equality. Identity and composition are derived from application.

### 1.2 Cardinality

**Mathematics.** `|X| ∈ Card`. For finite `X` a natural number. For infinite `X` the answer is a cardinal, and "infinite" is not one. `|X×Y| = |X||Y|`, `|X⊔Y| = |X|+|Y|`, `|Y^X| = |Y|^|X|`, with `0·ℵ₀ = 0` and `κ^0 = 1`.

| System | Implementation | On infinite sets |
|---|---|---|
| Sage | `cardinality()`; product formula in [`Sets.CartesianProducts.cardinality`](https://github.com/sagemath/sage/blob/10.9/src/sage/categories/sets_cat.py#L2494) | `+Infinity` for `ℤ` and for `ℝ` alike `[run]`; the empty factor is handled: `∅×ℤ` has cardinality 0 `[run]` |
| GAP | `Size` | `infinity` `[run]` |
| CAP / Catlab | `Length`, `Cardinality` / `length` | not representable (CAP); `SetOb` has no size (Catlab) |
| SymPy | `len`, `is_finite_set` | `is_finite_set` is three-valued; `None` for `{n mod 3 : n∈ℤ}` `[run]` |

No system distinguishes `ℵ₀` from `2^{ℵ₀}`. The leaf can return natural numbers; every infinite cardinal must come from the formulas above, which are formal statements and not computations.

**Defects (Sage).**
- [`ImageSubobject.cardinality`](https://github.com/sagemath/sage/blob/10.9/src/sage/sets/image_set.py#L324) returns `|domain|` whenever the caller declared injectivity, and [`EnumeratedSets.map(f)`](https://github.com/sagemath/sage/blob/10.9/src/sage/categories/enumerated_sets.py#L959) declares it by default. `[run]` `FiniteEnumeratedSet([-1,0,1]).map(x ↦ x²)` reports cardinality 3 and lists `[1,0,1]`.
- [`DisjointUnionEnumeratedSets.cardinality`](https://github.com/sagemath/sage/blob/10.9/src/sage/sets/disjoint_union_enumerated_sets.py#L574) returns `+Infinity` for any infinite index family, also when every member is empty. Documented as incorrect; `[run]`.
- `Set(ℤ) ∩ Set(ℕ)`: `cardinality` and `is_finite` raise `NotImplementedError`; `Set(ℤ) ∪ Set(ℚ) = Set(ℚ)` answers `False`, which is wrong rather than undecided `[run]`.

**Recommendation.** Early for finite sets. The infinite case is not a leaf operation.

### 1.3 Finite products

**Mathematics.** For a finite family `(X_i)_{i∈I}`: the set `∏X_i`, the projections `π_i`, and for a cone `(f_i: T→X_i)` the unique `⟨f_i⟩: T → ∏X_i` with `π_i∘⟨f_i⟩ = f_i`. The empty product is a one-point set.

| System | Object | Projections | Mediator | Infinite factors |
|---|---|---|---|---|
| CAP | `DirectProduct(L)` | `ProjectionInFactorOfDirectProduct(L,k)` | [`UniversalMorphismIntoDirectProduct(L,T,τ)`](https://github.com/homalg-project/FinSetsForCAP/blob/eab50015556470da2bf0243993d4657538b4ceaf/gap/FinSets.gi#L632) | no |
| Catlab | [`product`, `limit(DiscreteDiagram)`](https://github.com/AlgebraicJulia/Catlab.jl/blob/d1ea121e76d39c323c60a8a8fa9da5fa813f2988/src/categorical_algebra/setcats/skelfinsetcat/Limits.jl#L30) | `legs` | `universal` | yes, in [`SetC`](https://github.com/AlgebraicJulia/Catlab.jl/blob/d1ea121e76d39c323c60a8a8fa9da5fa813f2988/src/categorical_algebra/setcats/setcat/Limits.jl#L15) by tuples |
| Sage | `cartesian_product([X,Y])` | [`cartesian_projection(i)`](https://github.com/sagemath/sage/blob/10.9/src/sage/categories/sets_cat.py#L2591) | none; build tuples | yes |
| GAP core | `Cartesian`, `EnumeratorOfCartesianProduct` | none | none | no |
| SymPy | [`ProductSet`](https://github.com/sympy/sympy/blob/b3c62513209a5cee01d08b83d6877fa71794b6e2/sympy/sets/sets.py#L866) | none | none | yes |

The empty product: Sage cardinality 1 `[run]`, CAP cardinality 1 `[run]`.

**Defects.** `[run]` In Sage `cartesian_projection(1)` on the product of sets is an `attrcall` object, not a map with domain and codomain. Element order differs: Sage varies the last factor fastest, CAP and SymPy the first. The order is not part of the product; it is part of a counting of it.

**Recommendation.** Early. With projections and pairing as primitives, `f×g` is derived.

### 1.4 Coproducts (disjoint unions)

**Mathematics.** `⊔X_i = {(i,x) : x∈X_i}`, injections `ι_i(x) = (i,x)`, mediator `[f_i](i,x) = f_i(x)`. Disjointness is part of the construction, not a hypothesis on the family.

| System | Object and maps |
|---|---|
| CAP | `Coproduct`, `InjectionOfCofactorOfCoproduct`, `UniversalMorphismFromCoproduct` `[run]` |
| Catlab | `coproduct`, `legs`, `universal`; [infinite summands by tagged elements](https://github.com/AlgebraicJulia/Catlab.jl/blob/d1ea121e76d39c323c60a8a8fa9da5fa813f2988/src/categorical_algebra/setcats/setcat/Colimits.jl#L34) |
| Sage | [`DisjointUnionEnumeratedSets(family, keepkey=True)`](https://github.com/sagemath/sage/blob/10.9/src/sage/sets/disjoint_union_enumerated_sets.py#L29); elements are pairs; no injection maps, no mediator |
| SymPy | [`DisjointUnion`](https://github.com/sympy/sympy/blob/b3c62513209a5cee01d08b83d6877fa71794b6e2/sympy/sets/sets.py#L2299); pairs `(x, i)`, iterable for infinite summands |

**Defects.** Sage with `keepkey=False` (the default) is a union of sets that the caller asserts to be disjoint. `[run]` For the family `({1,2,3},{1,2,3})` it lists `[1,2,3,1,2,3]` and reports 6 elements. Only `keepkey=True` is a coproduct.

**Recommendation.** Early.

### 1.5 Equalizers and subsets

**Mathematics.** For `f,g: X→Y`: `Eq = {x : f(x)=g(x)}`, the inclusion `e: Eq→X`, and for `t: T→X` with `f t = g t` the unique `T→Eq`. More generally a decidable predicate `P: X → Ω` gives the subset `{x : P(x)}` with inclusion, and the assignment `(S↪X) ↦ χ_S` is a bijection `Sub(X) ≅ Hom(X,Ω)` (`Ω` has two elements in decidable logic). Equalizers are the subsets for `P(x) = (f(x)=g(x))`.

| System | Equalizer | Subset by predicate | Classifier |
|---|---|---|---|
| CAP | [`Equalizer`](https://github.com/homalg-project/FinSetsForCAP/blob/eab50015556470da2bf0243993d4657538b4ceaf/gap/FinSets.gi#L821), `EmbeddingOfEqualizer`, `UniversalMorphismIntoEqualizer` | `Filtered` | [`SubobjectClassifier`](https://github.com/homalg-project/FinSetsForCAP/blob/eab50015556470da2bf0243993d4657538b4ceaf/gap/FinSets.gi#L1089), `ClassifyingMorphismOfSubobject` |
| Catlab | [`equalizer`](https://github.com/AlgebraicJulia/Catlab.jl/blob/d1ea121e76d39c323c60a8a8fa9da5fa813f2988/src/categorical_algebra/setcats/skelfinsetcat/Limits.jl#L56), `incl`, `universal` | `PredicatedSet` | [`Subsets.jl`](https://github.com/AlgebraicJulia/Catlab.jl/blob/d1ea121e76d39c323c60a8a8fa9da5fa813f2988/src/categorical_algebra/setcats/Subsets.jl) |
| Sage | none | [`ConditionSet(X, P)`](https://github.com/sagemath/sage/blob/10.9/src/sage/sets/condition_set.py#L26) | none |
| SymPy | none | [`ConditionSet(x, P, X)`](https://github.com/sympy/sympy/blob/b3c62513209a5cee01d08b83d6877fa71794b6e2/sympy/sets/conditionset.py#L20) | none |

**Where it decides.** Finite `X` and decidable `=` on `Y`: total. Infinite enumerated `X`: membership in `Eq` is decidable, enumeration by filtering is partial (the search for the next element need not end), and emptiness, finiteness and cardinality of `Eq` are not computable in general. Sage reflects this: `ConditionSet(ZZ, x>3)` iterates `4,5,6,…` and has no `cardinality` method `[run]`. So "enumerated" is not inherited by decidable subsets of infinite sets without a bound.

**Recommendation.** Early on finite sets. On infinite sets expose membership only.

### 1.6 Pullbacks

**Mathematics.** For `f: X→Z`, `g: Y→Z`: `P = {(x,y) : f(x)=g(y)}` with `p: P→X`, `q: P→Y`, `f p = g q`, and for `(a: T→X, b: T→Y)` with `f a = g b` the unique `T→P`. Equivalent forms used by the engines: (i) equalizer of `f π₁, g π₂` on `X×Y`, cost `|X||Y|`; (ii) `P = ⊔_{x∈X} g⁻¹(f(x))`, cost `|X|+|Y|+|P|` once the fibres of `g` are indexed. Form (ii) shows the useful primitive: the *fibre* `g⁻¹(z)`. It also covers one infinite case: if `X` is enumerated and `g` has computable finite fibres, then `P` is enumerated, although form (i) would only filter.

| System | Object, legs, mediator |
|---|---|
| CAP | [`FiberProduct`](https://github.com/homalg-project/CAP_project/blob/a6563adbd400912e4ab29ad100403e350639f9f4/CAP/gap/DerivedMethods.gi#L697), `ProjectionInFactorOfFiberProduct`, `UniversalMorphismIntoFiberProduct`, derived from product and equalizer (form i); any number of legs `[run]` |
| Catlab | [`pullback`, hash join](https://github.com/AlgebraicJulia/Catlab.jl/blob/d1ea121e76d39c323c60a8a8fa9da5fa813f2988/src/categorical_algebra/setcats/skelfinsetcat/Limits.jl#L160) (form ii), any number of legs, `universal` |
| Sage, GAP core, SymPy, Oscar, Macaulay2 | none for sets. In Sage `pushout` in [`sage.categories.pushout`](https://github.com/sagemath/sage/blob/10.9/src/sage/categories/pushout.py#L3984) is the coercion model's common-overparent search, not a pushout of a span |

**Defects.** CAP does not check the cone equation. `[run]` In `FinSets` an incompatible pair either fails late with an error about elements, or returns a map; see 1.8 for a silent wrong result. Catlab: for arbitrary sets the [`universal` of a pullback in `SetC` is not implemented](https://github.com/AlgebraicJulia/Catlab.jl/blob/d1ea121e76d39c323c60a8a8fa9da5fa813f2988/src/categorical_algebra/setcats/setcat/Limits.jl#L84).

**Recommendation.** Early for finite sets. The kernel pair is the case `f=g`; the preimage `f⁻¹(S)` is the case where `g` is an inclusion.

### 1.7 Images

**Mathematics.** For `f: X→Y`: `im f ⊆ Y` with inclusion `m`, the surjection `e: X→im f`, `f = m e`; universal: every factorisation of `f` through a mono `j` gives a unique `im f → dom j`. In sets the coimage `X/ker f` maps bijectively to `im f`.

| System | Implementation |
|---|---|
| CAP | [`ImageEmbedding`](https://github.com/homalg-project/FinSetsForCAP/blob/eab50015556470da2bf0243993d4657538b4ceaf/gap/FinSets.gi#L795), `CoastrictionToImage`, `UniversalMorphismFromImage`, `CoimageObject`, `AstrictionToCoimage` `[run]` |
| Catlab | no image operation found in the v0.17.7 set categories; `preimage` exists |
| Sage | [`f.image()`](https://github.com/sagemath/sage/blob/10.9/src/sage/categories/sets_cat.py#L1844), a subobject with `ambient`, `lift`, `retract`; no `e` as a map |
| SymPy | [`ImageSet(Lambda(n, 2n), ℤ)`](https://github.com/sympy/sympy/blob/b3c62513209a5cee01d08b83d6877fa71794b6e2/sympy/sets/fancysets.py#L294) |
| GAP | `Image(f)` |

**Where it decides.** Finite `X`: total. Infinite `X`: the image is recursively enumerable; membership and equality are undecidable in general. SymPy decides linear integer cases (`{2n}∩{3n} = {6n}` `[run]`) but `{2n} == {−2n}` is `False` `[run]`, because `==` is structural. Structural equality on symbolic sets must never be reported as mathematical inequality. Sage: `ImageSet(x ↦ 0·x, ℤ)` raises `NotImplementedError` for its cardinality; correct refusal `[run]`.

**Recommendation.** Early for finite `X`. Later: images of `ℤ` under affine maps (they are the arithmetic progressions, a normal form exists).

### 1.8 Coequalizers and quotients by a generated equivalence relation

**Mathematics.** For `f,g: A→X`: `Q = X/~` where `~` is the equivalence relation generated by `f(a) ~ g(a)`; the projection `q: X→Q` with `q f = q g`; for `h: X→T` with `h f = h g` the unique `h̄: Q→T`, `h̄ q = h`. "Quotient by a relation `R ⊆ X×X`" is the coequalizer of the two projections of `R`. Computation is connected components of a graph: union-find, near-linear.

| System | Implementation |
|---|---|
| Catlab | [`coequalizer` (union-find)](https://github.com/AlgebraicJulia/Catlab.jl/blob/d1ea121e76d39c323c60a8a8fa9da5fa813f2988/src/categorical_algebra/setcats/skelfinsetcat/Colimits.jl#L52), `proj`, `universal`. The mediator checks that `h` is constant on classes and raises an error otherwise |
| CAP | [`Coequalizer`](https://github.com/homalg-project/FinSetsForCAP/blob/eab50015556470da2bf0243993d4657538b4ceaf/gap/FinSets.gi#L845), `ProjectionOntoCoequalizer`, `UniversalMorphismFromCoequalizer`; elements of `Q` are the classes |
| GAP core | [`EquivalenceRelationByPairs`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/relation.gd#L768), `EquivalenceClasses`. `EquivalenceRelationPartition` omits singleton classes `[run]` |
| Sage | [`DisjointSet`](https://github.com/sagemath/sage/blob/10.9/src/sage/sets/disjoint_set.pyx#L665): union-find with `union`, `find`, `root_to_elements_dict`; gives the partition, no quotient set and no maps |
| SymPy | none for sets; `DisjointSet` helper `[unverified]` |

**Where it decides.** Finite `X`: total. Infinite `X` with a finite relation: total (only finitely many elements are touched), but no engine does it. Infinite, effectively listed relation: equality in `Q` is semi-decidable only; this contains the word problem.

**Defects.** `[run]` CAP `UniversalMorphismFromPushout` on a cocone that does not commute returns a map and `IsWellDefined` answers `true`: for `f=(0,1,1,2)`, `g=(1,1,2,2): 4→3`, the cocone `(5,5,7),(5,5,5)` does not commute (`f(3)=2 ↦ 7`, `g(3)=2 ↦ 5`), and the result is `[5,5]`. The value is read from one representative. The caller must check `h f = h g`.

**Normal form.** The quotient has no canonical labels. Catlab numbers classes by the order of union-find roots, CAP lists classes by first element. Specify results by `q` and `h̄`, or by "`q(x)=q(y)`", never by labels.

**Recommendation.** Early.

### 1.9 Pushouts

**Mathematics.** For `f: A→X`, `g: A→Y`: `(X⊔Y)/(f(a)~g(a))` with two legs and a mediator. CAP: `Pushout`, `InjectionOfCofactorOfPushout`, `UniversalMorphismFromPushout` `[run]`. Catlab: [`pushout`](https://github.com/AlgebraicJulia/Catlab.jl/blob/d1ea121e76d39c323c60a8a8fa9da5fa813f2988/src/categorical_algebra/setcats/skelfinsetcat/Colimits.jl#L116) as composite of coproduct and coequalizer. Others: none. Derived from 1.4 and 1.8. The legs are injective only if the opposite legs are.

**Recommendation.** Early, as a derived operation: no leaf primitive is needed.

### 1.10 Limits and colimits of finite diagrams

**Mathematics.** Let `Q` be a finite graph and `D` a diagram of sets on it, that is, on the free category on `Q`. For a category `I` with generators `Q` and relations, a functor on `I` restricts to `D` on `Q` with the *same* limit and colimit: cones and cocones see only the generating arrows. So a finite diagram is a finite list of sets and a finite list of maps; the relations play no part.

- `lim D = {(x_i) ∈ ∏D_i : D(a)(x_{s(a)}) = x_{t(a)} for each edge a}`, with projections and mediator.
- `colim D = (⊔D_i)/(x ~ D(a)(x))`, with injections and mediator.

| System | Implementation |
|---|---|
| Catlab | [`limit(::FreeGraph)`](https://github.com/AlgebraicJulia/Catlab.jl/blob/d1ea121e76d39c323c60a8a8fa9da5fa813f2988/src/categorical_algebra/setcats/skelfinsetcat/Limits.jl#L394) and [`colimit(::FreeGraph)`](https://github.com/AlgebraicJulia/Catlab.jl/blob/d1ea121e76d39c323c60a8a8fa9da5fa813f2988/src/categorical_algebra/setcats/skelfinsetcat/Colimits.jl#L191), exactly the formulas above, with `universal`. The limit filters the whole product ("simple and direct, but extremely inefficient!" in its own comment); [bipartite diagrams](https://github.com/AlgebraicJulia/Catlab.jl/blob/d1ea121e76d39c323c60a8a8fa9da5fa813f2988/src/categorical_algebra/setcats/skelfinsetcat/Limits.jl#L220) use joins |
| CAP | [`Limit`, `ProjectionInFactorOfLimit`, `UniversalMorphismIntoLimit`, `Colimit`, …](https://github.com/homalg-project/CategoricalTowers/blob/6e7e1c902bcd75efe63cad092bd37198bbde2456/ToolsForCategoricalTowers/gap/Tools.gd#L364) from a list of objects and decorated edges |
| Sage, SymPy, GAP core, Oscar, Macaulay2 | none |

**Recommendation.** Early as a *derived* operation from products and equalizers (coproducts and coequalizers). Its value is in the specification: every category that has the four primitives gets finite limits and colimits without a new leaf.

### 1.11 Filtered colimits and infinite diagrams

**Mathematics.** For a directed system `(X_i, φ_{ij})`: `⊔X_i / (x_i ~ x_j iff φ_{ik}(x_i) = φ_{jk}(x_j) for some k)`. For a sequence `X_0→X_1→…` two elements are equal iff they become equal at a finite stage. Equality is semi-decidable; it is decidable if all transition maps are injective (then compare at `max(i,j)`), or if the sequence is stationary after a known index. If each `X_i` is enumerated then the colimit has a surjection from `ℕ`, and it is enumerated if equality is decidable.

No surveyed system has it for sets: a search for direct limits, directed and filtered colimits over the sources of Sage (the directories listed in 0), GAP, CAP, CategoricalTowers, Oscar, AbstractAlgebra, Hecke and Catlab found nothing `[src]`. What the engines have are the *results* of such colimits as separate objects: `ℕ`, polynomial rings, the algebraic closure of a finite field, [countable disjoint unions](https://github.com/sagemath/sage/blob/10.9/src/sage/sets/disjoint_union_enumerated_sets.py#L29).

**Recommendation.** Later, restricted to sequential colimits with injective transition maps (increasing unions), where equality and enumeration are total. The general case is long tail and belongs to the formal side.

### 1.12 Function sets, power sets

**Mathematics.** `Y^X` with evaluation `Y^X×X→Y` and currying; `P(X) ≅ Ω^X` with direct image `f_!`, preimage `f⁻¹`.

Sage: `FiniteSetMaps(X,Y)` is a finite enumerated set with `rank`/`unrank` `[run]`, correct for empty sets (`|∅→2| = 1`, `|1→∅| = 0` `[run]`); [`Subsets(X)`](https://github.com/sagemath/sage/blob/10.9/src/sage/combinat/subset.py#L169) has `rank`, `unrank`; `Subsets(ZZ).cardinality()` raises `TypeError` `[run]`. CAP: `ExponentialOnObjects`, `CartesianLeftEvaluationMorphism`, `CartesianLambdaIntroduction`. GAP: `EnumeratorOfCombinations`, `EnumeratorOfTuples` with random access both ways `[run]`. Sizes are exponential.

**Recommendation.** Early for the object, evaluation and preimage; enumeration of `Y^X` later.

### 1.13 Enumeration: n-th element, rank, unrank — **needs choice**

**Mathematics.** Data: an injection `rank: X→ℕ` with image an initial segment, and its inverse `unrank`. Laws: `unrank(rank x) = x`, and `rank(unrank n) = n` for `n < |X|`. Constructions on enumerated sets, each with explicit formulas in both directions:

| Construction | Order |
|---|---|
| finite product, all factors finite | mixed radix |
| finite product, some factor infinite | total rank `Σ rank(x_i)`, then a fixed order on the finitely many tuples of that total ("diagonal"); any lexicographic order is wrong if a non-leading factor is infinite |
| finite coproduct of infinite sets | interleaving |
| bijection `φ: X→Y` | transport: `rank_Y = rank_X∘φ⁻¹` |
| subset with decidable membership | only if finite or with a computable "next"; see 1.5 |

Iteration is weaker than ranking: an iterator gives `unrank` by running `n` steps and `rank` only by search.

| System | `ℤ` | `ℚ` | `ℤ^n`, `ℚ^n` | finite products |
|---|---|---|---|---|
| GAP | [`Enumerator(Integers)`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/integer.gi#L1313), `e[i]`, `Position(e,x)` | [`Enumerator(Rationals)`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/rational.gi#L189), both directions | `Enumerator(Integers^n)`, `Enumerator(Rationals^n)`: both directions, checked `Position(e,e[i])=i` for `i≤3000` (`ℤ³`) and `i≤2000` (`ℚ²`) `[run]` | [`EnumeratorOfCartesianProduct`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/combinat.gd#L593) |
| Sage | `ZZ.rank`, `ZZ.unrank` `[run]` | iteration only; `QQ` is not in `EnumeratedSets()` `[run]` | iteration; see defects | [`rank`, `unrank`](https://github.com/sagemath/sage/blob/10.9/src/sage/categories/finite_enumerated_sets.py#L720) for finite factors |
| SymPy | iteration | iteration | `ProductSet` iterates diagonally `[run]` | iteration |
| Catlab, CAP, Oscar | none for infinite sets | | | list order |

**Defects (Sage).**
- [`FreeModule_generic.__iter__`](https://github.com/sagemath/sage/blob/10.9/src/sage/modules/free_module.py#L2489) does not enumerate `R^n` for infinite `R ≠ ℤ`. `[run]` The first coordinate runs through `R` for ever: `QQ^2` yields `(0,0),(1,0),(−1,0),(1/2,0),…` and never `(0,1)`; the same for `ℚ(i)²`. Mechanism: the branch that uses integer coefficient tuples is taken for `R in InfiniteEnumeratedSets()`; [`QQ` does not declare that category](https://github.com/sagemath/sage/blob/10.9/src/sage/rings/rational_field.py#L235), and a search of the ring sources finds only [`ZZ`](https://github.com/sagemath/sage/blob/10.9/src/sage/rings/integer_ring.pyx#L297) declaring it. `QQ^2` therefore reaches the last branch, an odometer that advances the second coordinate only when the first iterator is exhausted. The missing elements are all vectors off the first axis, not only those with fractional coordinates. The integer branch would be wrong for any other ring that declared the category.
- The correct algorithm is present one level lower: [the Cartesian product of sets](https://github.com/sagemath/sage/blob/10.9/src/sage/categories/sets_cat.py#L2234) uses the diagonal order ([`cantor_product`](https://github.com/sagemath/sage/blob/10.9/src/sage/misc/mrange.py#L624)) as soon as a non-leading factor is infinite; `[run]` `cartesian_product([QQ,QQ])` reaches `(0,1/2)` in ten steps. `ℤ^n`, `ℚ^n` and infinite products have no `rank`/`unrank` `[run]`.

This is the case for transport: GAP's [`EnumeratorByBasis(B)`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/basis.gi#L412) enumerates any module with a chosen finite basis `B` by enumerating the coordinate module and applying the coordinate isomorphism in both directions. One set-level algorithm (finite product of enumerated sets) and one bijection (coordinates) give the enumeration of every based module.

**Recommendation.** Early: `ℕ`, `ℤ`, finite products, transport along a bijection. `ℚ` early if one fixed order is written down (Sage, GAP and SymPy use three different orders). Backend GAP.

### 1.14 Equality of sets, subset order, Boolean operations

Finite subsets of one ambient set: `∪, ∩, \, Δ, ⊆, =`, complement. All systems. Decidable. For infinite sets given by predicates: undecidable. SymPy simplifies unions of intervals and intersections of arithmetic progressions (`Range(0,∞,4) ∩ Range(2,∞,6) = Range(8,∞,12)` `[run]`) and leaves the rest symbolic. The honest outputs are true, false, undecided.

**Recommendation.** Early for finite sets (derived from `χ`). Later: finite unions of arithmetic progressions, a decidable Boolean algebra (the eventually periodic subsets of `ℤ`).

## 2. Partially and totally ordered sets

### 2.1 Construction and comparison

**Mathematics.** A partial order on `P` is a reflexive, transitive, antisymmetric relation. Three inputs occur in practice and are different operations:
1. the full relation `≤` (three axioms to check, `O(n³)`);
2. a relation `R` whose reflexive-transitive closure is taken; the result is a preorder, and a poset iff `R` has no cycle through two distinct elements;
3. the cover relations (Hasse diagram): `R` acyclic and equal to its own transitive reduction. This presentation exists for finite (more generally locally finite) posets only: `ℚ` has no covers.

| System | Implementation |
|---|---|
| Sage | [`Poset((E, R))`, `Poset((E, f))`](https://github.com/sagemath/sage/blob/10.9/src/sage/combinat/posets/posets.py#L321); `le`, `cover_relations`, `lequal_matrix` |
| Macaulay2 | [`poset(E, R)`](https://github.com/Macaulay2/M2/blob/79ddd0bd62629a2357a9d6184a33ff5b87dfc2ca/M2/Macaulay2/packages/Posets.m2#L236), `transitiveClosure`, `compare`; an option chooses how antisymmetry is checked |
| Oscar | [`partially_ordered_set`](https://github.com/oscar-system/Oscar.jl/blob/bdfb8c11e6ccfb9c3f558263aac3a5e0f0cc2e5d/src/Combinatorics/PartiallyOrderedSet/functions.jl) from cover relations in topological order, from a directed graph, or from inclusions |
| GAP | [`PartialOrderByOrderingFunction(D, f)`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/relation.gd#L696): checks the three axioms and returns `fail` otherwise `[run]`; posets as digraphs in the Digraphs package `[unverified]` |
| SymPy, PARI, Singular, CAP | none |

**Where it decides.** Finite `P`. Infinite posets exist only as comparison in a parent: `ZZ` and `QQ` compare elements, but `ZZ in Posets()` is `False` `[run]`, so Sage's poset interface does not reach them.

**Defects.** `[run]` `Poset((E, f))` with a function `f` that is not transitive does not report the error: it takes the transitive closure and answers `le(1,3) = True` where `f(1,3)` is false. Cycles are reported ("not directed acyclic"). A leaf that receives "the full relation" must check transitivity itself, or use GAP's constructor, which does (`[run]` `fail` on the same input). `Poset` equality compares labelled relations, not isomorphism type.

**Recommendation.** Early: input 1 with checks, `le`, and input 2 as a separate operation "poset generated by". Cover relations early, as data derived from a finite poset.

### 2.2 Monotone maps

**Mathematics.** `f: P→Q` with `x ≤ y ⇒ f(x) ≤ f(y)`; for finite `P` it is enough to check covers. An isomorphism is a bijection monotone in both directions; a monotone bijection need not be one. An order embedding also reflects `≤`.

Sage: [`P.is_poset_morphism(f, Q)`](https://github.com/sagemath/sage/blob/10.9/src/sage/categories/finite_posets.py#L200) checks a Python function; there is no arrow object with composition. [`is_isomorphic(Q)`](https://github.com/sagemath/sage/blob/10.9/src/sage/combinat/posets/posets.py#L4686) returns a boolean, and with `certificate=True` (10.9 source) also the isomorphism. Macaulay2: [`isomorphism(P,Q)`](https://github.com/Macaulay2/M2/blob/79ddd0bd62629a2357a9d6184a33ff5b87dfc2ca/M2/Macaulay2/packages/Posets.m2#L574) returns the map, `areIsomorphic` the boolean. Oscar: none found.

**Recommendation.** Early: arrow = set map + check on covers (or on all pairs). Isomorphism search later (graph isomorphism).

### 2.3 Limits

**Mathematics.** The forgetful functor `Pos → Set` creates limits: the product has the componentwise order, the equalizer and the pullback the induced order. Same projections and mediators as in sets; the mediator is monotone automatically.

Sage has [`product`](https://github.com/sagemath/sage/blob/10.9/src/sage/combinat/posets/posets.py#L5196) (object only, no projections) and [`subposet`](https://github.com/sagemath/sage/blob/10.9/src/sage/combinat/posets/posets.py#L6446). Macaulay2 `product`. No system has equalizers or pullbacks of posets.

**Recommendation.** Early, *without a new algorithm*: set-level limit from section 1 plus the componentwise comparison. This is a good early test of transport along `Pos → Set`.

### 2.4 Coproducts, coequalizers, pushouts

**Mathematics.** The coproduct is the disjoint union with no comparabilities between the summands; the forgetful functor preserves it. Coequalizers are not preserved. For `f,g: A→P`: form the set quotient `Q₀ = P/(f(a)~g(a))`, the preorder generated by the images of `≤`, then its *antisymmetrization*: identify `x,y` with `x≤y≤x` (contract strongly connected components). Example: `P = {0<1}⊔{0'<1'}`, `1~0'`, `1'~0` gives one point, while the set coequalizer has two. The projection and mediator exist as usual.

Sage has [`disjoint_union`](https://github.com/sagemath/sage/blob/10.9/src/sage/combinat/posets/posets.py#L5445) (labels `(i,x)`), no quotient of posets by a relation, and the needed graph step as `DiGraph.strongly_connected_components_digraph()` `[run]`. Others: none.

**Recommendation.** Coproduct early. Coequalizer and pushout early as compositions (union-find, transitive closure, strong components): every step is linear or cubic and total. The antisymmetrization functor `Preord → Pos`, left adjoint to the inclusion, is worth naming in the specification.

### 2.5 Constructions that are not limits or colimits

| Operation | Statement | Sage | Macaulay2 | Tier |
|---|---|---|---|---|
| Dual | `P^op` | [`dual`](https://github.com/sagemath/sage/blob/10.9/src/sage/combinat/posets/posets.py#L5902) | `dual` | early |
| Down-set, up-set, interval | `↓S`, `↑S`, `[a,b]` | [`order_ideal`](https://github.com/sagemath/sage/blob/10.9/src/sage/combinat/posets/posets.py#L6758), `order_filter`, `closed_interval` | `orderIdeal`, `filter`, `closedInterval` | early |
| Minimal, maximal, least, greatest | least exists or not | `minimal_elements`, `bottom` | `minimalElements` | early |
| Meet, join | greatest lower bound, partial | [`meet`](https://github.com/sagemath/sage/blob/10.9/src/sage/combinat/posets/posets.py#L2420), `is_lattice` | `posetMeet`, `isLattice` | early (partial result) |
| Ordinal sum | `P` below `Q` | [`ordinal_sum`](https://github.com/sagemath/sage/blob/10.9/src/sage/combinat/posets/posets.py#L5606) | | later |
| Linear extension | a total order containing `≤` | [`linear_extension`](https://github.com/sagemath/sage/blob/10.9/src/sage/combinat/posets/posets.py#L1615) | `linearExtensions` | later; **a choice**, not a functor |
| Möbius function | inverse of `ζ` in the incidence algebra | [`moebius_function`](https://github.com/sagemath/sage/blob/10.9/src/sage/combinat/posets/posets.py#L4230) | `moebiusFunction` | later |
| Lattice of down-sets | `P ↦ Hom_Pos(P, 2)` (contravariant) | `order_ideals_lattice` | `distributiveLattice` | later, exponential |
| Dedekind–MacNeille completion | smallest complete lattice containing `P` | [`completion_by_cuts`](https://github.com/sagemath/sage/blob/10.9/src/sage/combinat/posets/posets.py#L8758) | | long tail |
| Width, dimension, chains | Dilworth; order dimension (NP-hard) | [`width`](https://github.com/sagemath/sage/blob/10.9/src/sage/combinat/posets/posets.py#L4880), `dimension` | `dilworthNumber` | long tail |

Checked `[run]` on small examples: `B₃` has 48 linear extensions; the completion of a 3-element antichain has 5 elements.

### 2.6 Total orders

**Mathematics.** Linearly ordered sets with monotone maps. A finite total order on `n` elements is uniquely isomorphic to `Fin(n)`; so for finite total orders "sorted list" *is* the counting, and here existence gives the choice for free. This is the one case where the forgetful functor from the "data chosen" category has a canonical section. For infinite orders this fails.

Products do not exist in general. Maps from the one-point order are elements, so a product of two 2-element chains would have the four pairs as elements; `(0,1)` and `(1,0)` would have to be comparable, and then one of the projections would not be monotone. The lexicographic product is a different construction, without the projection to the second factor being monotone. Equalizers exist (restriction).

Operations: comparison, `min`, `max` of a nonempty finite set, sort, successor in a finite or discrete order, rank in a finite order. All systems have them for numbers. Sage: `min`, `sorted`, `Poset.is_chain`. Sorting requires totality: Python's `sorted` on a partial order (for example Sage sets under `<=`) returns a wrong list without an error, because it trusts `<`.

**Recommendation.** Early: comparison, minimum, sort, the counting of a finite total order. No product operation. Ordinals and well-orders: long tail for computation.

## 3. Magmas, monoids, groups

The question of this section is which algorithms use only the binary operation (and its laws). Three representations give three different decision ranges, for the same category:

| Representation | Equality | Order, enumeration | Homomorphism check |
|---|---|---|---|
| finite multiplication table | decidable | immediate | `n²` equations |
| generated inside a decidable structure (permutations, transformations, matrices, residues) | decidable | finite case: closure under generators (Schreier–Sims for permutation groups, Froidure–Pin for semigroups); infinite case: need not end | on the generators' relations |
| presentation by generators and relations | undecidable in general (already for groups and for semigroups) | semi-decidable: coset enumeration ends if the group is finite, and gives no answer if it is infinite | decidable if the *target* has decidable equality: check the relations |

### 3.1 Magmas

**Mathematics.** Set `M`, map `M×M→M`, no laws. Homomorphism `f(xy)=f(x)f(y)`. Free magma on `X`: binary trees with leaves in `X`, evaluation of a tree is the mediator. Limits are set limits with componentwise product. A quotient needs a *congruence* (`x~x', y~y' ⇒ xy~x'y'`); the coequalizer uses the congruence generated by a relation, obtained by closing union-find under left and right multiplication.

| Operation | Implementation | Tier |
|---|---|---|
| Table magma, product, element ↔ index | GAP [`MagmaByMultiplicationTable`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/grptbl.gd#L37), `MultiplicationTable`; invalid tables give an error `[run]` | early |
| Associative? Commutative? Identity? | GAP [`IsAssociative`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/magma.gd#L490), `One`, `IsCommutative` `[run]`; `n³` | early |
| Submagma generated by a finite set | GAP [`Submagma`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/magma.gd#L275), `Magma(gens)` | early (finite) |
| Free magma, equality of terms | GAP [`FreeMagma`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/magma.gd#L779); `(xx)x ≠ x(xx)` `[run]` | early |
| Homomorphism from a set map | GAP `MagmaHomomorphismByFunctionNC` does *not* check; the leaf must check `n²` equations | early |
| Congruence generated by pairs, quotient | GAP [`MagmaCongruenceByGeneratingPairs`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/mgmcong.gd#L127) `[src]` | later |

Sage, SymPy, Oscar, Macaulay2 have no table magma. Sage can iterate `cayley_table()` on finite parents. Sums over the empty family, powers `xⁿ` and "the inverse" do not exist at this level; `xⁿ` for `n≥1` is not even well-defined without associativity.

### 3.2 Semigroups and monoids

**Mathematics.** Associativity gives finite nonempty products independent of bracketing, a unit gives the empty product, so for a monoid `M` and a list `(x_1,…,x_k)` the value `∏x_i ∈ M`. The free monoid on `X` is `X* = ⊔_n Xⁿ` with concatenation, and evaluation `X*→M` is the mediator. `xⁿ` costs `O(log n)` products.

| Operation | Implementation | Decides on | Tier |
|---|---|---|---|
| From a table | GAP [`SemigroupByMultiplicationTable`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/grptbl.gd#L145), [`MonoidByMultiplicationTable`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/grptbl.gd#L171); return `fail` if the law fails `[run]` | finite | early |
| Product of a list, power | every system | all | early |
| Free monoid, words | GAP [`FreeMonoid`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/monoid.gd#L192), [`FreeSemigroup`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/semigrp.gd#L286); Sage [`FreeMonoid`](https://github.com/sagemath/sage/blob/10.9/src/sage/monoids/free_monoid.py#L38) | all | early |
| Enumeration of the free monoid | Sage iterates by length, `unrank` works `[run]`; the formula is the coproduct `⊔Xⁿ` of 1.13 | finite `X` | early, by transport |
| Units `M^×` | search in a finite monoid; else structure-specific | finite | early |
| Product | componentwise; Sage `cartesian_product` | all | early, by transport |
| Submonoid generated, Cayley graph | Sage [`AutomaticSemigroup`](https://github.com/sagemath/sage/blob/10.9/src/sage/monoids/automatic_semigroup.py#L35), GAP `Semigroup(gens)` with `Size` `[run]`; libsemigroups | finite | later |
| Congruence by generating pairs, quotient | GAP [`SemigroupCongruenceByGeneratingPairs`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/semicong.gd#L25) `[run]` | finite | later |
| Finitely presented, rewriting | GAP [`ReducedConfluentRewritingSystem`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/rwssmg.gd#L18) (Knuth–Bendix) `[run]` | need not end; if it ends, equality is decided by normal forms | later |
| Green's relations | GAP [`GreensDClasses`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/semirel.gd#L216) `[run]` | finite | long tail |

**Defects.** GAP: `AsMonoid` on a table magma that is a monoid gave a method error `[run]`, while `AsSemigroup` and `AsGroup` worked. Construct with `MonoidByMultiplicationTable`. Sage: `FreeMonoid.hom` from generator images fails `[run]`; evaluate the word.

### 3.3 Groups: maps, kernels, quotients

**Mathematics.** For `φ: G→H`: `ker φ ⊴ G` with inclusion, `im φ ≤ H` with inclusion, `G/ker φ ≅ im φ`; for `N ⊴ G` the quotient `G/N` with projection and the descent of any `φ` with `N ≤ ker φ`. A map on generators extends to a homomorphism iff it sends the relations to 1. The cokernel of `φ` is `H/⟨⟨im φ⟩⟩` (normal closure), not `H/im φ`.

| Operation | GAP | Sage | SymPy | Oscar |
|---|---|---|---|---|
| Homomorphism from generator images | [`GroupHomomorphismByImages`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/ghom.gd#L41): `fail` if inconsistent `[run]` | `G.hom(images)`: `ValueError` `[run]` | [`homomorphism`](https://github.com/sympy/sympy/blob/b3c62513209a5cee01d08b83d6877fa71794b6e2/sympy/combinatorics/homomorphisms.py#L432): `ValueError` `[run]` | [`hom(G,H,gens,imgs; check=true)`](https://github.com/oscar-system/Oscar.jl/blob/bdfb8c11e6ccfb9c3f558263aac3a5e0f0cc2e5d/src/Groups/homomorphisms.jl#L190) |
| Kernel with inclusion | `Kernel` | `f.kernel()` | `.kernel()` | [`kernel`](https://github.com/oscar-system/Oscar.jl/blob/bdfb8c11e6ccfb9c3f558263aac3a5e0f0cc2e5d/src/Groups/homomorphisms.jl#L513) returns group and embedding |
| Image, one preimage | `Image`, [`PreImagesRepresentative`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/mapping.gd#L98) | `f.image(S)` | `.image()`, `.invert` | `image`, `preimage` |
| Quotient with projection | [`NaturalHomomorphismByNormalSubgroup`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/ghom.gd#L300) `[run]` | [`G.quotient(N)`](https://github.com/sagemath/sage/blob/10.9/src/sage/groups/perm_gps/permgroup.py#L3212): group only | none | [`quo`](https://github.com/oscar-system/Oscar.jl/blob/bdfb8c11e6ccfb9c3f558263aac3a5e0f0cc2e5d/src/Groups/sub.jl#L835) returns group and map |
| Normal closure | [`NormalClosure`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/grp.gd#L3337) | – (not in the permutation group class) | [`normal_closure`](https://github.com/sympy/sympy/blob/b3c62513209a5cee01d08b83d6877fa71794b6e2/sympy/combinatorics/perm_groups.py#L2780) | [`normal_closure`](https://github.com/oscar-system/Oscar.jl/blob/bdfb8c11e6ccfb9c3f558263aac3a5e0f0cc2e5d/src/Groups/GAPGroups.jl#L1429) |

**Where it decides.** Finite permutation groups, finite polycyclic groups, finite abelian groups: total. Matrix groups: finite ones. Finitely presented source and finite target: homomorphism check and kernel (as a finite-index subgroup) are computable `[run]`. **Defects.** `GroupHomomorphismByImagesNC` accepts an inconsistent assignment and returns an object that is not a homomorphism `[run]`; do not use the `NC` variants.

**Recommendation.** Early on finite groups, backend GAP.

### 3.4 Groups: limits and colimits

**Mathematics.** Limits are created on underlying sets. Product with projections; the pullback of `f: G→A ← H :g` is the subgroup `{(x,y): f(x)=g(y)}` of `G×H`; equalizer a subgroup. Coproduct: free product `G*H`, infinite as soon as both factors are nontrivial; pushout: `(G*H)/⟨⟨f(a)g(a)^{-1}⟩⟩`, a presentation whose order and equality are not computable in general. In *abelian* groups the finite coproduct is the direct sum and every finite colimit of finitely generated abelian groups is computable (Smith form, 5.5); the reflection is `G ↦ G/[G,G]`.

| Operation | Implementation |
|---|---|
| Product with injections, projections | GAP [`DirectProduct`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/gprd.gd#L85), `Embedding`, `Projection` `[run]`; Oscar [`direct_product(…; morphisms=true)`](https://github.com/oscar-system/Oscar.jl/blob/bdfb8c11e6ccfb9c3f558263aac3a5e0f0cc2e5d/src/Groups/directproducts.jl#L46); Sage [`direct_product(maps=True)`](https://github.com/sagemath/sage/blob/10.9/src/sage/groups/perm_gps/permgroup.py#L2740) |
| Pairing `T→G×H` | none as a function; build from generator images `[run]` |
| Pullback | GAP [`SubdirectProduct(G,H,f,g)`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/gprd.gd#L108), with projections; `[run]` correct (`S₄×_{C₂}S₄` has order 288). It requires `f` and `g` to have the same image: `[run]` the pair `C₂→S₃`, `id: S₃` is refused with an error. Restrict both maps to `f⁻¹(im g)`, `g⁻¹(im f)` first |
| Equalizer | none; the subgroup generated by a search, or pullback along the diagonal |
| Free group | GAP `FreeGroup`, Sage `FreeGroup`, SymPy `free_group` |
| Free product, pushout | GAP [`FreeProduct`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/gprd.gd#L480) with embeddings, then a quotient by relations |

**Defects (non-termination).** `[run]` GAP `Size(FreeProduct(CyclicGroup(2),CyclicGroup(3)))` and SymPy `FpGroup(F,[a²,b³]).order()` did not return in 40 s and 15 s: coset enumeration on an infinite group never ends. A leaf must not offer `cardinality` on presentations without a resource bound and an "undecided" answer.

**Recommendation.** Early: product, pullback, equalizer for finite groups; abelianization. Later: pushouts and free products as presentations with maps only.

### 3.5 Further group algorithms

| Operation | Function | Domain | Tier |
|---|---|---|---|
| Order, membership, enumeration with rank | GAP `Size`, `in`, `Enumerator` + `Position` `[run]`; [`StabChain`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/stbc.gd#L22) | permutation groups | early |
| Word for an element in given generators | GAP [`Factorization`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/grp.gd#L3747) `[run]` (**needs choice** of generators; not unique) | finite | later |
| Cosets, orbits, stabilizers | GAP `RightCosets`, `Orbit`, `Stabilizer` | finite | early |
| Center, derived subgroup, conjugacy classes | GAP `[run]` | finite | later |
| All homomorphisms `Hom(G,H)` | GAP `AllHomomorphisms` (10 for `S₃→S₃` `[run]`) | finite | later |
| Isomorphism test with map | GAP [`IsomorphismGroups`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/morpheus.gd#L474) `[run]`, Sage `is_isomorphic` (boolean), SymPy `group_isomorphism` | finite; exponential worst case | later |
| Coset enumeration | GAP [`CosetTable`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/grp.gd#L2911) | finite index | later, bounded |
| Automorphism group, character table, Sylow, named structure | GAP | finite | long tail |

## 4. Commutative rings

Coefficient domains used below: `ℤ`, `ℚ`, `ℤ/n`, finite fields, number fields; "exact field" means a field with decidable equality.

### 4.1 Rings, elements, ring maps

**Mathematics.** Arithmetic, equality, `n ↦ n·1`, powers, units. A ring map out of `A[x_1,…,x_n]/(f_1,…,f_r)` is a ring map `A→B` with elements `b_i` such that `f_j(b)=0`; this is the universal property of polynomial rings and quotients together, and it is the check a constructor of maps must do.

| Operation | Sage | Oscar / AbstractAlgebra | Macaulay2 | SymPy |
|---|---|---|---|---|
| Base rings | `ZZ`, `QQ`, `Zmod(n)`, `GF(q)` | `ZZ`, `QQ`, `residue_ring` | `ZZ`, `QQ`, `ZZ/p` | `ZZ`, `QQ`, `FF(p)` |
| Polynomial ring | `PolynomialRing(R, names, order=…)` | `polynomial_ring(R, names)` | `R[x,y]` | `R.poly_ring(x,y)` |
| Quotient | [`R.quotient(I)`](https://github.com/sagemath/sage/blob/10.9/src/sage/categories/rings.py#L1155) | [`quo(R, I)`](https://github.com/oscar-system/Oscar.jl/blob/bdfb8c11e6ccfb9c3f558263aac3a5e0f0cc2e5d/src/Rings/MPolyQuo.jl) returns ring and projection | `R/I` | `R/[f]` |
| Map from generator images | `R.hom(images, S)`: checks relations `[run]` | [`hom(R, S, images; check=true)`](https://github.com/oscar-system/Oscar.jl/blob/bdfb8c11e6ccfb9c3f558263aac3a5e0f0cc2e5d/src/Rings/MPolyMap/MPolyQuo.jl#L95): checks relations | `map(S, R, images)`: **unchecked** | none |
| Inverse, unit test | `is_unit`, `inverse_of_unit` | `is_unit`, `inv` | `isUnit` | `invert` |

**Defects.**
- Macaulay2 `map` accepts images that violate the relations. `[run]` For `QQ[x,y,z]/(xy) → QQ[s,t]`, `x↦s, y↦t`, the map is built, `f(x)f(y) = st` and `f(xy) = 0`. [`isWellDefined`](https://github.com/Macaulay2/M2/blob/79ddd0bd62629a2357a9d6184a33ff5b87dfc2ca/M2/Macaulay2/m2/newring.m2#L259) answers `false`; call it always.
- Sage, quotients of `ℤ[t]` by a non-principal ideal: `[run]` in `ℤ[t]/(2,t²)` the elements `2` and `t²` are *not* equal to 0. The reason is in the 10.9 source: comparison uses `I.reduce(x)` as a normal form ([comment there](https://github.com/sagemath/sage/blob/10.9/src/sage/rings/quotient_ring_element.py#L662)), and the [default `reduce`](https://github.com/sagemath/sage/blob/10.9/src/sage/rings/ideal.py#L604) for univariate ideals over a non-field returns its argument. The same ring written with two variables, `ℤ[x,y]/(2,x²)`, gives the right answers `[run]`. Membership `t ∈ (2,t)` in `ℤ[t]` raises `NotImplementedError` `[run]`.
- Inexact coefficients (`RR`, `CC`): equality is not decidable by the representation; exclude them from every operation of this section.

**Recommendation.** Early. Backend Sage (with Singular below it), multivariate implementation also for one variable over `ℤ`.

### 4.2 Univariate polynomials, gcd, factorization

**Mathematics.** Over a field `k[t]` is Euclidean: division with remainder, extended gcd `(d,u,v)` with `ua+vb=d`. Over a unique factorization domain: gcd up to units and factorization `f = u∏p_i^{e_i}`, `u` a unit, `p_i` irreducible. Output must contain the unit.

All systems. Sage `gcd`, `xgcd`, `factor`, `quo_rem`; Oscar `gcd`, [`gcdx`](https://github.com/Nemocas/AbstractAlgebra.jl/blob/b1c3da74555f4936015e3f95e90a20178d6a30e1/src/Poly.jl#L3141), `factor`; SymPy `factor_list`; PARI `factor`, `bezout`. Decides for `ℤ`, `ℚ`, finite fields, number fields, and polynomial rings over them.

**Notes.** `ℤ[t]` is not a Bézout domain: `[run]` Sage `xgcd(t, t+2)` in `ℤ[t]` returns `(2,−1,1)`, a combination that is not the gcd 1. Sage factors `6t²−6` over `ℤ` as `2·3·(t−1)(t+1)` `[run]`; SymPy returns `(6, [(t−1,1),(t+1,1)])` `[run]`, that is, it does not factor the content 6. Same input, two different (both documented) statements: fix the ring in the specification.

**Recommendation.** Early: arithmetic, division over fields, gcd. Factorization early for `ℤ` and `ℚ[t]`, later for several variables.

### 4.3 Ideals: generation, membership, equality

**Mathematics.** `I = (f_1,…,f_r) ⊆ R` with inclusion. *Membership with certificate*: given `f`, decide `f ∈ I` and if so return `(c_i)` with `f = Σc_i f_i`. The certificate is a lift of `f` along the free cover `R^r → I` and can be checked by multiplication in any ring; the decision "not in `I`" has no such short certificate. Equality `I=J` is two inclusions, each a finite list of memberships. The generators are chosen data; the ideal is not.

| Operation | Sage | Oscar | Macaulay2 | Singular | SymPy |
|---|---|---|---|---|---|
| Membership | `f in I` `[run]` | [`ideal_membership`](https://github.com/oscar-system/Oscar.jl/blob/bdfb8c11e6ccfb9c3f558263aac3a5e0f0cc2e5d/src/Rings/mpoly-ideals.jl#L1801) | `f % I == 0` `[run]` | `reduce(f, std(I))` `[run]` | `I.contains(f)` `[run]` |
| Certificate | [`f.lift(I)`](https://github.com/sagemath/sage/blob/10.9/src/sage/rings/polynomial/multi_polynomial_libsingular.pyx#L4665) `[run]` | [`coordinates(f, I)`](https://github.com/oscar-system/Oscar.jl/blob/bdfb8c11e6ccfb9c3f558263aac3a5e0f0cc2e5d/src/Modules/missing_functionality.jl#L16) | `f // gens I` `[run]` | `lift(I, f)` `[run]` | `in_terms_of_generators` |
| Sum, product | `I+J`, `I*J` | same | same | `I+J`, `I*J` | same |
| Equality | `==` (reduced Gröbner bases) `[run]` | `==` (two inclusions) | `==` | via `reduce` | via `contains` |

**Where it decides.** Polynomial rings in finitely many variables over an exact field, over `ℤ`, and over `ℤ/n` (Sage, `[run]`). For `ℤ` itself: gcd.

**Recommendation.** Early, with the certificate as part of the public result.

### 4.4 Gröbner bases — **needs choice** of a monomial order

**Mathematics.** For a global monomial order `<` on `k[x_1,…,x_n]`: the reduced Gröbner basis `G(I,<)` is unique; the normal form `NF: R → R` is `k`-linear, `NF(f)=0 ⇔ f∈I`, and gives a `k`-basis of `R/I` (standard monomials). Over `ℤ` the notion is that of a strong Gröbner basis; it exists, has the membership property, and "reduced" needs a convention for coefficients (sign and residues). Useful data beside `G`: the matrix `T` with `G = F·T`.

| System | Function | Over `ℤ` | Transformation matrix |
|---|---|---|---|
| Sage | [`I.groebner_basis()`](https://github.com/sagemath/sage/blob/10.9/src/sage/rings/polynomial/multi_polynomial_ideal.py#L4159) | strong: `(2x,3y) ↦ {xy, 2x, 3y}` `[run]` | no; `f.lift(I)` per element |
| Oscar | [`groebner_basis(I; ordering)`](https://github.com/oscar-system/Oscar.jl/blob/bdfb8c11e6ccfb9c3f558263aac3a5e0f0cc2e5d/src/Rings/groebner/general.jl#L278) | [yes](https://github.com/oscar-system/Oscar.jl/blob/bdfb8c11e6ccfb9c3f558263aac3a5e0f0cc2e5d/docs/src/CommutativeAlgebra/GroebnerBases/groebner_bases_integers.md) | [`groebner_basis_with_transformation_matrix`](https://github.com/oscar-system/Oscar.jl/blob/bdfb8c11e6ccfb9c3f558263aac3a5e0f0cc2e5d/src/Rings/groebner/transformation-matrix.jl#L134) |
| Macaulay2 | `gens gb I` | strong `[run]` | `getChangeMatrix` with `ChangeMatrix=>true` `[run]` |
| Singular | `std(I)` | `ring z = integer, …` `[run]` | `liftstd(I,T)` `[run]` |
| SymPy | [`groebner(F, *gens, order=…)`](https://github.com/sympy/sympy/blob/b3c62513209a5cee01d08b83d6877fa71794b6e2/sympy/polys/polytools.py#L7954) | **wrong ideal**, see below | no |
| GAP | [`GroebnerBasis`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/groebner.gd#L447) | no | no |

**Defects.**
- SymPy with `domain=ZZ` computes the ideal over `ℚ` and then clears denominators. `[run]` `groebner([2*x, 3*y], x, y, domain=ZZ)` returns `[x, y]`, and `groebner([2*x], x, domain=ZZ).contains(x)` is `True`. As a statement about `ℤ[x]` this is false. The default domain is inferred as `ZZ` from integer coefficients, so the trap is the default.
- SymPy treats extra symbols as generic parameters: `[run]` `groebner([a*x-1, x-a], x)` is `[1]`, true over `ℚ(a)` and false at `a=±1`. Name all generators.
- Floating-point coefficients: `[run]` for the proportional equations `0.1x+0.2y=0.3`, `0.3x+0.6y=0.9` SymPy returns `[1.0]` (unit ideal), Sage `[x+2y−3]`. No answer is reliable.
- Degree of the output and running time are doubly exponential in the worst case. Termination is guaranteed, feasibility is not.
- Default orders differ: Sage and Oscar `degrevlex`, SymPy `lex`. The basis is never comparable across engines unless the order is an input.

**Recommendation.** Early, over exact fields, with the order as an explicit argument. `ℤ` coefficients early only through Sage, Singular or Macaulay2.

### 4.5 Operations on ideals of polynomial rings

| Operation | Precise statement | Functions | Domain | Tier |
|---|---|---|---|---|
| Intersection | `I∩J` (pullback of the inclusions) | Sage [`intersection`](https://github.com/sagemath/sage/blob/10.9/src/sage/rings/polynomial/multi_polynomial_ideal.py#L1543), M2 `intersect`, Singular `intersect`, SymPy `intersect` `[run]`; Oscar `intersect` | field, `ℤ` | early |
| Quotient | `(I:J) = {f : fJ⊆I}` | `quotient` in all `[run]`, Oscar [`quotient`](https://github.com/oscar-system/Oscar.jl/blob/bdfb8c11e6ccfb9c3f558263aac3a5e0f0cc2e5d/src/Rings/mpoly-ideals.jl#L205) | field, `ℤ` | later |
| Saturation | `(I:J^∞)`, and the least exponent | Sage [`saturation`](https://github.com/sagemath/sage/blob/10.9/src/sage/rings/polynomial/multi_polynomial_ideal.py#L2357) returns the pair `[run]`; M2 `saturate`; Oscar `saturation_with_index`; SymPy raises `NotImplementedError` `[run]` | field, `ℤ` | later |
| Elimination | `I ∩ k[subset of variables]` | Sage [`elimination_ideal`](https://github.com/sagemath/sage/blob/10.9/src/sage/rings/polynomial/multi_polynomial_ideal.py#L2174), M2 `eliminate`, Singular `eliminate` `[run]`, Oscar `eliminate` | field | later |
| Kernel of a ring map | `ker(φ: k[x]/I → k[y]/J)`, contraction `φ⁻¹(J')` | Sage [`φ.kernel()`](https://github.com/sagemath/sage/blob/10.9/src/sage/rings/morphism.pyx#L1178), [`φ.inverse_image(J)`](https://github.com/sagemath/sage/blob/10.9/src/sage/rings/morphism.pyx#L888); M2 `ker`, `preimage` `[run]`; Oscar [`kernel`, `preimage`](https://github.com/oscar-system/Oscar.jl/blob/bdfb8c11e6ccfb9c3f558263aac3a5e0f0cc2e5d/src/Rings/MPolyMap/AffineAlgebras.jl#L188) | affine algebras over a field; Sage also `ℤ[x,y]→ℤ[t]` `[run]` | early (it is the limit operation of the category) |
| Dimension, `k`-basis of a finite quotient | Krull dimension; standard monomials | Sage `dimension`, `vector_space_dimension`, `normal_basis` `[run]` | field | later |
| Radical | `√I` | Sage `radical`, M2 `radical`, Singular `radical`, Oscar `radical` | field; Sage refuses `ℤ` with an error `[run]` | later |
| Primary decomposition | `I = ∩Q_i`, associated primes; **not unique** in embedded components | Sage, Singular `primdecGTZ`, M2 `primaryDecomposition` `[run]`; Oscar [`primary_decomposition`](https://github.com/oscar-system/Oscar.jl/blob/bdfb8c11e6ccfb9c3f558263aac3a5e0f0cc2e5d/src/Rings/mpoly-ideals.jl#L904), also over `ℤ` | field (ℤ: Oscar; Sage and M2 1.22 refuse `[run]`) | long tail |
| Syzygies | kernel of `R^r→I` | Sage `syzygy_module`, M2 `syz`, Singular `syz` `[run]` | field, `ℤ` | later, with modules |

The non-uniqueness is visible: for `(x²,xy)` and `(x²y,xy²)` the engines choose embedded components `(y,x²)` and `(x²,y²)`; other choices are equally correct. Test the equation `I = ∩Q_i` and the primes, never the components. Images of ring maps are subalgebras; membership in `im φ` is decidable by elimination over a field, but an image need not be finitely presented over other bases, and equality of subalgebras is not a method of any engine here.

### 4.6 Limits: products, fibre products, equalizers; Chinese remainder

**Mathematics.** Limits of rings are created on sets: componentwise operations on `∏R_i`; the fibre product `{(a,b): f(a)=g(b)}` and the equalizer are subrings. For ideals: the map `R/(I∩J) → R/I ×_{R/(I+J)} R/J` is an isomorphism; if `I+J=R` this is the Chinese remainder theorem, `R/(I∩J) ≅ R/I × R/J`, and the *inverse* needs `u∈I, v∈J, u+v=1`: the general "CRT solution" is a computable section, and for `I+J≠R` a pair `(a,b)` lifts iff `a≡b mod I+J`.

| Operation | Function | Notes |
|---|---|---|
| Product of rings | Sage `cartesian_product([R,S])` `[run]` | componentwise arithmetic; projections as in 1.3; ideals of the product are created but membership fails (`[run]` `AttributeError`) |
| Products of finite-dimensional algebras | Hecke [`direct_product`](https://github.com/thofma/Hecke.jl/blob/5b51e916e01212948182f0ad0066ea30c3c9f230/src/AlgAss/StructureConstantAlgebra.jl#L869) | with maps |
| CRT for integers and `k[t]` | Sage [`crt`](https://github.com/sagemath/sage/blob/10.9/src/sage/arith/misc.py#L3347), [`CRT_basis`](https://github.com/sagemath/sage/blob/10.9/src/sage/arith/misc.py#L3641) `[run]`; PARI `chinese` `[run]`; SymPy `crt`, `solve_congruence` `[run]`; Hecke `crt` for ideals of orders | |
| CRT for ideals | none as a function; from membership of 1 in `I+J` with certificate (4.3) | |
| Fibre product, equalizer of rings | none | equality test componentwise is easy; generators are a subalgebra problem |

**Checked.** Non-coprime congruences: `x≡1 (4), x≡3 (6)` gives `9 mod 12` in Sage, PARI, SymPy `[run]`; `x≡1 (4), x≡2 (6)` gives an error in Sage and `None` in SymPy. **Defect:** SymPy `crt([4,6],[1,2], check=False)` returns `(22,24)`, which solves neither congruence `[run]`.

**Recommendation.** Early: finite products with projections and pairing, by transport from sets; CRT for `ℤ` with both maps. Later: CRT for polynomial ideals, fibre products as subrings with elementwise operations only.

### 4.7 Colimits: tensor products, pushouts, coequalizers

**Mathematics.** In commutative `A`-algebras the coproduct is `B⊗_A C`; for presentations `A[x]/I ⊗_A A[y]/J = A[x,y]/(I,J)` with the two inclusions and mediator "union of the generator images". The coequalizer of `f,g: B→C` is `C/(f(b)−g(b))`; if `b_1,…,b_n` generate `B` as an algebra, the `f(b_i)−g(b_i)` generate the ideal. So finite colimits of finitely presented algebras need *no* Gröbner basis to construct; Gröbner bases are needed to decide equality in the result.

Macaulay2: `R ** S` `[run]`. Oscar: [`tensor_product(A,B)`](https://github.com/oscar-system/Oscar.jl/blob/bdfb8c11e6ccfb9c3f558263aac3a5e0f0cc2e5d/src/Rings/MPolyQuo.jl#L1772) returns the ring and both inclusions. Sage: none as a ring construction (`[run]` `QQ['x'].tensor(QQ['y'])` fails); build the polynomial ring on disjoint variables and the ideal. SymPy: none.

**Recommendation.** Early, as a derived operation on presentations. This is a second place where a universal construction is easy for the object and the decision problem is a separate leaf.

### 4.8 Integer points

**Mathematics.** For a rational polyhedron `P = {x : Ax ≤ b}`: the set `P∩ℤⁿ`, finite if `P` is bounded. For unbounded `P` the points form a finitely generated module over the monoid of integer points of the recession cone: Hilbert basis plus finitely many translates. For a positive definite form `q`: `{x : q(x) ≤ c}` is finite.

| Operation | Functions | Domain |
|---|---|---|
| List `P∩ℤⁿ` | Sage [`integral_points`](https://github.com/sagemath/sage/blob/10.9/src/sage/geometry/polyhedron/base2.py#L389) `[run]`; Oscar [`lattice_points`](https://github.com/oscar-system/Oscar.jl/blob/bdfb8c11e6ccfb9c3f558263aac3a5e0f0cc2e5d/src/PolyhedralGeometry/Polyhedron/properties.jl#L794) (checks boundedness); Macaulay2 `latticePoints` | bounded; Sage raises an error for unbounded input `[run]`, empty answer correct `[run]` |
| Count without listing | Sage [`integral_points_count`](https://github.com/sagemath/sage/blob/10.9/src/sage/geometry/polyhedron/base_QQ.py#L83) via LattE; Normaliz | bounded; optional package; polynomial time for fixed `n` |
| Hilbert basis of a cone | Sage [`Cone.Hilbert_basis`](https://github.com/sagemath/sage/blob/10.9/src/sage/geometry/cone.py#L4388) `[run]`, Normaliz | pointed rational cone |
| Vectors of bounded norm | PARI `qfminim` `[run]`; Hecke [`short_vectors`](https://github.com/thofma/Hecke.jl/blob/5b51e916e01212948182f0ad0066ea30c3c9f230/src/QuadForm/IntegerLattices/ShortVectors.jl#L34); Sage `vectors_by_length` `[run]` | positive definite |
| Ehrhart polynomial | Sage, Normaliz | lattice polytope |

PARI `qfminim` returns one of each pair `±x` and omits 0 (`[run]` 20 vectors counted, 10 listed for `x²+y²≤5`). Sage `vectors_by_length` returns both signs and groups by length.

**Recommendation.** Early: bounded polytope, list, with both the points and the inequalities as the result's defining data. This is a finite subset of `ℤⁿ` by a decidable predicate *with a bound*, the good case of 1.5. Later: quadratic forms, Hilbert bases. Long tail: counting, Ehrhart.

### 4.9 Long tail for rings

Puiseux series, `p`-adic and power series rings (equality undecidable; results are truncations), local orders and standard bases, non-commutative Gröbner bases, integral closure, real algebraic geometry, resolution of singularities. Localization at a prime: later, backend Oscar as already decided in the leaf specifications.

## 5. Modules over a commutative ring

### 5.1 The categories, and which API belongs to which

The engines have one class "free module" and one "finitely generated module" and mix four categories. The forgetful functors go down the table. An operation should be specified in the category with the least data for which it is defined.

| Category | Object | Arrows | Operations that belong here |
|---|---|---|---|
| `BasedMod_R` (data chosen) | `M` with an isomorphism `β: R^n ≅ M` | all linear maps (so the functor to `FreeMod_R` is an equivalence onto free modules of finite rank) or basis-preserving maps (then, for `R≠0`, it is `FinSet`); **the choice must be stated** | coordinates, matrix of a map, enumeration, determinant of an endomorphism as computed, dual basis |
| `GenMod_R` (data chosen) | `M` with a surjection `R^n ↠ M` | linear maps, with or without a chosen lift to the covers | coordinates up to syzygies, spanning, certificates |
| `PresMod_R` (data chosen) | `R^m → R^n → M → 0` | matrices `n×n'` compatible with relations, modulo those with image in the relations | kernel, cokernel, Hom, `⊗`, equality of maps |
| `FreeMod_R`, `FGMod_R` (data exists) | `M` with a property | linear maps | rank, `det(φ)`, trace, characteristic polynomial, `Hom`, `⊗`, dual: basis-independent results of basis-dependent computations |

Functors: forget `β`; `(M,β) ↦ (M, R^n↠M)`; `(R^m→R^n) ↦ coker`; the free functor `FinSet → BasedMod_R`, `X ↦ R^X`. There is no functor from `FreeMod_R` back to based modules with basis-preserving arrows, because an automorphism does not preserve a basis: a choice function on objects exists, naturality does not. With all linear maps as arrows, a choice of basis for each object does give a quasi-inverse equivalence.

What the engines do:
- Sage `ZZ^2` is a based module. `span(gens)` *chooses a new basis* (Hermite form); `[run]` `(ZZ^2).submodule([[2,0],[3,0]]).gens()` is `((1,0),)`: the user's generators are lost. [`submodule_with_basis`](https://github.com/sagemath/sage/blob/10.9/src/sage/modules/free_module.py#L4355) and `span_of_basis` keep them. `==` compares submodules and ignores the basis `[run]`, so two unequal based modules compare equal. `CombinatorialFreeModule(R, X)` is the free functor on a set `X`.
- Sage [`FGP_Module(V,W)`](https://github.com/sagemath/sage/blob/10.9/src/sage/modules/fg_pid/fgp_module.py#L232) is `V/W` with new Smith generators: `[run]` `ℤ²/(2ℤ⊕3ℤ)` has invariants `(6,)` and one generator; the old generators are reached through the projection.
- Oscar separates [`FreeMod`](https://github.com/oscar-system/Oscar.jl/blob/bdfb8c11e6ccfb9c3f558263aac3a5e0f0cc2e5d/src/Modules/UngradedModules/FreeMod.jl) (based) from [`SubquoModule`](https://github.com/oscar-system/Oscar.jl/blob/bdfb8c11e6ccfb9c3f558263aac3a5e0f0cc2e5d/src/Modules/UngradedModules/SubquoModule.jl) (`(im G + im R)/im R`, generators and relations kept); [`presentation`](https://github.com/oscar-system/Oscar.jl/blob/bdfb8c11e6ccfb9c3f558263aac3a5e0f0cc2e5d/src/Modules/UngradedModules/Presentation.jl#L12) and `simplify` are explicit steps with maps. This is the cleanest separation found.
- CAP has [`MatrixCategory(k)`](https://github.com/homalg-project/CAP_project/blob/a6563adbd400912e4ab29ad100403e350639f9f4/LinearAlgebraForCAP/gap/LinearAlgebraForCAP.gd#L26) (objects are natural numbers: based spaces with all linear maps) and [`LeftPresentations(R)`](https://github.com/homalg-project/CAP_project/blob/a6563adbd400912e4ab29ad100403e350639f9f4/ModulePresentationsForCAP/gap/ModulePresentationsForCAP.gd#L35) (`PresMod_R`), and in [`FreydCategoriesForCAP`](https://github.com/homalg-project/CAP_project/blob/a6563adbd400912e4ab29ad100403e350639f9f4/FreydCategoriesForCAP/gap/FreydCategory.gd) the general construction: the presentation category of an additive category.

### 5.2 Matrices and conventions

**Mathematics.** `Hom(R^n, R^m)`; a matrix is the image of a map under the two chosen bases. Composition is a matrix product in one of two orders.

| System | Vectors | `f(e_i)` | Kernel function |
|---|---|---|---|
| Sage | rows | row `i` of `matrix(f)`, `f(v)=vA` `[run]` | `A.kernel()` is the **left** kernel; `A.right_kernel()` `[run]` |
| AbstractAlgebra, Oscar | rows | row `i` | [`kernel(A; side=:left)`](https://github.com/Nemocas/AbstractAlgebra.jl/blob/b1c3da74555f4936015e3f95e90a20178d6a30e1/src/Solve.jl#L716), [`solve(A,b; side=:left)`](https://github.com/Nemocas/AbstractAlgebra.jl/blob/b1c3da74555f4936015e3f95e90a20178d6a30e1/src/Solve.jl#L586) |
| CAP `MatrixCategory`, `LeftPresentations` | rows | row `i` | composition `f` then `g` is `F*G` |
| GAP | rows | row `i` | `NullspaceIntMat` is the left kernel `[run]` |
| Macaulay2 | columns | column `i` | `ker A` is the right kernel `[run]` |
| PARI, SymPy | columns | column | `matker`, `matkerint`, `nullspace` right kernel `[run]` |

**Recommendation.** Early. One convention in the specification and a transpose in each adapter; tests on non-square, non-symmetric matrices.

### 5.3 Normal forms

**Hermite.** Over `ℤ` (a PID with chosen residues): for `A` there is an invertible `U` with `UA = H` in echelon form, pivots positive, entries above a pivot reduced. `H` without zero rows depends only on the row span: it is a canonical basis of the submodule, and so decides equality of submodules. `U` is unique only if `A` has full row rank.

**Smith.** Over a PID there are invertible `U,V` with `UAV = D` diagonal, `d_1 | d_2 | …`; the `d_i` are unique up to units, `U,V` are not. Output needed downstream: `D,U,V` and the inverses `U⁻¹,V⁻¹` (they give the isomorphism `coker A ≅ ⊕R/d_i` and its inverse).

| System | Hermite | Smith | Convention |
|---|---|---|---|
| Sage | [`hermite_form(transformation=True)`](https://github.com/sagemath/sage/blob/10.9/src/sage/matrix/matrix_integer_dense.pyx#L1815) `[run]` | [`smith_form()`](https://github.com/sagemath/sage/blob/10.9/src/sage/matrix/matrix_integer_dense.pyx#L2407) → `(D,U,V)`, `D=UAV` `[run]` | row; `d_1` smallest |
| GAP | [`HermiteNormalFormIntegerMatTransform`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/matint.gd#L123) | [`SmithNormalFormIntegerMatTransforms`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/matint.gd#L176), record with `rowtrans`, `coltrans` `[run]` | row |
| AbstractAlgebra | [`hnf_with_transform`](https://github.com/Nemocas/AbstractAlgebra.jl/blob/b1c3da74555f4936015e3f95e90a20178d6a30e1/src/Matrix.jl#L6073), `UA=H` | [`snf_with_transform`](https://github.com/Nemocas/AbstractAlgebra.jl/blob/b1c3da74555f4936015e3f95e90a20178d6a30e1/src/Matrix.jl#L6372) → `(S,T,U)`, `TAU=S` | row |
| PARI | `mathnf(A,1)` | `matsnf(A,1)` → `[U,V,D]` `[run]` | **column**; `d_1` **largest** |
| Macaulay2 | | `smithNormalForm` → `(D,P,Q)`, `D=PAQ` `[run]` | in the run `D=diag(4,2)`: **not** ascending |
| SymPy | [`hermite_normal_form`](https://github.com/sympy/sympy/blob/b3c62513209a5cee01d08b83d6877fa71794b6e2/sympy/matrices/normalforms.py#L100), no transform | [`smith_normal_decomp`](https://github.com/sympy/sympy/blob/b3c62513209a5cee01d08b83d6877fa71794b6e2/sympy/matrices/normalforms.py#L57) → `(D,U,V)` `[run]` | **column** Hermite |

**Where it decides.** `ℤ`, `k[t]`, other Euclidean domains with implementation. Not a PID: no Smith form exists in general; `[run]` Sage raises `ArithmeticError` for `diag(2,t)` over `ℤ[t]` and `TypeError` over `ℤ/6`. `ℤ/n`: use the Howell form ([AbstractAlgebra](https://github.com/Nemocas/AbstractAlgebra.jl/blob/b1c3da74555f4936015e3f95e90a20178d6a30e1/src/Solve.jl#L85)); Sage computes kernels over `ℤ/6` `[run]` but `rank` raises `NotImplementedError` `[run]`. Dedekind domains: pseudo-Hermite form, Hecke [`pseudo_hnf`](https://github.com/thofma/Hecke.jl/blob/5b51e916e01212948182f0ad0066ea30c3c9f230/src/NumFieldOrd/NfOrd/LinearAlgebra.jl#L479).

**Checked.** SymPy 1.14 against Sage on 400 random integer matrices up to 4×4, rank-deficient ones included: same column spans for the Hermite form and same invariant factors `[run]`. The defects of older SymPy versions on rank-deficient input were not found.

**Recommendation.** Early over `ℤ`, with `U,V`. Test `UAV=D`, `det U, det V = ±1` and divisibility, never `U` or `V`.

### 5.4 Submodules: membership, equality, operations

**Mathematics.** For `N = im(R^r → M)`: membership with certificate (coordinates in the generators), equality, sum, intersection (pullback), index `[M:N]`, saturation.

| Operation | Over `ℤ` (or a PID) | Over `k[x_1,…,x_n]` |
|---|---|---|
| Membership | Sage `v in N`; Hermite form | Oscar `v in N`; Macaulay2 `%`; Singular `reduce`; SymPy `contains` `[run]` |
| Certificate | Sage [`coordinates`](https://github.com/sagemath/sage/blob/10.9/src/sage/modules/free_module.py#L2816), `solve_right(b, extend=False)`; GAP [`SolutionIntMat`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/matint.gd#L444) or `fail` `[run]`; AbstractAlgebra [`can_solve_with_solution`](https://github.com/Nemocas/AbstractAlgebra.jl/blob/b1c3da74555f4936015e3f95e90a20178d6a30e1/src/Solve.jl#L653) | Oscar [`coordinates`](https://github.com/oscar-system/Oscar.jl/blob/bdfb8c11e6ccfb9c3f558263aac3a5e0f0cc2e5d/src/Modules/UngradedModules/ModuleGens.jl#L368); M2 `//`; SymPy `in_terms_of_generators` `[run]` |
| Intersection | Sage [`intersection`](https://github.com/sagemath/sage/blob/10.9/src/sage/modules/free_module.py#L4008) `[run]`, GAP `BaseIntersectionIntMats` `[run]` | Oscar [`intersect`](https://github.com/oscar-system/Oscar.jl/blob/bdfb8c11e6ccfb9c3f558263aac3a5e0f0cc2e5d/src/Modules/UngradedModules/SubquoModule.jl#L1412), M2 `intersect`, SymPy `intersect` `[run]` |
| Index, saturation | Sage `index_in`, `saturation` `[run]` | |

**Defects.**
- Sage, submodules of free modules over `ℚ[x,y]`: `[run, 10.8.17]` `(1,0) ∈ ⟨(x,y),(y,x)⟩` returned `True`, which is false, because any vector with entries in the ring was accepted. The 10.9 source has a [membership test by Gröbner bases](https://github.com/sagemath/sage/blob/10.9/src/sage/modules/submodule.py#L132) for multivariate polynomial rings and their quotients (not executed here). For other rings, for example `ℤ[t]`, the 10.9 code states that it [falls back to no check](https://github.com/sagemath/sage/blob/10.9/src/sage/modules/submodule.py#L290), so it still answers `True` for every vector. Same symptom `[run, 10.8.17]`: `1 ∈ 2·(ℤ/4)` is `True`. Pin the version and guard the ring.
- Sage, quotients of free modules over polynomial rings: `[run, 10.8.17]` in `ℚ[x,y]²/⟨(x,y),(y,x)⟩` the class of `(x,y)` is *not* equal to 0. The 10.9 file [`quotient_module.py`](https://github.com/sagemath/sage/blob/10.9/src/sage/modules/quotient_module.py#L34) still defines no comparison of classes. Submodule equality there compares generator lists: the same generators in another order give `False` `[run, 10.8.17]`.
- Sage `A.solve_right(b)` over `ℤ` silently answers over `ℚ` (`(−1, 3/4)` `[run]`); `extend=False` gives the integral question and an error if there is no solution `[run]`.
- Sage `matrix(ℚ[x,y], [[x],[y]]).kernel()` raises `ArithmeticError` `[run, 10.8.17]`; use syzygies.
- GAP: no basis for a submodule of `ℤⁿ` given by generators, and no kernel of a hom of `ℤ`-modules (method errors `[run]`). Its integer matrix functions work; its module objects over `ℤ` do not.

**Recommendation.** Early over `ℤ` and over fields. Over polynomial rings later, through Singular (as Sage Extensions does) or Oscar, not through Sage's module classes.

### 5.5 Finitely generated modules, kernels, cokernels, quotients

**Mathematics.** `coker(R^m→R^n)`; a map of presentations `(A)→(B)` is a matrix `F` with `rows(A)·F ⊆ rowspan(B)`, and `F=F'` iff `rows(F−F') ⊆ rowspan(B)`. Kernel, cokernel and hence all finite limits and colimits exist if `R` is coherent, and are computable if one can solve linear systems and compute syzygies over `R`. Over a PID the structure theorem gives `M ≅ R^r ⊕ ⊕R/d_i` *with an isomorphism*; `r` and `(d_i)` classify, the decomposition is a choice.

| Operation | CAP `LeftPresentations` `[run]` over `ℤ` | Oscar | AbstractAlgebra / Hecke | Sage |
|---|---|---|---|---|
| Object from presentation | [`AsLeftPresentation(A)`](https://github.com/homalg-project/CAP_project/blob/a6563adbd400912e4ab29ad100403e350639f9f4/ModulePresentationsForCAP/gap/ModulePresentationObject.gd#L47) | [`cokernel(A)`](https://github.com/oscar-system/Oscar.jl/blob/bdfb8c11e6ccfb9c3f558263aac3a5e0f0cc2e5d/src/Modules/UngradedModules/SubquoModule.jl#L701) | [`quo(F,N)`](https://github.com/Nemocas/AbstractAlgebra.jl/blob/b1c3da74555f4936015e3f95e90a20178d6a30e1/src/QuotientModule.jl#L20) returns module and map; Hecke `abelian_group(A)` | `V/W`, [over `ℤ` only](https://github.com/sagemath/sage/blob/10.9/src/sage/modules/fg_pid/fgp_module.py#L10) |
| Map from images, checked | `PresentationMorphism`, `IsWellDefined` is `false` for `1: ℤ/2→ℤ/4` | `hom(M,N,images; check)`, [`is_welldefined`](https://github.com/oscar-system/Oscar.jl/blob/bdfb8c11e6ccfb9c3f558263aac3a5e0f0cc2e5d/src/Modules/UngradedModules/SubQuoHom.jl#L305) | [`module_homomorphism(M,N,A; check=true)`](https://github.com/Nemocas/AbstractAlgebra.jl/blob/b1c3da74555f4936015e3f95e90a20178d6a30e1/src/ModuleHomomorphism.jl#L257) | [`M.hom(images)`](https://github.com/sagemath/sage/blob/10.9/src/sage/modules/fg_pid/fgp_module.py#L1453): `ValueError` `[run]` |
| Equality of maps | modulo relations | `==` | `==` | `==` |
| Kernel with inclusion | `KernelEmbedding`, `KernelLift` | [`kernel`](https://github.com/oscar-system/Oscar.jl/blob/bdfb8c11e6ccfb9c3f558263aac3a5e0f0cc2e5d/src/Modules/UngradedModules/SubQuoHom.jl#L759) | [`kernel`](https://github.com/Nemocas/AbstractAlgebra.jl/blob/b1c3da74555f4936015e3f95e90a20178d6a30e1/src/ModuleHomomorphism.jl#L75); Hecke [`kernel`](https://github.com/thofma/Hecke.jl/blob/5b51e916e01212948182f0ad0066ea30c3c9f230/src/GrpAb/Map.jl#L322) | [`kernel`](https://github.com/sagemath/sage/blob/10.9/src/sage/modules/fg_pid/fgp_morphism.py#L298) (object) |
| Cokernel with projection | `CokernelProjection`, `CokernelColift` | `cokernel` | Hecke [`cokernel`](https://github.com/thofma/Hecke.jl/blob/5b51e916e01212948182f0ad0066ea30c3c9f230/src/GrpAb/Map.jl#L381) | quotient |
| Preimage of an element | `Lift` along a map | `preimage` | [`preimage`](https://github.com/Nemocas/AbstractAlgebra.jl/blob/b1c3da74555f4936015e3f95e90a20178d6a30e1/src/ModuleHomomorphism.jl#L132) | [`lift`](https://github.com/sagemath/sage/blob/10.9/src/sage/modules/fg_pid/fgp_morphism.py#L385) |
| Biproduct with maps | `DirectSum`, injections, projections, both mediators | `direct_product(…; task=:both)` | [`direct_sum`](https://github.com/Nemocas/AbstractAlgebra.jl/blob/b1c3da74555f4936015e3f95e90a20178d6a30e1/src/DirectSum.jl#L62) returns module, injections, projections; Hecke `direct_sum`, `direct_product` | [free modules only](https://github.com/sagemath/sage/blob/10.9/src/sage/modules/free_module.py#L2788); none for quotients `[run]` |
| Pullback, pushout | `FiberProduct`, `Pushout` with mediators, derived | none found | none found | none |
| Invariants | from Smith form | `[src]` for `ℤ` through Hecke | [`invariant_factors`](https://github.com/Nemocas/AbstractAlgebra.jl/blob/b1c3da74555f4936015e3f95e90a20178d6a30e1/src/InvariantFactorDecomposition.jl#L42), `snf(M)` returns the isomorphism; Hecke [`snf(G)`](https://github.com/thofma/Hecke.jl/blob/5b51e916e01212948182f0ad0066ea30c3c9f230/src/GrpAb/GrpAbFinGen.jl#L417) | [`invariants`](https://github.com/sagemath/sage/blob/10.9/src/sage/modules/fg_pid/fgp_module.py#L952), `gens_to_smith` |

Macaulay2: `coker`, `ker`, `image`, `prune`, `isWellDefined` `[run]`; `map` is unchecked, as for rings (`1: ℤ/2→ℤ/4` is built, `isWellDefined` is `false` `[run]`).

SymPy `agca` over `ℚ[x,y]`: correct on membership, syzygies, quotients `[run]`; `[run]` `is_surjective` of a map whose matrix is `[[x,0],[0,0]]` raises `ValueError`; over `ℤ[x]` every such operation raises `NotImplementedError`.

AbstractAlgebra `is_isomorphic` compares invariant factors and returns no isomorphism.

**CAP as evidence for transport.** `FiberProduct` with its projections and mediator is one derived algorithm (equalizer of the maps on the product), written once in [`DerivedMethods.gi`](https://github.com/homalg-project/CAP_project/blob/a6563adbd400912e4ab29ad100403e350639f9f4/CAP/gap/DerivedMethods.gi#L707). In additive categories the equalizer is itself [derived from the kernel of the difference](https://github.com/homalg-project/CAP_project/blob/a6563adbd400912e4ab29ad100403e350639f9f4/CAP/gap/DerivedMethods.gi#L2283). `FiberProduct` was run in `SkeletalFinSets`, `MatrixCategory(ℚ)` and `LeftPresentations(ℤ)`; none of the three packages needs its own code for it. So the claim "one derivation at the level of categories with products and equalizers serves sets and modules" is already realised in software. What CAP does not have is transport of *non-categorical* algorithms (enumeration, counting) along forgetful functors.

**Recommendation.** Early over `ℤ`: presentations, checked maps, kernel, cokernel, biproduct, pullback, pushout, all with maps; structure theorem with both isomorphisms. Later over `k[x]`. Over a general ring nothing is computable.

### 5.6 Hom, tensor, dual, exterior powers

**Mathematics.** `Hom(R^n,R^m) ≅ R^{nm}`, `R^n⊗R^m ≅ R^{nm}` with the universal bilinear map, `M^∨` with evaluation. For finitely presented modules over a coherent ring `Hom(M,N)` is a kernel between direct sums of copies of `N`, and `M⊗N` a cokernel. A complete result contains the object *and* the translation: element of the module `Hom(M,N)` ↔ map `M→N`.

CAP: `TensorProductOnObjects`, `InternalHomOnObjects`, evaluation and coevaluation; `Hom(ℤ/2,ℤ/4) ≅ ℤ/2`, `ℤ/2⊗ℤ/4 ≅ ℤ/2` `[run]`. Oscar: [`hom(M,N)`](https://github.com/oscar-system/Oscar.jl/blob/bdfb8c11e6ccfb9c3f558263aac3a5e0f0cc2e5d/src/Modules/UngradedModules/Hom_and_ext.jl#L51) with a map to homomorphisms, [`tensor_product(…; task=:map)`](https://github.com/oscar-system/Oscar.jl/blob/bdfb8c11e6ccfb9c3f558263aac3a5e0f0cc2e5d/src/Modules/UngradedModules/Tensor.jl#L120). Hecke: `hom(G,H; task=:map)`, `tensor_product`. Macaulay2: `Hom`, `**` `[run]`. Sage: [`tensor`](https://github.com/sagemath/sage/blob/10.9/src/sage/categories/modules_with_basis.py#L974) for `CombinatorialFreeModule` `[run]`, not for `FreeModule`; `Hom(V,W)` is a parent of maps, not a module with a basis `[run]`. SymPy: none.

**Recommendation.** Early for based free modules (products of index sets: `X ↦ R^X` sends `×` to `⊗`). Later for finitely presented modules. `Tor`, `Ext`, resolutions: long tail for a general specification.

### 5.7 Enumeration of `ℤⁿ` and of other modules — **needs choice**

**Mathematics.** Given a counting of `R` and a basis `β` of `M`: `rank_M(v) = rank_{R^n}(β⁻¹ v)`, `unrank_M(k) = β(unrank_{R^n}(k))`. Ingredients: enumeration of `R`; enumeration of a finite product of enumerated sets (1.13); the coordinate bijection. None is an algorithm about modules. The result depends on `β` and on the counting of `R`, so it is an operation of `BasedMod_R` (or of enumerated sets, after the forgetful functor) and not of `FreeMod_R`. From freeness one gets only the statement "`M` is countable if `R` is".

For a module with generators only, `R^n → M` surjective gives an enumeration *with repetitions*; removing them needs decidable equality in `M`. For finite `M` over `ℤ` use the Smith form: `M ≅ ∏ℤ/d_i`, a finite product.

| System | `ℤⁿ` | `ℚⁿ` | Submodule | Finite quotient |
|---|---|---|---|---|
| GAP | [`EnumeratorByBasis(B)`](https://github.com/gap-system/gap/blob/4947b6e6e59becf7f7cf7662087c7b9938454ab0/lib/basis.gi#L412), `Enumerator(Integers^n)`: both directions `[run]` | same `[run]` | vector spaces: yes `[run]`; over `ℤ`: no `[run]` | |
| Sage | iteration, order by norm, correct `[run]`; no `rank`/`unrank` | iteration **wrong** for `n≥2` (1.13) | iteration through the Hermite basis, correct over `ℤ` `[run]` | [iteration](https://github.com/sagemath/sage/blob/10.9/src/sage/modules/fg_pid/fgp_module.py#L1772) and `cardinality` `[run]` |
| Hecke | | | | [element from index](https://github.com/thofma/Hecke.jl/blob/5b51e916e01212948182f0ad0066ea30c3c9f230/src/GrpAb/Elem.jl#L457), mixed radix in the Smith form |
| Oscar, CAP, Macaulay2, SymPy | none | none | none | none |

**Existing model to follow and what it lacks.** GAP's method shows transport inside one engine, by an object "basis" with `Coefficients` and `LinearCombination`. It is still written *in* the module library. The stronger claim (no module author writes anything about enumeration) requires that the coordinate isomorphism be exposed as an isomorphism of underlying *sets* `U(M) ≅ U(R)^n ≅ U(R)^{Fin(n)}`, with the last step the statement that the forgetful functor preserves products; and the choice between the two routes (`ℤⁿ` as additive monoid or as product ring, then to sets) must give the same set. In Sage the corresponding two routes do not agree: the module route and the Cartesian-product route enumerate `ℚ²` differently, and one of them incompletely `[run]`.

**Recommendation.** Early; the first vertical test. Backend: GAP for the set-level enumerators of `ℤ` and of finite products, with checks `unrank∘rank=id` and an exhaustion check. For GAP's order the exact statement is: the first `(2N+1)^n` elements are `[−N,N]^n` (`[run]` for `n=1,2,3` and several `N`). The exhaustion check is what catches the `ℚ²` defect; a round-trip test on listed elements does not.

### 5.8 Invariants of endomorphisms

Determinant, trace, characteristic polynomial: defined for an endomorphism of a finite free module without a basis, computed with one. All systems. Early for determinant, trace, characteristic polynomial over `ℤ`, `ℚ`, `k[x]`. Rational canonical form (`k[t]`-module structure, Smith form over `k[t]` of `t−A`): later. Jordan form: later, only over a field containing the eigenvalues. LLL (`lll`, `qflll`): later, **a choice** depending on a form.

## 6. Summary table

Tiers: **E** early, **L** later, **T** long tail. "Transport" means: no leaf algorithm of its own; it follows from the row named, by the forgetful functor or by a derivation. A name in parentheses is partial or incorrect in the way described in the section. `–`: not found.

| § | Operation | Sage | GAP / CAP | Julia (Oscar, AA, Hecke, Catlab) | SymPy | Other | Leaf backend | Tier |
|---|---|---|---|---|---|---|---|---|
| 1.1 | Finite sets, maps, composition | `Set`, (`FiniteSetMaps`) | `MapOfFinSets` | Catlab `FinFunction` | `FiniteSet` | M2 `set` | Sage, composition by graphs | E |
| 1.2 | Finite cardinality | `cardinality` | `Size` | `length` | `len` | | Sage | E |
| 1.2 | Infinite cardinals | (`+Infinity`) | (`infinity`) | – | – | | formal side, no leaf | E |
| 1.3 | Finite products + maps | `cartesian_product` | `DirectProduct` | Catlab `product` | (`ProductSet`) | | Sage | E |
| 1.4 | Coproducts + maps | `DisjointUnionEnumeratedSets(keepkey=True)` | `Coproduct` | Catlab `coproduct` | `DisjointUnion` | | Sage | E |
| 1.5 | Subsets, equalizers | `ConditionSet` | `Equalizer`, `SubobjectClassifier` | Catlab `equalizer` | `ConditionSet` | | Sage; CAP as cross-check | E |
| 1.6 | Pullbacks, fibres | – | `FiberProduct` | Catlab `pullback` | – | | Sage Extensions `pullback_construction` | E |
| 1.7 | Images, factorisation | `image` | `ImageEmbedding` | – | `ImageSet` | | Sage | E |
| 1.8 | Coequalizer, generated equivalence | (`DisjointSet`) | `Coequalizer` | Catlab `coequalizer` | – | | Sage Extensions `coequalizer_construction` | E |
| 1.9–10 | Pushouts, finite (co)limits | – | `Pushout`, `Limit`, `Colimit` | Catlab `limit`, `colimit` | – | | transport (1.3–1.8) | E |
| 1.11 | Increasing unions | – | – | – | – | | own code on stages | L |
| 1.11 | General filtered colimits | – | – | – | – | | formal side | T |
| 1.12 | Function and power sets | `FiniteSetMaps`, `Subsets` | `ExponentialOnObjects` | – | `powerset` | | Sage | E |
| 1.13 | rank/unrank of `ℕ, ℤ`, finite products | `rank`, `unrank` (finite products only) | `Enumerator`, `Position` | – | iteration | | GAP | E |
| 1.13 | rank/unrank of `ℚ` | iteration | `Enumerator(Rationals)` | – | iteration | | GAP | E |
| 2.1–2 | Finite posets, monotone maps | (`Poset`), `is_poset_morphism` | `PartialOrderByOrderingFunction` | Oscar `partially_ordered_set` | – | M2 `poset` | Sage with a transitivity check | E |
| 2.3 | Limits of posets | `product` | – | – | – | M2 `product` | transport (1.3–1.6) | E |
| 2.4 | Colimits of posets | `disjoint_union` | – | – | – | | union-find + strong components (Sage graphs) | E |
| 2.5 | Down-sets, meet, join | `order_ideal`, `meet` | – | – | – | M2 | Sage | E |
| 2.5 | Linear extensions, Möbius | `linear_extension`, `moebius_function` | – | `maximal_chains` | – | M2 | Sage | L |
| 2.6 | Finite total orders | `sorted` | `Sort` | `sort` | – | | Sage | E |
| 3.1–2 | Table magmas, semigroups, monoids | – | `…ByMultiplicationTable` | – | – | | GAP | E |
| 3.2 | Free monoid, evaluation, powers | `FreeMonoid` | `FreeMonoid` | – | – | | GAP | E |
| 3.2 | Congruences, generated semigroups | `AutomaticSemigroup` | `SemigroupCongruenceByGeneratingPairs` | – | – | libsemigroups | GAP Semigroups | L |
| 3.2 | Rewriting (Knuth–Bendix) | `rewriting_system` | `ReducedConfluentRewritingSystem` | – | `FpGroup` | | GAP, bounded | L |
| 3.3 | Finite group homs, kernel, image, quotient | `hom`, `kernel`, `quotient` | `GroupHomomorphismByImages`, … | Oscar `hom`, `kernel`, `quo` | `homomorphism` | | GAP | E |
| 3.4 | Product, pullback of finite groups | `direct_product` | `DirectProduct`, `SubdirectProduct` | Oscar `direct_product` | – | | GAP | E |
| 3.4 | Free product, pushout | – | `FreeProduct` | – | – | | GAP, presentation only | L |
| 3.5 | Order on presentations | `order` | `Size` (may not end) | Oscar | `order` (may not end) | | GAP, bounded | L |
| 4.1 | Rings, checked ring maps | `hom` | – | Oscar `hom` | – | M2 (`map`) | Sage | E |
| 4.1 | Quotients `ℤ[t]/I`, `I` not principal | (`quotient`) | – | Oscar `quo` | – | M2 | Sage, multivariate form only | E |
| 4.2 | gcd, factorization | `gcd`, `factor` | `Gcd`, `Factors` | `gcdx`, `factor` | (`factor_list`) | PARI | Sage | E |
| 4.3 | Ideal membership with certificate | `lift` | – | Oscar `coordinates` | `in_terms_of_generators` | Singular `lift`, M2 `//` | Sage (Singular) | E |
| 4.4 | Gröbner basis, exact field | `groebner_basis` | (`GroebnerBasis`) | Oscar | `groebner` | Singular, M2 | Sage (Singular) | E |
| 4.4 | Gröbner basis over `ℤ` | `groebner_basis` | – | Oscar | (`groebner`) **wrong** | Singular, M2 | Sage (Singular) | E |
| 4.5 | Intersection, kernel, contraction | `intersection`, `kernel`, `inverse_image` | – | Oscar | `intersect` | Singular, M2 | Sage (Singular) | E |
| 4.5 | Quotient, saturation, elimination, radical | yes | – | Oscar | (no) | Singular, M2 | Sage (Singular) | L |
| 4.5 | Primary decomposition | field | – | Oscar, also `ℤ` | – | Singular, M2 | Oscar | T |
| 4.6 | Product rings, CRT over `ℤ` | `cartesian_product`, `crt` | `ChineseRem` | Hecke `crt` | `crt` | PARI `chinese` | transport (1.3); Sage | E |
| 4.7 | Tensor product, coequalizer of algebras | – | – | Oscar | – | M2 `**` | presentation arithmetic in Sage | E |
| 4.8 | Lattice points of a polytope | `integral_points` | – | Oscar `lattice_points` | – | M2, Normaliz | Sage | E |
| 4.8 | Short vectors, Hilbert bases | `vectors_by_length`, `Hilbert_basis` | – | Hecke `short_vectors` | – | PARI `qfminim`, Normaliz | PARI, Normaliz | L |
| 5.2–3 | Hermite, Smith with transforms over `ℤ` | `hermite_form`, `smith_form` | `…IntegerMatTransform(s)` | `hnf_with_transform`, `snf_with_transform` | `smith_normal_decomp` | PARI, M2 | Sage | E |
| 5.4 | Submodules of `ℤⁿ`: membership, lift, intersection | yes | `SolutionIntMat`, … | `can_solve_with_solution` | – | M2 | Sage (`extend=False`) | E |
| 5.4 | Submodules over `k[x]` | (**wrong** before 10.9) | – | Oscar | `agca` | Singular, M2 | Singular through Sage Extensions | L |
| 5.5 | F.g. modules over `ℤ`, all finite (co)limits with maps | (`FGP_Module`) | `LeftPresentations` | AA, Hecke, Oscar | – | M2 | Sage Extensions presentations; CAP as cross-check | E |
| 5.6 | Hom, `⊗`, dual, based free | `tensor` | CAP | Oscar, Hecke | – | M2 | transport along `X ↦ R^X` | E |
| 5.6 | Hom, `⊗`, finitely presented | – | CAP | Oscar, Hecke | – | M2 | Sage Extensions / CAP | L |
| 5.7 | Enumeration of `ℤⁿ` | iteration | `EnumeratorByBasis` | – | – | | transport (1.13 + coordinates) | E |
| 5.7 | Enumeration of `ℚⁿ` | (**incomplete**) | `EnumeratorByBasis` | – | – | | transport (1.13 + coordinates) | E |
| 5.8 | det, trace, characteristic polynomial | yes | yes | yes | yes | all | Sage | E |

### 6.1 Defects that a leaf test must catch

| Defect | Test that catches it |
|---|---|
| Sage `(QQ^2).__iter__` never leaves the first axis | exhaustion of a box, not round trips |
| Sage `EnumeratedSets.map` counts a non-injective image wrongly | `[-1,0,1]` under `x²` has 2 elements |
| Sage `DisjointUnionEnumeratedSets` without `keepkey` | `X⊔X` with `X` nonempty |
| Sage `ℤ[t]/(2,t²)`: `2 ≠ 0` | equality in a quotient by a non-principal ideal |
| Sage submodules over non-PIDs accept every vector (10.8 all rings; 10.9 rings without Gröbner support) | a vector outside a full-rank proper submodule |
| Sage `solve_right` over `ℤ` answers in `ℚ` | `2x = 1` |
| Sage `Poset((E,f))` repairs a non-transitive `f` | `1≤2≤3` without `1≤3` |
| SymPy `groebner(domain=ZZ)` works over `ℚ` | `x ∉ (2x)` |
| SymPy `crt(check=False)`, inexact Gröbner bases | verify the result by substitution |
| CAP `UniversalMorphismFromPushout` accepts a non-commuting cocone | cocone violating one generator |
| CAP `FinSet` compares rationals and permutations by identity | `1/2 ∈ {1/2}` |
| Macaulay2 `map` does not check relations | `x ↦ s, y ↦ t` from `k[x,y]/(xy)` |
| GAP `…ByImagesNC` | generator images of different order |
| Coset enumeration on infinite groups does not end | `C₂*C₃` under a time bound |

### 6.2 What was not verified

Julia systems: read, not executed. Sage 10.9: read; the runs are on passagemath 10.8.17. Macaulay2 and Singular runs use older releases than the ones linked. Magma was not consulted: its documentation host was not reachable, and no statement here rests on it. Items marked `[unverified]` in the text: GAP Digraphs; SymPy's internal `DisjointSet`. Normaliz and LattE were not run (the Sage counting function failed here because LattE is not installed). Table entries without a mark in the text that were not run: Sage `rewriting_system` completion, GAP `Sort`, Macaulay2 poset functions beyond the constructor. Backends called "Sage Extensions" and the choice of GAP for tables and groups follow the existing leaf specifications (001, 005, 010 to 013, 025); Sage Extensions was not run.
