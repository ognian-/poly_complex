# Work 750 — The relative/Koszul chart double complex

## Result

The open object-per-dimension bigrading from Theory 50 now has a genuine
nonconstant bounded realization.  Take the cellular square with one face,
four oriented edges, and four vertices.  Give its face the ring
`Q[x,y]`; restriction to an edge substitutes `x=0`, `x=1`, `y=0`, or `y=1`,
and restriction to a vertex performs both substitutions.

On every cell use the restricted Koszul complex

\[
K(1,x,y).
\]

Ring substitution carries each Koszul generator to its restricted generator,
so every incidence restriction is a Koszul chain map:

\[
d_K\rho=\rho d_K.
\]

Writing `p` for relative cellular degree, the total differential

\[
\boxed{D=\partial_{\rm rel}+(-1)^p d_K}
\]

satisfies `D^2=0`.  The two degrees remain distinct: relative attachment is
geometric, while exterior degree records algebraic syzygies and fillers.

## Exact probes

The checker uses all nine square cells, all eight exterior basis elements of
three Koszul generators, and six polynomial probes.  Across 432 basis tests it
verifies:

* `partial_rel^2=0`;
* `d_K^2=0`;
* every restriction is a chain map; and
* the signed total differential squares to zero.

The polynomial `x+2y+xy` has four distinct edge restrictions, ruling out an
identity-map toy.  Its relative boundary, chain-map square, and total square
all close exactly.

Because the wall packet contains `1`, `a=e_0` has `d_K a=1`.  On every one of
the nine cells the nontrivial cycle `z=d_K(e_1 wedge e_2)` is filled by
`a wedge z`.  Thus the contraction from Theory 50 is compatible with the new
relative direction on this chart.

## Scope of promotion

This closes the *construction* requested by T50.41 for the explicit square
diagram: the relative boundary is a Koszul chain map and its totalization is
exact.  It does not yet promote naturality for every polygonal secondary
geometry, nonlinear divisor system, or arbitrary sheaf of rings.  Those are
now extensions of a working object rather than a missing definition.

## Reproducibility

```bash
PYTHONPATH="$PWD/apoly" python3 apoly/relative_koszul_chart.py
```

Frozen evidence: [relative-koszul-chart-v1.json](evidence/relative-koszul-chart-v1.json).
It records 24/24 checks and five caught mutations.  Archive SHA-256:
`b45f86faeb7e50cc398a4effb39877c896afb4524f33257ca685a441e1260476`;
report digest:
`22d02ac668bd6b46fde7247f5949d0b1e6c5672a5e79ffeb7ec2ca0a9a731b73`.

## Status

**Promoted on the nonconstant square chart; general secondary-boundary
naturality remains open.**
