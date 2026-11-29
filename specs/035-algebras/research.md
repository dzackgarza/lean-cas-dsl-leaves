# Algebras implementation research

## Native computational implementation

Formal algebra placement and its structural action are supplied by lean-categories. For genuinely declared computational obligations reuse native Sage polynomial/quotient/field algebras and the actual coefficient maps in [ring implementation research](../020-rings/research.md), [sage_presentations.py](../../backends/sage_presentations.py) and [sage_symbolic.py](../../backends/sage_symbolic.py). The parameterized base ring and constants morphism are part of the selected input. No engine-specific implementation is needed for a question settled by the registered formal procedure.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

When the required placement is formally settled, no leaf call; for declared computations reuse actual algebra structures.

The [archived comparative engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) supplies the prior engine research; reuse its relevant tested native calls, not its historical category ontology or obsolete implementation status. The version domains in spec.md control this implementation.

### Version 1

Reuse the native polynomial, quotient, tensor and module operations selected in CommutativeRings, Ideals and Modules. Kähler differential presentations use the Jacobian relation map and its actual cokernel. Do not require an independent backend for formal algebra placements.

## Mathematical basis of the API

The free algebra adjunction makes the finite variable family and its evaluated algebra hom interchangeable via the selected maps. A quotient hom factors precisely when it kills the ideal. Tensor of commutative algebras represents pairs of algebra maps with common base; it is not their direct product. The universal derivation and the quotient presentation of differentials follow by imposing Leibniz and the relations: on the polynomial algebra every derivation is determined by its values on variables; descent imposes the relation differentials. See [Stacks 02AT](https://stacks.math.columbia.edu/tag/02AT), FOUNDATIONS §§13,49 and Addendum Free Objects §10.
