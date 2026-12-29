"""Answer meth.cardinality for named sets through Sage's Parent.cardinality().

The method envelope contains the actual receiver and one application of
fun.sets.cardinality with no parameters. Sage's infinity alone does not
prove countability. Only the countable forms below yield aleph0.
"""

import json

from cas_port import method_invocation, serve
from engine_python import require_engine
from wire import aleph0, carrier_object, finite_cardinal, finite_inventory, numeral

engine = require_engine("CAS_SAGE_PYTHON", ("sage.all__sagemath_modules", "sage.all"))

ADAPTER_VERSION = "0.2.0"


def sage_parents():
    """Load the concrete set constructors after engine selection."""
    from sage.rings.cc import CC
    from sage.rings.real_mpfr import RR
    from sage.sets.integer_range import IntegerRange
    from sage.sets.non_negative_integers import NonNegativeIntegers
    from sage.sets.positive_integers import PositiveIntegers
    from sage.sets.primes import Primes
    from sage.version import version

    return version, {
        "obj.sets.fin": lambda n: IntegerRange(0, numeral(n)),
        "obj.finite_sets.fin": lambda n: IntegerRange(0, numeral(n)),
        "obj.sets.naturals": NonNegativeIntegers,
        "obj.sets.positive_naturals": PositiveIntegers,
        "obj.sets.primes": Primes,
        "obj.sets.integers": lambda: engine.ZZ,
        "obj.sets.rationals": lambda: engine.QQ,
        "obj.sets.reals": lambda: RR,
        "obj.sets.complexes": lambda: CC,
    }


SAGE_VERSION, PARENTS = sage_parents()
COUNTABLE = {"obj.sets.fin", "obj.sets.naturals", "obj.sets.positive_naturals",
             "obj.sets.primes", "obj.sets.integers", "obj.sets.rationals", "obj.finite_sets.fin"}


def parent(value):
    """Resolve a wire object to its name and Sage parent."""
    inventory = finite_inventory(value)
    if inventory is not None:
        from sage.sets.finite_enumerated_set import FiniteEnumeratedSet
        return "finiteData", FiniteEnumeratedSet([json.dumps(p, sort_keys=True) for p in inventory])
    ctor, params = carrier_object(value)
    if ctor not in PARENTS:
        raise ValueError("no Sage parent for %s" % ctor)
    return ctor, PARENTS[ctor](*params)


def op_cardinality(args):
    """Compute on the receiver of a single, unparameterized set cardinality."""
    _, applications, receiver = method_invocation(args, "meth.cardinality", "fun.sets.cardinality")
    if len(applications) != 1 or applications[0]["args"]:
        raise ValueError("expected only the parameterless cardinality functor")
    ctor, carrier = parent(receiver)
    if ctor not in COUNTABLE and ctor != "finiteData":
        raise ValueError("Sage cannot distinguish infinite cardinals on %s" % ctor)
    size = carrier.cardinality()
    if size == engine.Infinity:
        if ctor not in COUNTABLE:
            raise ValueError("no countable cardinality for %s" % ctor)
        return aleph0()
    return finite_cardinal(int(size))


serve("sage", SAGE_VERSION, ADAPTER_VERSION, {"meth.cardinality": op_cardinality})
