# Work 319 — Hurwitz–Braid Coherence and the Proof Boundary

Status: complete. Date: 2026-08-29.

The positive Hurwitz action is now executable:

```text
sigma_i(...,A,B,...) = (...,B,B^-1 A B,...).
```

It preserves the written product, local conjugacy multiset, generated group,
sheet orbits, Fox homology, and the Fox chain law.  Twenty-one bounded higher
cells verify inverse cancellation, the braid hexagon, distant commuting
squares, and naturality under simultaneous sheet relabeling.  The braid law
was also exhausted on all 216 triples in `S3`.

Every local cycle has a plain factor/Fourier certificate
`prod_(cycles C)(z^|C|-1)`.  Commuting tuples admit compatible cyclewise
charts; the `S3`, `D4`, and `S4` tuples do not admit a common Fourier basis.
This is a useful exact boundary between local spectrum and global ordered
monodromy.

The Fox fundamental identity is admitted as a group-ring factor trace.  Four
frozen ETP inventories were then compared by exact signature.  None accepts
an ordered based relator with right Fox derivatives: a commutative polynomial
syzygy, a parallel-route `Q`, a Taylor shell, and a cyclic Fourier certificate
all have different boundaries.  No proof cell was invented.  The precise
reopening targets are:

```text
missing/hurwitz-fox-relator-proof-cell/v1
missing/branch-cycle-spectrum-proof-cell/v1
```

```text
report  Coh_poly/work319-hurwitz-braid-coherence/v1
digest  268f6ea525b73d148612bb8936871fe81b6c2b16b368f8b44eaf6e442d678afd
source  07e6d6824a429a1dc24b6f4960ee2929368dc7804e5c059251fe5bac09d98ca6
```

**Freeze evidence, not ontology.**
