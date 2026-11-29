# cardinals — implementation research

The [category specification](spec.md) states the mathematical API. The following decisions use the actual successor acceptance source, historical recovery demands and dependent interfaces. For the earlier comparison of installed engines and API sources, see the [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/engine-survey.md) and [operation-level workload analysis](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md). These are dated research records, not current capability claims. The exact supported domains are the selected ones in the specification.

## Version 0

**Required use and dependencies.** sets-v0/v1, spike/finite-sets F08 and rank/ideal fixture: finite cardinal equality/power, finite comparison and arithmetic induced by actual sets. Depends on Core(Sets)@0/1.

**Selected computation.** Sage ZZ arbitrary-precision values for finite cardinal data, exact product/sum/power. Use the existing finite_cardinal encoding (not a standalone integer type). python-flint fmpz and native Rust bigint can perform the same arithmetic, but would not reduce adapter work in the shared Sage domain.

## Version 1

**Required use and dependencies.** sets.cas, session/cardinalities.cas, spike/enumeration N26, countable polynomial/vector sets and original uncountable-cardinal requirement. Depends on actual CountableSets@0 and Sets@2/3.

**Selected computation.** Carry the formal ℵ₀ and 2^ℵ₀ objects and apply their declared exact cardinal arithmetic/comparisons for the admitted expressions. Sage Infinity is insufficient to distinguish these cardinals. The finite-cardinal inverse is used only after finiteness; no arbitrary infinite-cardinal arithmetic library is assumed.

The named X06–X07 questions are comparisons of actual invariant objects. The standard cardinality theorem for the real line is #ℝ=2^ℵ₀ (Dedekind cuts give an injection into 𝒫(ℚ); ternary sequences of digits 0,2 give the reverse cardinal inequality). The complex plane has the same cardinality since κ²=κ for infinite κ. Removing a countable subset leaves cardinal κ: otherwise the union with a countable set would have cardinal strictly below κ. Powersets use the characteristic-function equivalence. The prime subset of ℕ is countable and infinite by Euclid: if a finite list exhausted primes, a prime divisor of their product plus one would not occur in the list. Thus its cardinal is ℵ₀. Establish the actual Lean named comparisons and use their formal realization; no CAS enumeration or general uncountable-cardinal comparison is required.

## Comparative selection: cardinal versus enumeration

For the required finite cardinal observations the native arbitrary-size integer representations of Sage/passagemath, GAP, Python/SymPy, Sagebrush, Symox, Symplex, Nemo/Julia, FLINT, PARI and Macaulay2 are all plausible arithmetic implementations; converting an already available native size to another package adds no capability. Retain the size supplied by the actual native set, module or group operation and its declared finite-cardinal comparison. The finite sum/product/power uses the existing exact integer arithmetic at that representation. For the named infinite observations, a Sage/GAP Infinity marker, SymPy's infinite set or the [Symox ordinal types](https://github.com/keckj/symox/blob/e8d05c733916713167c14ff5a17cb104ef0ad93a/docs/symbolic-sets.md) are not an unrestricted cardinal arithmetic interface. In particular an ordinal normal form is not an arbitrary cardinal. The selected countability/continuum facts and their comparisons are mathematical declarations at their actual domains, not an additional native arithmetic engine or an invented cardinal calculator. Use the finite observation only on a finite cardinal.
