# Work 965 — the GKZ metric acquires a smooth quotient and exact rank strata

Status: complete. Date: 2026-09-03.

The exact chart is
[apoly/smooth_gkz_rank_strata.py](apoly/smooth_gkz_rank_strata.py), with
frozen evidence in
[evidence/smooth-GKZ-rank-strata-v1.json](evidence/smooth-GKZ-rank-strata-v1.json).

## Interior quotient

The 42 heptagon GKZ feature vectors have affine rank four.  Their difference
matrix has a three-dimensional kernel in the seven-dimensional parameter
space.  Every kernel vector pairs constantly with every feature, so shifting
an exponential-family parameter by that kernel rescales all unnormalized
weights equally and leaves the normalized distribution unchanged.

The positive moment chart therefore factors through a four-dimensional
linear quotient.  Its Jacobian is the GKZ covariance and has rank four
throughout the positive interior.

## Boundary stratification

Five explicit integer directions expose maximizer supports with affine
dimensions—and exact covariance ranks—`0,1,2,3,4`.  Along a ray in any
nonconstant direction, finite exponential weights remain positive and the
interior rank remains four; only the limiting face support loses rank.  This
separates a smooth interior quotient from its stratified compactification.

The same strata affect observer residuals.  Root-degree indicator charts lose
columns when their groups disappear on a boundary face, so their Schur
presentation becomes singular exactly where the quotient/gauge residual is
needed.

This gives the framework a precise smooth/diffeological interface:

\[
\boxed{
\mathbb R^7/\ker(\Delta\mathrm{GKZ})
\longrightarrow\operatorname{relint}(\mathrm{secondary\ polytope}),
}
\]

with a finite stratified extension by face supports.  The linear quotient is
an ordinary smooth chart; calling the compactification a global manifold or
a source categorical Kähler space would require additional gluing and source
data.  Rank and positivity alone do not provide those claims.

> **Freeze evidence, not ontology.**
