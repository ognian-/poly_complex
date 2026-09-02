# Work 872 — Spectral and honeycomb satellites stay hypothesis-typed

Status: complete. Date: 2026-09-02.

The executable status firewall is
[apoly/spectral_honeycomb_hypothesis_ledger.py](apoly/spectral_honeycomb_hypothesis_ledger.py),
with canonical evidence in
[evidence/spectral-honeycomb-hypothesis-ledger-v1.json](evidence/spectral-honeycomb-hypothesis-ledger-v1.json).

## Proved substrate

The packet retains three proved inputs with their hypotheses:

- harmonic non-expansive norm iff semistable in the non-expansive
  subcategory;
- termination of the paper's residue modification by strict mass decrease
  and discreteness; and
- Horn/spectral feasibility iff honeycomb nonemptiness.

An exact census of all 3,375 ordered rank-two integer spectral triples in the
bounded box separates trace compatibility from the Horn inequalities.  The
fixture

\[
\alpha=(3,1),\quad\beta=(2,0),\quad\gamma=(4,2)
\]

is feasible, while

\[
\alpha=(4,0),\quad\beta=(3,1),\quad\gamma=(4,4)
\]

has the correct trace but violates a Horn lower bound.  Boundary conservation
alone is not enough.

## Quarantined frontier

The harmonic-path/paired-filtration bijection remains Conjecture 7.10.  No
proved-closure path runs from Horn feasibility to harmonic-path existence or
uniqueness.  Support graphs also need not determine Maurer--Cartan fibres.

The satellite is therefore retained for reflective search and future
low-rank reconstruction, with ten attacks covering missing Horn, area,
valuation, completeness, phase, degeneracy, and Maurer--Cartan data.  It is
not admitted into the theorem spine.

This is the intended long-term investment: keep the promising geometry
available without borrowing conjectural strength.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m spectral_honeycomb_hypothesis_ledger
```

All 15 checks pass. Archive SHA-256:
`94e2d11c94fe0998a93fedf182b672dbcec67d9a4b0e9bd31223cb821f297fb2`.
Report digest:
`aacc3d5175cc1bbee1ec20f21af5a4226e4ab4d905b721c3764cca53a514491a`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
