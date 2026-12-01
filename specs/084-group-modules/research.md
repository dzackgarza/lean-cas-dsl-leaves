# Modules with group action — implementation research

## Version 0

Reuse Sage Extensions [group_modules](https://github.com/dzackgarza/sage-extensions/blob/576a2f3f/src/sage_extensions/categories/modules/group_modules/group_modules.py) and [group action functors](https://github.com/dzackgarza/sage-extensions/blob/576a2f3f/src/sage_extensions/categories/functors/group_actions.py), including action_of, module_invariants, module_coinvariants, trivial action, restriction and the actual adjunction maps. Native GAP supplies finite group generators/maps and the selected module presentation computes the exact kernels and quotients. [OSCAR GModule](https://docs.oscar-system.org/stable/Experimental/GModule/intro/) accepts finite group generator automorphisms on abelian groups and finitely presented modules over fields and integers; its [FPModule API](https://docs.oscar-system.org/stable/AbstractAlgebra/module/) returns actual submodule/quotient maps via sub and quo, and Smith comparisons via snf. This is a credible alternative for the integral domain, not just field representations. GAP finite-field representation routines alone do not supply the integral quotient; Macaulay2 and CAP offer module and diagram primitives, but no advantage over the existing selected group-action and scalar-change interface has been established for this domain. Reuse the Sage Extensions action and its ordinary native module diagram machinery; reconsider OSCAR if the actual presented-module map obligations cannot be discharged with the maintained library. No semisimplicity assumption: invariants and coinvariants are different constructions, particularly over nonsemisimple coefficient rings. Equivariance gives the restrictions and descents directly.

**Actual native call path.** [group module source](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/modules/group_modules/group_modules.py) supplies GroupModules construction on an existing module and action, action_of(g), act(g,m), restrict_action(group_morphism), linearization_equivalence(), module_invariants() and module_coinvariants(). The last two are implemented using the actual finite family of action endomorphisms and equalizer/coequalizer; return the inclusion and quotient from those same selected constructions. underlying_module_morphism and validate_equivariance preserve the equivariant map, not just its matrix. Use the actual native trivial-action adjunction (coinvariants_trivial_adjunction) and existing [group-action functors](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/functors/group_actions.py) for the other universal maps. Do not substitute rational representation-theoretic invariants for integral kernels or coinvariant quotients.

**Admission and selected maps.** In the pinned group module source, `validate_action` verifies identity, inverse and relator laws; the constructor invokes it with checking disabled by default. Likewise `validate_equivariance` tests the selected underlying coefficient morphism. Invoke the actual law decisions before accepting arbitrary supplied data; reserve native theorem-derived construction paths for proved lifts. Reuse `RestrictionOfGroupActionFunctor` and the native action functor rather than a new action factory. The same action on an integral module must not be reconstructed on a rational carrier.

The native `_finite_action_endomorphism_family` uses identity and the selected generator maps. For a generating family S, a point fixed by S is fixed by their inverses and products. The submodule N=Σ_s im(ρ(s)−id) is the relation submodule for the whole group: in the quotient qρ(s)=q, hence also qρ(s⁻¹)=q and qρ(gh)=q whenever both identities hold. Thus the generator-family equalizer and coequalizer have exactly the desired universal properties (cf. Brown, *Cohomology of Groups*, II.2). Equivariance sends fixed points to fixed points and each relation to a relation, so the existing module factors uniquely supply the induced maps and the two adjunctions with the trivial action.

The pinned `_InvariantsFunctor._apply_morphism` lifts the image of an actual fixed generator along its inclusion. In contrast `_CoinvariantsFunctor._apply_morphism` takes a source quotient generator label and calls `morphism.domain().module_generator(label)`; this is only valid when that label actually selects a compatible representative of that quotient generator. A normalized quotient need not have the same generator indexing or coordinates as its ambient module. Replace any such label-based reconstruction in the chosen call path by the actual selected quotient lift/descent (or the existing generic coequalizer factor); the map is independent of the representative by equivariance. Native trivial-action fast paths return the underlying coefficient module: retain the actual identity comparison, inclusion and projection rather than manufacture a new quotient or require pointer equality across selected constructions. In particular, the native `_CoinvariantsTrivialAdjunction._counit_component` currently checks object identity; use the selected universal comparison when the public result is a different presentation. Do not add a second invariant/coinvariant engine.

The historical [September constructor repair](https://github.com/dzackgarza/research/commit/358070603096713226b108b21cbd9745f620034e) and [failed integral permutation regression](https://github.com/dzackgarza/research/commit/bc76d278786545e319b212936ceee79d3767a7e5) establish the failure mechanisms, not current native runtime success. The kernel's independent permutation and presented-module examples distinguish actual coefficient ownership, nonsemisimple quotient arithmetic and induced map actions; they are required execution evidence.


**Tensor and coefficient transport.** The maintained
[group_scalar_change.py](https://github.com/dzackgarza/sage-extensions/blob/576a2f3f/src/sage_extensions/categories/functors/group_scalar_change.py)
already implements the pointwise lift: restriction along the group inclusion,
GObjects.transport of the ordinary scalar extension/restriction functor,
then linearization, for both objects and arrows. Its unit and counit lift the
actual underlying adjunction arrows. The corresponding
[native source regression](https://github.com/dzackgarza/sage-extensions/blob/576a2f3f/tests/groups/test_actual_group_algebra_modules.sage)
checks sign/trivial collapse in characteristic two. Reuse this composition
on admitted presentations, including selected source/target comparisons.
Do not infer that extension preserves the equalizer defining invariants.

The maintained ordinary
[module morphism tensor_product_map](https://github.com/dzackgarza/sage-extensions/blob/576a2f3f/src/sage_extensions/categories/modules/module_morphisms/module_morphisms.py)
explicitly accepts selected source and target tensors. Apply it to each
pair of action maps on the same tensor and to equivariant arrows; for
integral presented terms use the existing ordinary tensor quotient and
descent rather than a Kronecker matrix on unrelated generators.
Native Sage [CombinatorialFreeModule tensor_constructor](https://doc.sagemath.org/html/en/reference/combinat/sage/combinat/free_module.html)
also supplies the pure-tensor map in the finite-free case. GAP's
finite-field representation routines alone cannot preserve the integral
sign line or the nonflat comparison; OSCAR's presented module machinery
remains an alternative as above. The existing Sage Extensions selection
already supplies the ordinary tensor maps and group-module transport;
no separate representation tensor or scalar extension algorithm is needed.

For the independent control, the tensor of two sign actions has positive
sign by bilinearity, and the tensor of sign with trivial has negative sign.
The diagonal action is a group homomorphism by functoriality of the
ordinary tensor map, and f⊗h intertwines the two actions by the same
functoriality. Pointwise extension preserves identity and composition,
hence actions and equivariance; naturality of its ordinary unit and
counit gives equivariant components. Over ℤ the fixed line of negation
is zero; over 𝔽₂ the extended negation is identity and its fixed module
is the whole line. The factor from the extension of the old fixed
module to the new one is therefore not surjective. The universal factor
is computed through the existing selected equalizer, not by assuming
flatness or introducing new invariant arithmetic.
