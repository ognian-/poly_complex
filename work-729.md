# Work 729 — The source–wall Plücker adapter

Status: complete. Date: 2026-09-02.

The previously missing map from source circuits to wall relations is now
explicit—and it is a chain of typed constructions, not an identification.
The executable atlas is
[apoly/source_wall_pluecker_adapter.py](apoly/source_wall_pluecker_adapter.py),
with frozen evidence
[evidence/source-wall-Pluecker-adapter-v1.json](evidence/source-wall-Pluecker-adapter-v1.json).

## Rank-one lifts linearize every Plücker coordinate

Let \(c\) span \(\ker Z^{\mathsf T}\), let \(C\) represent a positive
\(k\)-plane, and let \(u\in\mathbb Q^k\).  For every \(k\)-subset \(I\),

\[
\boxed{
\Delta_I(C+uc^{\mathsf T})
=\det C_I+c_I^{\mathsf T}\operatorname{adj}(C_I)u.}
\tag{729.1}
\]

The formula follows from determinant multilinearity: any term selecting the
rank-one update in two columns has two proportional columns.  A generic
symbolic \(3\times3\) determinant and all thirty Plücker coordinates in the
\(\mathcal A_{5,2,2}\) and \(\mathcal A_{6,3,2}\) fixtures verify it exactly.

Equation (729.1) defines the Plücker tangent map

\[
U\otimes\ker Z^{\mathsf T}
\xrightarrow{D\operatorname{Pl}_C}
\mathbb Q^{\binom nk},
\tag{729.2}
\]

and its affine extension

\[
H_{\mathrm{all}}
=\left[\Delta(C)\mid D\operatorname{Pl}_C(c)\right].
\tag{729.3}
\]

## The adapter chain

The full path is

\[
\boxed{
\begin{array}{c}
\text{ambient source circuit }c\\
\downarrow\\
k\text{ independent lift tangents}\\
\downarrow D\operatorname{Pl}_C\\
\text{Plücker variation space}\\
\downarrow\text{ affine extension}\\
H_{\mathrm{all}}\\
\downarrow\text{ physical-facet selection}\\
H_{\mathrm{phys}}\\
\downarrow\ker(-)^{\mathsf T},\ \bigwedge^{\mathrm{top}}\\
\text{wall Gale object and canonical adjoint}.
\end{array}}
\tag{729.4}
\]

Every arrow matters.  In particular, the map depends on the source point
\(C\) through its adjugate minors and on the positive chamber through the
selection of irredundant facets.

For \(\mathcal A_{5,2,2}\), the physical \(4\times3\) matrix has the
primitive wall relation

\[
(2,1,-1,-2).
\]

For \(\mathcal A_{6,3,2}\), the physical \(4\times4\) matrix is invertible
and has no wall relation at all, despite the surviving length-six source
circuit.

## A small exact sequence of relation types

Write \(J=D\operatorname{Pl}_C(c)\) and \(H=[b\mid J]\), where
\(b=\Delta(C)\).  On both fixtures, \(J\) has rank \(k\), \(H\) has rank
\(k+1\), and

\[
\boxed{
0\longrightarrow\ker H^{\mathsf T}
\longrightarrow\ker J^{\mathsf T}
\xrightarrow{\ q\mapsto q\cdot b\ }
\mathbb Q\longrightarrow0.}
\tag{729.5}
\]

The dimensions are \(7\to8\) for \(\mathcal A_{5,2,2}\) and \(16\to17\)
for \(\mathcal A_{6,3,2}\).  Derivative relations become affine
factorization relations only when they also annihilate the base value.

## Naturality and the fold lesson

A positive source gauge change \(C\mapsto AC\), \(u'\!=Au\), gives

\[
H'\!=\det(A)\,H\,\operatorname{diag}(1,A^{-1}),
\tag{729.6}
\]

while rescaling the kernel generator \(c\mapsto sc\) gives

\[
H'\!=H\,\operatorname{diag}(1,sI_k).
\tag{729.7}
\]

Both right factors are invertible, so every left relation is preserved.
Nontrivial exact controls verify (729.6)–(729.7) in both fixtures.

The fold consequence is sharp: equal target images first create a lift
tangent space; the nonlinear Plücker observer transports that residual into
coordinate variations; only positivity and physical-facet selection then
produce the wall relation object used by the canonical form.  Source
circuit, lift space, redundancy relations, and wall Gale data are now
connected without being collapsed.

## Reproduction

    PYTHONPATH="$PWD/apoly" sage -c \
      'import source_wall_pluecker_adapter as m; print(m.self_check())'

Frozen report digest:

    7c7aae0ffc3179a4cd5ea74a3d99c169afbe438e10a1184cf2ea2aa930bb4eea

> **Freeze evidence, not ontology.**
