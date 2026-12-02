# Sets with a selected group action — implementation research

## Version 0

The existing [FiniteGSets](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/group/g_sets.py) directly supplies the selected action, orbit objects, orbit stabilizers and transporters. [g_sets functors](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/functors/g_sets.py) implements trivial action, orbit/fixed functors, free/cofree functors and their adjunctions, with actual maps. Select these existing interfaces backed by native GAP finite group/action algorithms. Direct GAP Orbit, Stabilizer, ActionHomomorphism and Oscar/GAP group actions are genuine alternatives; they do not remove the need for the already implemented adjunction and point-set comparison. SymPy finite permutation actions implement many orbit operations, but converting all selected maps would duplicate the existing path. Reuse the actual formal action declaration rather than the private Python category hierarchy. For cofree action on f:G→X use (g·f)(h)=f(hg); evaluation at e is the counit and a map a:U(Y)→X transposes to y↦(h↦a(hy)), proving the adjunction. The free and orbit/fixed adjunctions follow from their universal maps.

**Native call path.** [group action source](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/group/g_sets.py) provides from_permutation_representation, trivial, from_finite_orbits, action_of(g), point_set(), fixed_points(), orbit_stabilizers(), transporter_witness, orbits_functor(), fixed_points_functor(), orbits_trivial_adjunction() and underlying_cofree_adjunction(). The [free and cofree action source](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/functors/g_sets.py) retains the free points and cofree function values. Use these actual maps and existing GAP group primitives. The [finite action and torsor source](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/groups/test_g_sets_torsor_archive.sage) is a concrete source for this interface. In particular the orbit set is not the action groupoid; retain stabilizer inclusion into G and the actual orbit map rather than deducing stabilizers from cardinalities.

