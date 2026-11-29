# Quotients of Sets — implementation research

## Version 0

Use the native finite-diagram coequalizer and label comparisons described in [Sets](../001-sets/research.md#foundational-finite-construction-calculus). Sage's [Subquotients](https://doc.sagemath.org/html/en/reference/categories/sage/categories/subquotients.html) exposes lift/retract presentations; a chosen lift need not be a canonical section. The selected Sage Extensions coequalizer construction returns the actual quotient cocone and factorizer; CAP and Catlab finite-diagram operations are alternatives requiring explicit label comparisons. Reuse the selected finite-map implementation for all actual squares. The symbolic-set alternatives in Sets research do not eliminate the actual equivalence relation or descent maps.
