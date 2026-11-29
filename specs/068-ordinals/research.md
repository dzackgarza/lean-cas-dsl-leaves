# Ordinals — implementation research

## Version 0

Use the existing formal ordinal arithmetic and comparison declarations for the finite and named order types. For finite operations use exact native integer arithmetic with its finite-ordinal interpretation; for ω and finite Cantor-normal-form expressions use the formal ordinal comparison rather than a Sage Infinity sentinel. Sage ordinal enumerations, Symox's documented ordinal types and symbolic integer/rational arithmetic are distinct possible representations; the prior [Cardinals research](../003-cardinals/research.md) explains why they do not identify ordinals with cardinals. No new general ordinal arithmetic library is selected for this early domain.
