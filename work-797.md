# Work 797 — Exact ranked deformation and local-system reflection charter

Status: complete. Date: 2026-09-02.

The campaign contract is frozen in
[exact-ranked-reflection-campaign.md](exact-ranked-reflection-campaign.md).
Its executable charter is
[apoly/exact_ranked_reflection_charter.py](apoly/exact_ranked_reflection_charter.py),
with canonical evidence in
[evidence/exact-ranked-reflection-charter-v1.json](evidence/exact-ranked-reflection-charter-v1.json).

## Optional lenses, exact gates

Theory 53 remains authoritative. The new campaign equips one bounded patch of
the global relation complex with optional real-rank, gap, deformation,
local-system, jump-locus, Fourier, and Hodge observers. Real rank records an
attachment or filtration coordinate; it is not cell dimension.

The generative core is exact attachment:

\[
Bc=b,\qquad b\in\ker B.
\]

Failed two-step coherence is localized by total rank gap rather than erased.
First-order deformations must satisfy `BA+AB=0`, gauge directions are retained
as controls, and phase systems must preserve square-zero before twisted
homology is interpreted.

## Discovery boundary

Twelve targets, twenty adversarial controls, eight optional lenses, and the
Work 797–816 map are preregistered. A cross-lineage theorem is desirable but
not forced: a precise redundancy result is also a successful boundary.
Search produces review requests only, and no historical Work is replayed.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import exact_ranked_reflection_charter as m; print(m.self_check())'
```

Archive SHA-256:
`11d9378ed8c4ae613272c9f6bdbcb6288fc1bc59920468bcf381bb611aceaa60`.
Report digest:
`af7c0bbf108036e18184b786eee5a1036298fa1ab63abc8903162fc3f3fb4c24`.

> **Freeze evidence, not ontology.**
