# Work 769 — Associahedral connections and retained holonomy

Status: complete. Date: 2026-09-02.

[apoly/associahedral_smooth_holonomy.py](apoly/associahedral_smooth_holonomy.py)
puts exact discrete connections on square, pentagon, figure-eight, and path
ambiguity carriers. Evidence is frozen in
[evidence/associahedral-smooth-holonomy-v1.json](evidence/associahedral-smooth-holonomy-v1.json).

## A filling is more than endpoint agreement

Vertex potentials define edge transports

\[
T_{uv}=P_vP_u^{-1}.
\]

Their products telescope around all four tested cycle generators, including
the associahedral square and pentagon. These connections are flat, and the
metrics transported from one base metric make all nineteen edges exact
isometries.

Inserting a single invertible defect leaves the same vertices, edges, and
endpoints but produces nonidentity holonomy and a nonzero metric residual in
all four cycles. Endpoint incidence therefore does not certify a coherent
filling. A 2-cell can fill the cycle as a flat transport cell only when its
holonomy vanishes; otherwise it must retain a curvature/residual decoration.

## The information a relative fold must keep

Changing frames sends loop holonomy to a conjugate:

\[
H\longmapsto A_{v_0}HA_{v_0}^{-1}.
\]

All flat and curved panels verify this exactly; trace and determinant remain
unchanged. Hence folding a cycle to its endpoint can preserve the lost
transport information as a conjugacy-class residual. A plain endpoint fold
forgets it.

The carrier topology supplies the number of independent places to look:
square and pentagon have one `H₁` generator, the figure-eight has two, and the
path has none. `H₁` does not determine holonomy; it indexes its independent
cycle probes.

## Weighted associahedral flatness

For six integer parameters and ten coefficients each, exact convolution
checks show

\[
(A_x*C)*C=A_x*(C*C)=A_{x+2},
\qquad A_x(n)=\binom{2n+x}{n}.
\]

Thus the harmonic-Catalan parameter shift from Work 761 gives a concrete flat
weighted connection across a bracketing ambiguity. This is the first direct
join of the weighted chart, associahedral coherence, metric transport, and
relative-fold residuals.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import associahedral_smooth_holonomy as m; print(m.self_check())'
```

All 19 checks pass. Archive SHA-256:
`128ad27241131d748cc2e0e59375e1136c29a249e313edaa15a386dab71d8525`.
Report digest:
`54035cfed9cb452b807549a42691d03a2e8cfa986ab1c976efd55a7b5949ba84`.

> **Freeze evidence, not ontology.**
