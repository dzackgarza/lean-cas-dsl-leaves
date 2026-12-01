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
to rediscover the topology.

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
