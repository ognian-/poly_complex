# Work 818 — The free-word carrier strictly refines cellular boundary

Status: complete. Date: 2026-09-02.

[apoly/presentation_residual_core.py](apoly/presentation_residual_core.py)
constructs the exact two-generator, two-relator seed. Canonical evidence is
in [evidence/presentation-residual-core-v1.json](evidence/presentation-residual-core-v1.json).

## First information-loss square

The presentations with relator pairs

\[
(a^2,1),\qquad (a^2,[a,b])
\]

have the same exponent-sum cellular boundary and ordinary rational Betti
vector `(1,1,1)`. Their second attaching words remain distinct under exact
free reduction. Likewise, `b` and `aba^{-1}` have the same exponent vector
but different based words.

The cellular boundary is therefore a projection

\[
\text{based attaching word}\longrightarrow\text{exponent column},
\]

not a complete reconstruction. This gives the campaign a nontrivial fibre
before any sophisticated observer is introduced.

Free-word inequality is not itself promoted to inequivalence of presented
groups: conjugation and other presentation moves remain to be typed.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m presentation_residual_core
```

All 13 checks pass across 1,365 raw words and 485 reduced words. Archive
SHA-256: `2edd7f5c35a4175dbc1166ed78aebed19110a507601a024e8b1fb3f86a21e2a8`.
Report digest:
`e871cc93257fccf452c73e8da204605cc6925ec8a74d6b87812de15709b0db28`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
