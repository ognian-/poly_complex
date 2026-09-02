# Work 815 — Theory 54 publishes the exact-ranked witness fibration

Status: complete. Date: 2026-09-02.

The campaign synthesis is published as [theory-54.md](theory-54.md), its
58-record status ledger as [theorem-ledger-54.json](theorem-ledger-54.json),
and its operational selector as
[exact-ranked-reflection-atlas.md](exact-ranked-reflection-atlas.md).
[apoly/exact_ranked_reflection_theorem.py](apoly/exact_ranked_reflection_theorem.py)
checks the publication against
[evidence/exact-ranked-reflection-theorem-v1.json](evidence/exact-ranked-reflection-theorem-v1.json).

## Promoted synthesis

Theory 54 does not replace the typed-complex or Theory 53 chart. It places an
optional, loss-aware witness fibre over it: exact real rank and gap packets,
attachment provenance, deformation modulo gauge, exact local systems,
twisted homology, Fourier/Hodge frames, factor presentations, and distinct
coefficient/operator fold residuals.

The most compact common geometry is the degree-`k` attachment:

\[
C_2\xrightarrow{1+z+\cdots+z^{k-1}}C_1
\xrightarrow{z-1}C_0,
\qquad (z-1)(1+\cdots+z^{k-1})=z^k-1.
\]

This joins object-per-dimension exactness, ETP filling, EML branch images,
cyclotomic factorization, twisted-homology jumps, relative/nested folds, and
a qualified metric potential while preserving the losses between them.

The clean-room reflection also supplies the general gap-character law: a
multiplicative rank-gap weight factors out of each total-gap cancellation
packet. This turns Work 799’s exponential/affine contrast into a theorem with
a precise boundary rather than a frozen observation.

Twisted dynamics now has two independent gates. Coefficient descent implies
conjugated operator descent for an existing exact fold, but the converse
fails. The extra internal-sign fold remains a bounded symmetry of one fixture
and does not acquire universal or probabilistic status.

## Formal and evidential surface

[env-lean/EnvLean/ExactRankedReflection.lean](env-lean/EnvLean/ExactRankedReflection.lean)
contains thirty theorems in nine groups. It compiles under Lean 4.33.0 with
warnings as errors and no `sorry`, `axiom`, or `admit`. The formal spine covers
rank/gap laws, weighted packet cancellation, deformation and gauge, Fox and
nested Fox factorization, cyclic divisibility, path holonomy, fold descent,
and safe witness packing. Analytic branches, spectral heuristics, and finite
search results remain outside its claims.

The publication checker pins 61 source artifacts, inherits all 292 passing
checks from Works 797–814, verifies all twenty clean-room attacks, and records
48 closed/scoped statements plus ten explicit reopenings. The core living
documents now route to Theory 54 without rewriting their earlier ontologies.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import exact_ranked_reflection_theorem as m; print(m.self_check())'
```

All 35 publication checks pass. Ledger SHA-256:
`381f789aa71e6869bf74b927bdf3db425cd33fdacb3c36700f17d93bb96aeb36`.
Archive SHA-256:
`7453310ef30e7e88b84fe8050e952152128847fcc8472eb3a857ff1d2933fc8b`.
Report digest:
`41495426b32f7f7ad6dacdd404eb73c0997496d96a5e4f939d20ba83aae2b6a6`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
