# Work 534 — Identity-module and 2-type theorem family

Status: complete. Date: 2026-08-31.

Five fixture-scoped theorems are promoted.

1. **IM2-1 — redundant-relator identity module.** For
   `<x,z | A:x,B:x>`, `pi1=Z` and `pi2=Z[z,z^-1] Sigma`; `Sigma` survives
   the Peiffer quotient.
2. **IM2-2 — nested identity transport.** Ordered acyclic collapse preserves
   `Sigma`, all deck translates, basepoint conjugacy, and the orientation
   involution, staged or directly.
3. **IM2-3 — polynomial filler.** Attaching one cell along `p(z) Sigma`
   gives
   \[
   (\pi_1,\pi_2,k)=(\mathbb Z,R/(p),0),\qquad
   H_3(\widetilde X)=\operatorname{ann}_R(p).
   \]
4. **IM2-4 — flat specialization.** If `z` acts by invertible `T`, then
   \[
   (H_3,H_2,H_1,H_0)
   =(\ker p(T),\operatorname{coker}p(T),
     \ker(T-I),\operatorname{coker}(T-I)).
   \]
5. **IM2-5 — attachment-state separation.** Absence of a 3-cell and a
   nullhomotopic 3-cell have the same 2-type but different cover `H3` and
   are not the same typed or topological object.

Eighteen proof obligations are discharged.  The theorem family does not
claim cyclic fold transport, singular local systems, an arbitrary-
presentation identity-module algorithm, or a complete crossed resolution.
Work 535 is authorized to narrow these statements if an attack enters their
hypotheses; it may not broaden them silently.

> **Freeze evidence, not ontology.**
