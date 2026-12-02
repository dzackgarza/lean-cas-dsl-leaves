# Quotients of Sets — implementation research

## Version 0

Use the native finite-diagram coequalizer and label comparisons described in [Sets](../001-sets/research.md#foundational-finite-construction-calculus). Sage's [Subquotients](https://doc.sagemath.org/html/en/reference/categories/sage/categories/subquotients.html) exposes lift/retract presentations; a chosen lift need not be a canonical section. The selected Sage Extensions coequalizer construction returns the actual quotient cocone and factorizer; CAP and Catlab finite-diagram operations are alternatives requiring explicit label comparisons. Reuse the selected finite-map implementation for all actual squares. The symbolic-set alternatives in Sets research do not eliminate the actual equivalence relation or descent maps.

The [maintained native implementation at 6c2f8f9](https://github.com/dzackgarza/sage-extensions/blob/6c2f8f9e394f6a777594d525731d27e7414f7302/src/sage_extensions/categories/sets/set_categories.py) selects `_finite_set_quotient_by_generated_relation` for finite enumerated endpoints; `_categorical_coequalizer_construction` retains the parallel diagram, quotient projection and factorizer in `SelectedColimitConstruction`. The finite pullback supplies the two actual projections of the kernel pair. Use these same selected operations and finite graph composition for the induced square, retaining the actual cocone even if the underlying projection is identity. The factorizer uses a representative internally only after the cocone equation is admitted; neither the representative nor the host identity of the projection establishes that equation. This avoids both a second quotient algorithm and a projection-keyed provenance registry. In particular no general symbolic quotient decision is needed for the finite domain.

The existing Sage Extensions [finite image and mono factor implementation](https://github.com/dzackgarza/sage-extensions/blob/6c2f8f9e394f6a777594d525731d27e7414f7302/src/sage_extensions/categories/sets/set_categories.py)
exposes f.image(), Sets().Mono and Sets().Epi, and
f.factor_through_or_none(j) / factor_through(j). The selected image is a
represented set with the actual source map; its image point may be
constructed from f(x), and no ordinal ranking is selected by this
construction. The native mono factor uses the selected inverse-on-image
only after the containment condition; its source need not be injective.
For f=(1,1,2,1):Fin(4)→Fin(3), a native Sage probe against the Sage Extensions checkout at dbd1b7af returned
image {1,2} (not an EnumeratedSets object), and for j=(2,1) returned
the actual factor (1,1,0,1), surjective onto the two-point domain.
The factor through (0,1) returned None. Do not add a finite-image
enumeration requirement or conflate None on this proved-noncontainment
path with an undecided predicate on a more general domain.
The raw f.image() is not sufficient as the computational presentation
of this image-factorization contract: native generic factorization
from that image to the supplied mono returned an undecided containment;
the reverse generic factor rejected the unproved injectivity of the
raw inclusion. Likewise the comparison from the coimage into that raw
image had undecided surjectivity and the generic identity factor
through it failed. The selected finite realization is
raw=f.image(), followed by
Sets().condition_set(Y, lambda y: raw.is_parent_of(y)),
using the actual finite ambient and its admitted membership predicate. Its native
inclusion() and f.factor_through(inclusion) give the actual selected
image and corestriction. On the same example this returns a native
ordered subset of Y, and both factors to/from j and their compositions
were verified. The native order is private representation data; no
public ranking or extra choice is required. This uses the already
supplied finite labeled ambient inventory, not a requirement that
a mathematical finite set have a selected enumeration. For a labeled
ambient whose native parent lacks an enumeration, transport through
the supplied finite native inventory and retain its label comparison.

The finite kernel pair has cardinal ten. Use its existing coequalizer
and its factor through the selected corestriction; the bijectivity
proof is equality of fibres and surjectivity, not equality of counts.
With the selected condition-set presentation the actual coimage
comparison was natively injective and surjective. Its admitted native
Mono construction and the identity factor into that mono returned
both inverse equations (checked on the coimage and on the surjective
corestriction). Reuse the native mono factor or inverse-on-image with
the selected endpoints, not a separate inverse algorithm.
Compose the two existing arrow squares for a subquotient map; neither
Sage's Subquotients interface nor the quotient result alone supplies
the middle and ambient maps. This is Sets@1 plus the ordinary finite
arrow calculus, not a second quotient or subquotient engine.
