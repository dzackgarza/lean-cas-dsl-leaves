# Plan: enumeration, coordinates and ring operations with Sage

## Summary

One new backend for enumerated sets, one new backend for rings and new functions in the module backend. All tests are contract scenarios, run against the started process, and laws that are checked on the functions of the backend.

## Technical context

- Python 3 of Sage in the research image, started through `backends/engine_python.py`; `python3` elsewhere for scripts that need no engine.
- The contract revision of `contract.pin`, checked out in `.cache/contract/<revision>`. Its directory `python/` provides `cas_port` (frames, `serve`) and `cas_value` (forms of values).
- `leaves.json` in the manifest format of the contract.

## Rules of CONTRIBUTING.md

| Rule | How it is met |
| --- | --- |
| Leaves are separate | The three backends do not import each other. A helper in `backends/` contains no mathematics. |
| Only declared operations | Each registration names a request of the contract export. |
| Handlers and registrations agree | A handler is added in the same task as its registration. |
| No reference to a consumer | Texts and code speak of a client and its request. |
| Values only in contract form | `cas_value` writes every reply. |

## Structure of `backends/sage_sets.py`

```python
class Enumerated:
    size: int | None                     # None when there are infinitely many elements
    def nth(self, position): ...         # the element at the position, 0 <= position < size
    def index_of(self, element): ...     # its position
    def read(self, form): ...            # wire form to element; refuses what is outside the set
    def write(self, element): ...        # element to wire form
```

Each object of the contract is a subclass: `Ordinal(n)`, `Integers()`, `Power(factor, n)`, and later the rational numbers and the functions of finite support. `described(form)` turns a described object into such an instance and calls itself for a parameter that is an enumerated set. The two handlers do not distinguish the subclasses.

## Decisions

- **The order is computed, not taken from an iterator.** Iterators of Sage and Python give other orders, and reaching position 10³⁰ by iteration is impossible.
- **Bisection on closed formulas.** The number of tuples in ℕⁿ with sum less than `s` is `C(s+n−1, n)`. The sum of the tuple at a position and each of its components are found by bisection on differences of binomial coefficients in exact integers.
- **One class for all powers.** A power of a power is an instance of the same class.
- **Scenarios are read from the contract.** They are not copied into this repository, so a new contract revision brings its own.

## Files and order

| Task | Files |
| --- | --- |
| T013 | `contract.pin` |
| T001 | `backends/sage_sets.py`, `leaves.json`, `tests/conformance/contract.py`, `tests/conformance/run.py`, `tests/focus.tsv`, `tests/conformance/scenario.py`, `tests/conformance/test_sets_process.py` |
| T002 | `backends/sage_sets.py`, `leaves.json`, `tests/conformance/test_rankings.py` |
| T003 | `backends/sage_sets.py`, `leaves.json`, `tests/conformance/test_rankings.py` |
| T004 | `scripts/check_leaf_rules.py`, `tests/conformance/test_rankings.py`, `README.md`, `docs/releases/v1.7.md` |
| T014 | `contract.pin` |
| T005–T007 | `backends/sage_rings.py`, `backends/sage_modules.py`, `leaves.json`, their tests and the rows for both backends in `tests/focus.tsv` at T005 and T006 |
| T015 | `backends/sage_modules.py`, `leaves.json`, `tests/conformance/test_module_action.py` |
| T008 | `docs/releases/v1.9.md` |
| T011, T012, T032 | `backends/sage_sets.py`, `backends/sage_modules.py`, `contract.pin`, retained-value checks and their tests |
| T009, T010 | `backends/sage_sets.py`, `backends/sage_rings.py` and their tests |
