# Work 858 — Lozenge curvature refines the residual operator

Status: complete. Date: 2026-09-02.

The executable fixture is
[apoly/lozenge_curvature_adapter.py](apoly/lozenge_curvature_adapter.py),
with canonical evidence in
[evidence/lozenge-curvature-adapter-v1.json](evidence/lozenge-curvature-adapter-v1.json).

## Curvature object before residual curvature

Let `A` be odd in a `Z/2`-graded matrix algebra and set

\[
d(a)=[A,a]_s,
\qquad F=A^2.
\]

For every homogeneous matrix unit in the tested `M_{2|2}(Z)` carrier,

\[
\boxed{d^2(a)=[F,a].}
\]

Moreover `dF=[A,A^2]=0`, so the Lozenge Bianchi law is exact on the same
fixture.  This realizes Theory 56's operator `Omega=d^2` as the adjoint
shadow of a richer curvature object `F`.

## Strict central-kernel loss

For

\[
A=\begin{pmatrix}0&1\\2&0\end{pmatrix},
\qquad F=A^2=2I,
\]

the differential is nontrivial and `F` is nonzero, but

\[
d^2=\operatorname{ad}_{2I}=0.
\]

Thus the zero-curvature fixture and the nonzero central-curvature fixture
have the same residual operator.  They do not have the same curvature object
or harmonic state.  The observer ladder is therefore strict:

\[
\boxed{F\;>\;\operatorname{ad}_F=d^2\;>\;\text{scalar shadows}.}
\]

This is a derived exact matrix realization, not a claim that every Theory 56
residual has a canonical Lozenge lift.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m lozenge_curvature_adapter
```

All 13 checks pass across 24 homogeneous basis panels. Archive SHA-256:
`1f6ed4709962d54b285ff75483b9e723208d10fe6bdb052a641139fc55143c2e`.
Report digest:
`13793364c3f345a4926e5b3b27328606e77f19348abcdcf83476804f9d70c0c3`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
