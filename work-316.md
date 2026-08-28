# Work 316 — Cycle-Type Branch Attachments

Status: complete. Date: 2026-08-29.

Every permutation `p in S_n` now has an explicit local cellular realization.
For each cycle, cone its oriented boundary polygon.  With one radial edge
`r_i`, one boundary edge `e_i:i->p(i)`, and one triangle `f_i` per sheet,

```text
partial f_i = r_i + e_i - r_p(i).
```

The boundary incidence block is literally `P-I`.  If `c(p)` is the number of
cycles, its rank is `n-c(p)` and the punctured boundary has homology
`(c(p),c(p))`; filling yields `c(p)` disks with homology `(c(p),0,0)`.  The
map to one target disk has total cellular degree `n`, while the ramification
defect is `n-c(p)`.

This handles fixed points, a full cycle, a transposition with inert sheets,
double transpositions, a 3-cycle with an inert sheet, and a mixed `(2,3)`
cycle type.  All 873 permutations through degree six were checked
independently.  In particular, multiple cycles over one branch value stay as
multiple local components; connectedness is not fabricated.

```text
report  Coh_poly/work316-cycle-branch-attachments/v1
digest  67ddfc524a677a853138cd314bcf64fb46c884749a1d48ecc74ae1a6d9f24708
source  83932b15f91412a755322e7fc4ba36e76726c5cf2c93c318a9a007ed55b9f349
```

**Freeze evidence, not ontology.**