The [GAP group-action interface](https://docs.gap-system.org/doc/ref/chap41.html) takes an actual action on its supplied domain. ActionHomomorphism gives the permutation representation, Orbit and Stabilizer retain the selected orbit and stabilizer subgroup, and RepresentativeAction gives an actual transporter or fail. GAP's convention is right action; to realize a left action use x·g = g⁻¹x with the same selected group and verify the transported multiplication and generator maps. If RepresentativeAction gives g with x·g=y, its inverse is the left-action transporter from x to y. The stabilizer inclusion is into the actual source group, not merely its permutation image; if a computation used the action image, the required subgroup and transporter fibre are pulled back along the actual action homomorphism. SymPy's documented PermutationGroup.orbit, stabilizer and orbit_rep are genuine alternatives on a selected faithful permutation representation; Oscar's GAP-backed group and action maps can retain an already selected Oscar parent. The existing GAP/Sage Extensions path provides the actual group and action data through the orbit/stabilizer continuation and avoids an additional representation change. The pointwise equality of actions and the transporter equation, not a native action label, specify this comparison.

**Restriction and nonfaithful actions.** The actual [restriction functor](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/functors/group_actions.py) is parameterized only by the group morphism and underlying category. Its finite-set branch composes the retained permutation representation with that morphism; its map branch reuses the underlying equivariant arrow. The [historical correction](https://github.com/dzackgarza/research/commit/2c9fd7040363bdcd7e90814d0cd0b84ed5463391) removed an object-specific orbit relation from the restriction functor. Preserve this distinction. The pinned native [g_sets.py](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/group/g_sets.py) uses `PreImage(homomorphism, Stabilizer(Image(homomorphism), position))` in `_named_stabilizer`; the actual subgroup is in the source group. It exposes `transporter_witness` (one element or none), whereas `transporter` requires a torsor. Neither returns the whole general transporter fibre. Bind the existing action evaluation, finite pullback and subgroup inclusion; for a native transporter witness t, the same fibre is obtained by the existing coset tG_x, since gx=y iff t⁻¹g fixes x. No custom orbit or coset search is needed. GAP's image stabilizer alone loses the kernel of a nonfaithful action; using Oscar/GAP or SymPy on the permutation image would require exactly the same actual source homomorphism and preimage, rather than a new action representation. The explicit finite graph pullback also covers an empty fibre, without choosing a representative. The comparison with the selected orbit is induced by gG_x↦gx, well-defined and injective by this equivalence and surjective by definition of the orbit.

**Free/cofree call-site defect.** In [sage-extensions dbd1b7a, g_sets.py](https://github.com/dzackgarza/sage-extensions/blob/dbd1b7af9486211d45f6a5170c2fb7a796b20067/src/sage_extensions/categories/functors/g_sets.py), FreeGSetFunctor._apply_object and CofreeGSetFunctor.__init__ call `finite_ordered_set(G)`. On the installed engine, with `G=Groups.S(3); A=Sets()((0,1))`, `FreeGSetUnderlyingAdjunction(G).left_adjoint()(A)` and `UnderlyingCofreeGSetAdjunction(G)` both fail with “the finite set Symmetric group S_3 has no selected enumeration; supply its ordered points explicitly”. The [order admission](https://github.com/dzackgarza/sage-extensions/blob/dbd1b7af9486211d45f6a5170c2fb7a796b20067/src/sage_extensions/categories/sets/finite_ordered_sets.py) correctly requires a ranking when converting a finite set to an ordered set; fix the callers, not that admission. On the same engine `finite_ordered_set(tuple(G))` has six points. Use this existing explicit private layout, retaining the point/position comparison, to bind the existing product and cofree function operations and their actual components; no public ranking is selected or required. As an alternative implementation of the same representation, GAP [AsList/Enumerator](https://gap-system.github.io/gap/doc/tut/chap7.html), [Cartesian and Tuples](https://docs.gap-system.org/doc/ref/chap21.html) supply the element and tuple inventories. A native Sage/libgap probe gives 12 pairs, 64 functions, and distinguishes the two orders of the two noncommuting transpositions by evaluation at the unit; reversing the private layout preserves the result. SymPy/Oscar permutations alone supply group multiplication but would still require the same indexed-function evaluation and selected action transport. Keep the existing map-returning Sage Extensions functors, repair the two ordering-dependent calls, and execute the actual unit/counit and induced maps on this unenumerated group. The native primitive probe does not establish those repaired adjunctions. The mathematical formula and its proof are in the kernel's [action research](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/research.md#free-and-cofree-action-adjunctions-retain-actual-selected-maps).

Reproduce the two red native calls and the separate primitive/layout evidence (Sage Extensions `dbd1b7af9486211d45f6a5170c2fb7a796b20067`, run with `sage -c` on rack):

```python
from sage.all import libgap
from sage_extensions.all import *
from sage_extensions.categories.functors.g_sets import FreeGSetUnderlyingAdjunction, UnderlyingCofreeGSetAdjunction
from sage_extensions.categories.sets.finite_ordered_sets import finite_ordered_set
G=Groups.S(3); A=Sets()((0,1))
for name, call in [('free',lambda: FreeGSetUnderlyingAdjunction(G).left_adjoint()(A)),('cofree',lambda: UnderlyingCofreeGSetAdjunction(G))]:
    try: call()
    except TypeError as e:
        assert 'no selected enumeration' in str(e)
        print(name, type(e).__name__, str(e))
    else: raise AssertionError(name+' unexpectedly succeeded')
assert len(tuple(finite_ordered_set(tuple(G))))==6
print('explicit private layout: 6')
H=libgap.SymmetricGroup(3); a,b=libgap.eval('(1,2)'),libgap.eval('(2,3)'); e=libgap.One(H)
for L in [list(H.AsList()),list(reversed(list(H.AsList())))]:
    pairs=libgap.Cartesian(L,[0,1]); functions=libgap.Tuples([0,1],6)
    k=tuple(int(h==a*b) for h in L)
    def act(g,f): return tuple(f[L.index(h*g)] for h in L)
    def ev(f): return f[L.index(e)]
    complement=tuple(1-v for v in k)
    fixed=[tuple(map(int,f)) for f in functions if all(act(g,tuple(map(int,f)))==tuple(map(int,f)) for g in L)]
    values=(len(pairs),len(functions),ev(act(a,act(b,k))),ev(act(b,act(a,k))),ev(act(a*b,complement)),ev(act(b*a,complement)),len(fixed))
    assert values==(12,64,1,0,0,1,2),values
    print('pairs, functions, ab, ba, complement ab, complement ba, fixed:',values)
```

Observed output, in original and reversed layout order:

```text
free TypeError the finite set Symmetric group S_3 has no selected enumeration; supply its ordered points explicitly
cofree TypeError the finite set Symmetric group S_3 has no selected enumeration; supply its ordered points explicitly
explicit private layout: 6
pairs, functions, ab, ba, complement ab, complement ba, fixed: (12, 64, 1, 0, 0, 1, 2)
pairs, functions, ab, ba, complement ab, complement ba, fixed: (12, 64, 1, 0, 0, 1, 2)
```
