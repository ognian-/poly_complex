# Kähler flow and completeness satellites

Status: active bounded-theorem notebook.  The ambient conjectures and
questions are those frozen in the Work 1554 source contract.  Every result
below is deliberately local to its stated sector.

## 1. A noncommutative Jordan-loop mass flow

Consider the one-vertex one-loop quiver in degree zero on
(E=\mathbb C^2).  Give the loop the nilpotent representation

\[
 T=rE_{12},\qquad r>0,
\]

and use a diagonal Hermitian metric (h=\operatorname{diag}(h_1,h_2)).
Put

\[
 \beta=r^2h_1/h_2>0,
 \qquad z=x+iy,\quad y>0.
\]

The metric adjoint and the source degree-zero curvature are

\[
 T^{*h}=r(h_1/h_2)E_{21},\qquad
 [T^{*h},T]=\beta(E_{22}-E_{11}),
\]

\[
 \boxed{\Omega=\operatorname{diag}(z-\beta,z+\beta).}
 \tag{1}
\]

This is not a simultaneously diagonal representation: for every
(\beta>0), the commutator in (1) is nonzero.  The upper-half-plane guard
(y>0) keeps both eigenvalues away from zero and puts both arguments on one
continuous branch in ((0,\pi)).

The paper's metric flow (h^{-1}\dot h=-\arg(\Omega)) therefore becomes

\[
 (\log h_1)'=-\arg(z-\beta),\qquad
 (\log h_2)'=-\arg(z+\beta),
\]

and hence

\[
 \boxed{\beta'=\beta\bigl(\arg(z+\beta)-\arg(z-\beta)\bigr)<0.}
 \tag{2}
\]

Indeed, (u\mapsto\arg(u+iy)) is strictly decreasing.  The right-hand side
of (2) is smooth on (0\leq\beta\leq\beta(0)), so the positive solution is
forward complete and decreases toward the stationary locus.

The source mass is

\[
 m(\beta)=|z-\beta|+|z+\beta|.
\]

If (g(u)=u/\sqrt{u^2+y^2}), then (g'(u)>0) and

\[
 \frac{dm}{d\beta}=g(x+\beta)-g(x-\beta)>0.
\]

Combining this with (2) proves

\[
 \boxed{\dot m<0\quad\text{for }\beta>0,}
 \tag{3}
\]

with equality exactly at the commuting limit (\beta=0).  On the symmetric
slice (z=iy), the formulas reduce to

\[
 \beta'=-2\beta\arctan(\beta/y),\qquad
 m=2\sqrt{\beta^2+y^2},\qquad
 m'=-\frac{4\beta^2\arctan(\beta/y)}{\sqrt{\beta^2+y^2}}.
\]

Thus all five source obligations for Question 5.18 close on the smallest
noncommutative Jordan-loop block.  This is evidence for the conjectured
flow direction, but it is not a proof for arbitrary matrices, mixed
differentials, branch crossings, or coupled blocks.

### Fold interpretation

The flow decreases the intrinsic non-normality coordinate (\beta).  The
limit forgets the loop commutator, while the relative fold retains
(\beta), its two curvature eigenvalues, and the exact lost mass
(m(\beta)-2|z|).  This is the noncommutative analogue of the metric fold
receipt found in the pure-differential sector, with a different direction:
there the differential size grows while its exponential mass disappears;
here the commutator size itself decays.

> **Freeze evidence, not ontology.**
