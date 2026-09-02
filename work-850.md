# Work 850 — EML branch comparisons form a higher deck complex

Status: complete. Date: 2026-09-02.

[apoly/eml_branch_syzygy.py](apoly/eml_branch_syzygy.py) studies three
declared logarithm occurrences in an affine EML macro. Canonical evidence is
in [evidence/EML-branch-syzygy-v1.json](evidence/EML-branch-syzygy-v1.json).

## Branch differences have an incidence boundary

For `E(x,y)=exp(x)-Log(y)`, a winding `w` shifts the gate output by
`-2 pi i w`. Three occurrences with windings `(w0,w1,w2)` therefore give
pairwise residuals

\[
(r_{01},r_{12},r_{20})
=(w_0-w_1,w_1-w_2,w_2-w_0).
\]

They satisfy the higher relation

\[
\boxed{r_{01}+r_{12}+r_{20}=0.}
\]

All 125 bounded winding panels close. This is literally the incidence
complex of a triangle: EML branch values live at vertices, relative branch
residuals live on edges, and the cycle supplies a syzygy.

## The observer ladder remains strict

Five panels are relatively flat, but only the zero winding is absolutely
flat. The other four are diagonal deck shifts retained by the vertex data
and killed by edge differences. Exponentiating the edge shifts kills all
125 panels, while reductions modulo 2, 3, and 4 each introduce further false
integral zeros.

So the based winding lattice—not phase—is the faithful carrier, and cycle
closure still does not attach an analytic comparison cell. Nonzero logarithm
domains remain mandatory.

The scope is deliberately narrow: this adapter covers declared affine
combinations of logarithm deck shifts. Arbitrary nested EML gates are
nonlinear and require separate branch transport.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m eml_branch_syzygy
```

All 14 checks pass. Archive SHA-256:
`eca9ae3847bde8c478c88ccfc839ae65d774309aaaa72091788234f47d978932`.
Report digest:
`025fdfd167b94eeb6f158b9b8e8a6f4db0ee77e390eb41c36bac24afd1a5b18a`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
