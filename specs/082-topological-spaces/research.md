# Topological spaces — implementation research

## Version 0

Reuse Sage Extensions [topological_spaces](https://github.com/dzackgarza/sage-extensions/blob/576a2f3f/src/sage_extensions/categories/topological_spaces.py), which retains finite open-subset data, ContinuousMap and final/coproduct topology, rather than assuming Sage's [TopologicalSpaces category](https://doc.sagemath.org/html/en/reference/categories/sage/categories/topological_spaces.html) implements every space. GAP Digraphs and Catlab relations supply alternative finite Alexandrov presentations; they need the actual topology/label comparison. Native Sage simplicial complexes and homology software address other realizations, not arbitrary finite topology. Continuity is the actual inverse-image condition; the quotient universal property follows directly from the definition. The two adjunctions follow from every map out of a discrete space or into an indiscrete space being continuous.
