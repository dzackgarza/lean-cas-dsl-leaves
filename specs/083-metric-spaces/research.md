# Metric spaces — implementation research

## Version 0

Use the existing finite-set maps and product interface with Sage exact scalar
values (QQ and AA, the latter already selected in [Fields@2](../023-fields/research.md)).
[Sage MetricSpaces](https://doc.sagemath.org/html/en/reference/categories/sage/categories/metric_spaces.html)
requires a supplied parent or element distance/metric implementation; its
CartesianProducts.ParentMethods.dist computes the maximum of component
distances. It does not supply a general finite metric table constructor or
a category of admitted nonexpansive maps merely by adding a category label.
Use the actual finite map as distance data and the native max and comparisons
for the product; use the existing selected set product, restrictions and
pairing rather than a replacement metric parent or private graph runtime.
Bind finite quantification over the actual domain and strict ball predicates
through the existing finite map/subset operations. On the exact finite
domain check all the metric axioms and all nonexpansive inequalities; no
graph distance algorithm (which may replace a supplied table by its
shortest-path closure). The discrete topology theorem supplies the actual
Top@0 result and the underlying map comparison without enumerating balls
to rediscover the topology. Restrict by ordinary set-map precomposition on both inputs; use the selected mono factor for a map with image contained in the subspace. Since its composite with the inclusion is the given nonexpansive map, the induced distance inequality holds automatically. Use exact scalar equality over the same finite pair domain for embedding and the existing set surjectivity predicate for isometry; no separate distance engine or group search is needed. The nonempty native maximum has no empty default: use the selected singleton and zero-distance map for the terminal metric, with the unique set factor from the specified source. Mathlib’s [MetricSpace.isometry_induced](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Topology/MetricSpace/Isometry.html) and Isometry.lipschitzWith establish the induced-distance and map properties. The induced-topology comparison retains the same selected inclusion, not a new labeling.
For finite equalizers and pullbacks reuse the [Sets@1 diagram and mediator
implementation](../001-sets/research.md#foundational-finite-construction-calculus)
and the metric restriction above (on the selected max-product for a pullback).
A set mediator of nonexpansive cone legs is automatically nonexpansive:
the restricted distance equals the distance of its image under the
inclusion; in the pullback it is the maximum of the two component distances,
each bounded by the source distance. This argument covers the empty subset.
Require the cone equations and retain the actual inclusion, projections and
factor. Native Sage's max-product and the existing finite set graph
operations already supply these computations; there is no new metric
limit algorithm to select. The maintained [equalizer tests](https://github.com/dzackgarza/sage-extensions/blob/dbd1b7af9486211d45f6a5170c2fb7a796b20067/tests/sets/test_equalizers_and_coequalizers_of_finite_sets.sage)
and [selected pullback tests](https://github.com/dzackgarza/sage-extensions/blob/dbd1b7af9486211d45f6a5170c2fb7a796b20067/tests/categories/test_selected_pullbacks_and_pushouts.sage)
give the actual native cone and factor calls. A Sage 11.0.beta5 probe
using these calls verified the equalizer image {0,2}, empty equalizer,
the relabeled equalizer factor composite, the four actual pullback pairs and
both mediator projections; AA verified the restricted distance 3 and
max(3,√2)=3. This is native capability evidence, not released DSL
execution. The discriminating kernel acceptance compares the
relabeled restriction with the equalizer by both mediators and evaluates
the pulled-back distance on the actual two points returned by its cone
factor; a cardinality-only result cannot satisfy it.

[Sage AA](https://doc.sagemath.org/html/en/reference/number_fields/sage/rings/qqbar.html)
supports exact real algebraic arithmetic and comparisons. The existing Fields
comparison covers SymPy/Symox algebraic roots, PARI number-field embeddings
and approximation limits: exact selected real embeddings, not floats, are
required. A native QQ/AA representation preserves rational and real
algebraic distances and their selected inclusion. No separate distance
arithmetic engine is needed. Mathlib's
[LipschitzWith](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Topology/MetricSpace/Lipschitz.html)
at constant one supplies the formal nonexpansiveness comparison and
continuity theorem; this is a formal interface, not an executable
arbitrary-real comparison. Sage Extensions'
[Euclidean isometry repair](https://github.com/dzackgarza/sage-extensions/commit/74e216eb29f7c9d74c18e5c21f9fa48f2f82f20a)
checks the actual selected form and affine map; its generator-pair
criterion relies on bilinearity and does not decide an arbitrary metric
table. It is a later Euclidean-domain candidate, not an alternative
implementation of this finite domain. Reuse the ordinary finite
graph/product and exact scalar bindings for @0; establish their actual
typed distance and map calls, not a category-specific kernel dispatch
or reconstruction from topology. Verify the independent finite metric
fixture on the released path before claiming this selection works.
