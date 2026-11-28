# Subobjects Modules R implementation research

## Native computational implementation

Use existing Sage exact kernel/image/submodule and factorization routines on the actual selected module, following [module implementation research](../025-modules-r/research.md). The source matrix/arrow determines the native inclusion and mediator; encode them as part of the result. Existing rank calls in [sage_modules.py](../../backends/sage_modules.py) do not establish these subobject operations. Select the precise native API after checking the declared domains and dependent map outputs.

The existing manifest has no registration whose input form is associated with this category in the published catalogue snapshot. Reuse the native computations identified above; establish the category's own complete interface and registrations.

## Version-specific implementation choices

### Version 0

Existing exact kernel/image operations, retaining inclusions and mediators.
