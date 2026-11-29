# Fields implementation research

## Native computational implementation

Use native Sage `QQ` and finite-field parents for exact field operations and selected fraction/inverse domains. [sage_presentations.py](../../backends/sage_presentations.py) already constructs distinct field presentations and native comparison/constant maps; its `field` and `comparison_map` functions are the reuse basis. [sage_symbolic.py](../../backends/sage_symbolic.py) supplies existing exact element arithmetic. Retain the selected presentation and actual map rather than identify fields by order. Verify the declared field and division ports, including nonidentity transports.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Exact rational/finite field engines.

### Version 1

Reuse Sage finite-field parent constructions and F.hom for the actual chosen comparison maps; test the prescribed generator image, coefficients and both inverse compositions rather than field cardinality.

### Version 2

Use AA/QQbar for the supported algebraic points of the selected real/complex field, with exact inverse and division and the actual field embeddings. Sage QQbar exact square root of -4 returned 2i in the shared image.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

## Mathematical basis of the API

A unital hom from a field has kernel a proper ideal and therefore zero. The trace/norm of a finite extension are trace/determinant of its multiplication endomorphism; minimal polynomial is the normalized generator of the kernel of evaluation. This follows from K[x] being a PID and the algebraic relation. On F_{p^d}, Frobenius has inverse x↦x^{p^{d−1}} since x^{p^d}=x (Lagrange applied to the nonzero multiplicative group). These operations use the field presentation, not a separate algebraic-number token.
