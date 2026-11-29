# Countable sets category interface

Category: `cat.countable_sets`.

Mathematical owner: [lean-categories](https://github.com/dzackgarza/lean-categories). Public typed interface: [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts). [Implementation research](research.md).

## Workload and dependency closure

**@0.** [sets.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/acceptance/sets.cas), [enumeration.cas](https://github.com/dzackgarza/cas-dsl/blob/c07672b/tests/spike/enumeration.cas). Required closure: Countability evidence for named objects and actual cardinal observation; [001-sets](../001-sets/spec.md)@2, [003-cardinals](../003-cardinals/spec.md)@1.

The listed consumer calls and their defining-map continuations determine the supported computational domain. The general mathematical signatures below remain intrinsic; formal constructions or already selected composites require no extra native operation. The later research and parity obligations remain in the main plan.

## Mathematical API

See [API notation and common categorical operations](../README.md#mathematical-api-notation). Each tag introduces the indicated objects, morphisms or functor actions at the stated supported domain, or extends an earlier mathematical signature. Points, structured objects and arrows use their actual selected categories as defined in the shared notation. The declaration column identifies the existing formal interface or the mathematical declaration that must be added.

| Since | Categorical signature and required domain | Formal interface |
| --- | --- | --- |
| @0 | For X∈Ob(Sets) with Countable X, the admitted CountableSets object retains X and its actual countability evidence. Its forget functor to Sets returns X and the actual underlying map. | clf.sets.countable and classifier forget; actual countability hypothesis. |
| @0 | FiniteSets⥤CountableSets and EnumeratedSets⥤CountableSets are the declared source-owned functors on objects and maps; no chosen enumeration follows from Countable X. | fun.sets.finite_to_countable, fun.sets.enumerated_to_countable, whose actions belong to their respective source categories. Countability supplies no chosen enumeration. |
| @0 | Cardinality uses Core(Sets)⥤Disc(Cardinal) on the actual forgotten carrier, returning an object of Cardinals. | meth.cardinality via declared underlying action. |
| @0 | Distinguish the known finite and countably infinite named carriers using their actual cardinal comparison; chosen countable presentations are separate from countability evidence. | sets.cas; spike/enumeration.cas N26. |
| @0 | For the named polynomial and finite-dimensional vector domains use the actual finite/countable cardinal comparison. In particular a zero-dimensional vector module is a singleton and positive-dimensional ℚ-vector space is countably infinite. | spike/enumeration.cas N26; formed.card.* B0. |

## Version 0

Known countable named carriers used in sets.cas and spike/enumeration.cas, with the actual finite or countable cardinal and declared countability. A selected ranking belongs to EnumeratedSets; no arbitrary countable enumeration algorithm is assumed.
