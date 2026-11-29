# cardinals — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** sets-v0/v1, spike/finite-sets F08 and rank/ideal fixture: finite cardinal equality/power, finite comparison and arithmetic induced by actual sets. Depends on Core(Sets)@0/1.

**Selected computation.** Sage ZZ arbitrary-precision values for finite cardinal data, exact product/sum/power. Use the existing finite_cardinal encoding (not a standalone integer type). python-flint fmpz and native Rust bigint can perform the same arithmetic, but would not reduce adapter work in the shared Sage domain.

## Version 1

**Required use and dependencies.** sets.cas, session/cardinalities.cas, spike/enumeration N26, countable polynomial/vector sets and original uncountable-cardinal requirement. Depends on actual CountableSets@0 and Sets@2/3.

**Selected computation.** Carry the formal ℵ₀ and 2^ℵ₀ objects and apply their declared exact cardinal arithmetic/comparisons for the admitted expressions. Sage Infinity is insufficient to distinguish these cardinals. The finite-cardinal inverse is used only after finiteness; no arbitrary infinite-cardinal arithmetic library is assumed.
