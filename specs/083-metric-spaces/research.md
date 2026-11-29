# Metric spaces — implementation research

## Version 0

Sage [MetricSpaces](https://doc.sagemath.org/html/en/reference/categories/sage/categories/metric_spaces.html) documents dist and max-distance CartesianProducts. Use native exact distances and the selected finite maps; evaluate the supplied finite distance table with actual scalar comparisons. Sagebrush, SymPy/Symox, Symplex, Oscar, FLINT/PARI supply alternative exact arithmetic but no distinct required finite metric computation. Existing Sage Extensions metric affine spaces are candidates on their specified Euclidean domains. Approximate distances do not substitute for exact selected values, and the morphism convention is mathematical input, not selected by the CAS.
