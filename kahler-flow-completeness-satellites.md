# Kähler flow and completeness satellites

Status: active bounded-theorem notebook.  The ambient conjectures and
questions are those frozen in the Work 1554 source contract.  Every result
below is deliberately local to its stated sector.

## 1. A noncommutative Jordan-loop mass flow

Consider the one-vertex one-loop quiver in degree zero on
\(E=\mathbb C^2\).  Give the loop the nilpotent representation

\[
 T=rE_{12},\qquad r>0,
\]

and use a diagonal Hermitian metric \(h=\operatorname{diag}(h_1,h_2)\).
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
\(\beta>0\), the commutator in (1) is nonzero.  The upper-half-plane guard
\(y>0\) keeps both eigenvalues away from zero and puts both arguments on one
continuous branch in \((0,\pi)\).

The paper's metric flow \(h^{-1}\dot h=-\arg(\Omega)\) therefore becomes

\[
 (\log h_1)'=-\arg(z-\beta),\qquad
 (\log h_2)'=-\arg(z+\beta),
\]

and hence

\[
 \boxed{\beta'=\beta\bigl(\arg(z+\beta)-\arg(z-\beta)\bigr)<0.}
 \tag{2}
\]

Indeed, \(u\mapsto\arg(u+iy)\) is strictly decreasing.  The right-hand side
of (2) is smooth on \(0\leq\beta\leq\beta(0)\), so the positive solution is
forward complete and decreases toward the stationary locus.

The source mass is

\[
 m(\beta)=|z-\beta|+|z+\beta|.
\]

If \(g(u)=u/\sqrt{u^2+y^2}\), then \(g'(u)>0\) and

\[
 \frac{dm}{d\beta}=g(x+\beta)-g(x-\beta)>0.
\]

Combining this with (2) proves

\[
 \boxed{\dot m<0\quad\text{for }\beta>0,}
 \tag{3}
\]

with equality exactly at the commuting limit \(\beta=0\).  On the symmetric
slice \(z=iy\), the formulas reduce to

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

The flow decreases the intrinsic non-normality coordinate \(\beta\).  The
limit forgets the loop commutator, while the relative fold retains
\(\beta\), its two curvature eigenvalues, and the exact lost mass
\(m(\beta)-2|z|\).  This is the noncommutative analogue of the metric fold
receipt found in the pure-differential sector, with a different direction:
there the differential size grows while its exponential mass disappears;
here the commutator size itself decays.

> **Freeze evidence, not ontology.**

## 2. Split polystable harmonic norms over the original field

Let \(K\) be an arbitrary non-Archimedean field and \(Q\) a finite strongly
connected quiver.  Suppose a metrized representation is given with a
declared block splitting

\[
 E=E^{(1)}\oplus\cdots\oplus E^{(r)},
\]

where every \(E^{(j)}\) is thin (\(E_i^{(j)}=K\) at each vertex), all of its
arrow maps are nonzero, and all blocks have the same stability parameter
\(\theta=0\).  Work 998 constructs directly over \(K\) a harmonic norm
\(\|\cdot\|_j\) on every block, unique up to its common scalar gauge.

Choose one representative in each gauge class and put

\[
 \boxed{
 \|(v_1,\ldots,v_r)\|=\max_j\|v_j\|_j.}
 \tag{4}
\]

This is a non-Archimedean norm over \(K\), not a norm obtained after scalar
extension.  Its reduction and associated graded respect the declared
orthogonal block splitting:

\[
 \operatorname{Core}(E,\|\cdot\|)
 \cong
 \bigoplus_j\operatorname{Core}(E^{(j)},\|\cdot\|_j).
 \tag{5}
\]

Each summand is stable at slope zero.  Equation (5) is therefore polystable,
hence semistable, so (4) is a harmonic norm in the paper's sense.  This gives
the following finite-rank sector theorem.

**Split-polystable theorem.**  Spherical completeness is unnecessary for
every finite direct sum of thin, strongly connected, nonzero-arrow blocks
at \(\theta=0\), provided the block decomposition is defined over \(K\).

All three Question 6.24 obligations close in this sector:

1. coercive strict convexity on each factor replaces nested-ball
   intersection;
2. the max-orthogonal sum constructs the harmonic norm;
3. every constituent and the sum already live over the original field.

The splitting hypothesis is essential to this proof.  A nonsplit extension
has off-diagonal arrow data, its `Core` need not decompose as in (5), and
independent block minimizers do not solve the coupled problem.  Irreducible
higher-rank representations and nonsplit extensions remain the next
Question 6.24 frontier.

### Forest-information interpretation

The \(r\) rank-one minimizers are a forest of harmonic components.  Ordinary
folding keeps only their polystable direct sum; a relative fold additionally
retains the \(r-1\) relative gauge scales.  Those scales do not affect
semistability, but they are precisely the coordinates on which future
off-diagonal extension data can couple.  Thus the forest receipt identifies
where the split theorem can fail rather than disguising the failure.

> **Freeze evidence, not ontology.**

## 3. One coupling seam behind two open fronts

The preceding results are not merely parallel examples.  Write a
block-filtered representation schematically as

\[
 T=T_{\mathrm{split}}+N,
\]

where \(T_{\mathrm{split}}\) preserves the graded blocks and \(N\) is strictly
off-diagonal.  The locus \(N=0\) is exactly where both satellite arguments
factor:

- the complex metric flow decomposes into block flows and its curvature is
  assembled from the block curvatures;
- the non-Archimedean `Core` decomposes as a direct sum of stable factors,
  making the max norm harmonic.

When \(N\ne0\), the same residual appears in two guises.  In the complex
sector,

\[
 [T^{*h},T]-[T_{\mathrm{split}}^{*h},T_{\mathrm{split}}]
\]

contains terms linear and quadratic in \(N,N^{*h}\), coupling curvature
eigenvalues and obstructing the blockwise mass-sign proof.  In the
non-Archimedean sector, \(N\) is extension data; it can prevent `Core` from
being the polystable direct sum used in (5).

This identifies a common next target rather than claiming a common solution:

\[
 \boxed{\text{study the response jet transverse to the split locus }N=0.}
\]

The first response detects whether mass monotonicity is stable under small
complex couplings.  The associated-graded response detects whether a
non-Archimedean extension is killed, retained, or destabilizing.  A relative
forest fold must keep \(N\) and its attachment endpoints; deleting it would
make both obstruction theories invisible.

### Satellite verdict

Question 5.18 now has all five obligations closed on a genuine
noncommutative Jordan block, beyond the earlier pure-differential diagonal
sector.  Question 6.24 has all three obligations closed in arbitrary finite
rank on the split-polystable locus, beyond one thin block.  Neither global
question is closed.  The newly exposed coupling seam is a higher-value
frontier than simply accumulating more decoupled examples.

> **Freeze evidence, not ontology.**
