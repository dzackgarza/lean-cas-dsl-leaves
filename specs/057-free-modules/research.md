# Free-module property category — research

## Version 0

Reuse the selected Sage-family module, basis and exact matrix computations in [Modules](../025-modules-r/research.md) and [IndexedFreeCover](../051-free-cover-indexed/research.md). The category is a mathematical interface, not a separate required engine.

## Mathematical basis of the API

Freeness is existence of a basis isomorphism from a free source, not a choice of basis. The PID structure theorem identifies the actual torsion and free parts; a free module over a domain has no torsion. The stated recognition domain is precisely the admitted finite PID presentations.
