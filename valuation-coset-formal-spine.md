# Formal spine of the valuation--coset campaign

Status: machine-checked at Work 2255. Date: 2026-09-09.

`EnvLean.ValuationCosetResidual` formalizes the stable finite algebra:

- clipping, excess, injective reconstruction, and scalar path splitting;
- zero-sum projective normalization;
- fan divergence and typed angle defects;
- factorization and relation-loop identities;
- Hénon degree recurrence;
- BGP and Work2 finite counts;
- the \(A_2\) Coxeter involution and braid laws;
- witnessed rank-skip factorization.

The module compiles warning-free against Mathlib and introduces no `sorry`,
`admit`, or axiom.  It intentionally does not formalize Lamy's global
contractibility, CAT(0), hyperbolicity, Nagata wildness, analytic branch
theory, or a global canonical residual.  Those require substantially richer
libraries and remain external or open.

