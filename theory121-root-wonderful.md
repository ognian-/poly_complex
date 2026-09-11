# Theory 121 root moduli, weighted folds, and wonderful boundary

Status: native finite theorem with source-bounded compactification layer.
Date: 2026-09-11. Works 3263--3272.

## 1. Ordered roots are a projective augmentation chart

Let `k` have characteristic zero, let `E=k^d` with standard basis `e_i`, and
put

\[
 A_d=\ker(\Sigma:E\to k),\qquad
 \Delta=\prod_{i<j}(a_i-a_j).
\]

For an ordered squarefree affine root vector `a=(a_1,...,a_d)`, write

\[
 \bar a=d^{-1}\sum_i a_i,\qquad c(a)=a-\bar a\mathbf1\in A_d.
\]

Translation fixes `c(a)` and scaling by `u` sends it to `u c(a)`.
Conversely, a projective point `[c]` in `P(A_d)` with all coordinates
distinct determines an affine configuration modulo translation and scaling.
Thus there is a native isomorphism

\[
 \operatorname{Conf}_d(\mathbb A^1)/\operatorname{Aff}_1
 \cong
 M_d:=\mathbb P(A_d)\setminus\bigcup_{i<j}\{c_i=c_j\}.       \tag{121.1}
\]

This also identifies the chart with `M_{0,d+1}` after marking the point at
infinity. The marked point is data: forgetting it does not preserve the
chosen affine augmentation functional.

## 2. Theory 120.1 is tautological

Let `L=O_{M_d}(-1)` be the line spanned by `c(a)` and let `Q_d` be the
tautological quotient. Restricting the universal sequence gives

\[
 0\longrightarrow L\longrightarrow A_d\otimes\mathcal O_{M_d}
 \longrightarrow Q_d\longrightarrow0.                    \tag{121.2}
\]

At a root configuration, the inclusion is
`k*c(a) -> A_d`. The quotient map identifies

\[
 Q_{d,a}\cong k^d/\operatorname{span}(\mathbf1,a).
\]

For the square-zero line arrangement
`L_i=span(1,a_i) subset k^2`, this is exactly the Theory 120 incidence
residual. Therefore:

**Theorem 121.A (tautological residual realization).** Theorem 120.1 is the
fiber of the tautological sequence (121.2) on the projective braid-
arrangement complement. It is equivariant for root permutations and affine
coordinate changes. It is not canonically split.

The statement is algebraic and does not yet choose a flat or Gauss--Manin
connection.

## 3. The full-PGL2 boundary is a framing obstruction

For

\[
 b_i=\frac{\alpha a_i+\beta}{\gamma a_i+\delta},\qquad
 D_a=\operatorname{diag}(\gamma a_i+\delta),
\]

componentwise multiplication gives

\[
 D_a\mathbf1=\gamma a+\delta\mathbf1,\qquad
 D_ab=\alpha a+\beta\mathbf1.                              \tag{121.3}
\]

Hence `D_a` transports the two-dimensional evaluation plane, and therefore
the quotient `E/span(1,a)`, projectively. It does not generally preserve the
unweighted augmentation hyperplane `ker(sum)`. The exact sequence descends
under full `PGL2` only after retaining the fiber trivializations/covector—or,
equivalently here, retaining the distinguished point at infinity.

This is a constructive transition cocycle and a no-go for unframed descent,
not a failure of the quotient itself.

## 4. Collision partitions require weights

Let `pi={B_1,...,B_k}` be the partition of labels whose roots have collided,
and let `n_j=|B_j|`. Define

\[
 \operatorname{Av}_\pi:k^d\to k^k,
 \qquad (x_i)\mapsto
 \left(\frac1{n_j}\sum_{i\in B_j}x_i\right)_j,
\]

and the weighted augmentation space

\[
 A_{\pi,n}=\ker\left(\sum_j n_j y_j:k^k\to k\right).
\]

Then `Av_pi(A_d)=A_{pi,n}` and

\[
 0\to C_\pi\to A_d\xrightarrow{\operatorname{Av}_\pi}
 A_{\pi,n}\to0,\qquad
 C_\pi=\bigoplus_j\ker(k^{B_j}\xrightarrow{\Sigma}k),       \tag{121.4}
\]

with `dim C_pi=d-k`.

If the distinct collision values are `b_1,...,b_k`, put

\[
 \bar b_n=d^{-1}\sum_jn_jb_j,
 \qquad c_{\pi,n}=b-\bar b_n\mathbf1.
\]

For `k>=2`, restriction of the evaluation quotient gives

\[
 0\to k c_{\pi,n}\to A_{\pi,n}\to
 k^k/\operatorname{span}(\mathbf1,b)\to0.                  \tag{121.5}
\]

Equations (121.4)--(121.5) form a canonical boundary filtration of `A_d`
with ranks

\[
 (d-k),\quad1,\quad(k-2).                                  \tag{121.6}
\]

An unweighted average does not land in the ordinary `A_k` when block sizes
differ. The weights are semantic multiplicity, not bookkeeping.

## 5. Nested folds compose exactly

For a refinement `pi <= sigma`, give each `pi`-block its cardinality and each
`sigma`-block the sum of the cardinalities below it. Weighted averaging first
along `pi` and then along `sigma/pi` equals direct weighted averaging along
`sigma`.

**Theorem 121.B (mass-preserving nested fold).** Weighted boundary folds form
a strictly compositional system. Their successive kernels filter the total
collision kernel, and the associated graded consists of the relative
augmentation spaces of the clusters merged at each stage.

This is the fold-theoretic content of the boundary: an unmaterialized nested
collision tree retains exactly the multiplicities needed to reconstruct the
direct fold. It is also an object-per-relative-dimension model: a cluster at
one boundary depth becomes a coefficient object for the next attachment.

## 6. Complete incidence sees distinct blocks, not labels

For the square-zero ideals represented by the colliding lines, retain every
higher quotient face. Repeated copies form contractible degeneracy directions
in the augmented Cech object. Removing them deformation retracts to the
complex indexed by the `k` distinct lines. Combining this normalization with
Theory 120.B gives:

**Theorem 121.C (collision incidence theorem).** For a partition into `k`
distinct line values, the complete augmented quotient-incidence complex has
only

\[
 H^1\cong k^k/\operatorname{span}(\mathbf1,b),\qquad
 \dim H^1=\max(k-2,0),                                     \tag{121.7}
\]

and no higher homology. For `k>=2`, (121.4)--(121.5) identify the loss from
the generic rank `d-2` residual with the within-cluster collision kernel of
rank `d-k`.

The singleton truncation instead has apparent cokernel rank `d-2`; its
duplicate excess is killed by higher faces. This explains and generalizes
the repeated-line hostile control of Theory 120.

## 7. Wonderful and tropical carriers

The discriminant hyperplanes in (121.1) form the projectivized type-A braid
arrangement. A chosen building set gives a De Concini--Procesi wonderful
model whose boundary faces are nested collision collections. Feichtner--
Kozlov identify the corresponding iterated combinatorial blowups with the
nested-set face poset. Feichtner--Muller show that changing building set
performs stellar subdivisions with stable support/homotopy type. Feichtner--
Sturmfels identify nested fans as triangulations of the Bergman complex and
give a guarded wonderful-to-tropical comparison.

For the minimal type-A building set, clusters are compatible precisely when
they are nested or disjoint. At `d=4` the boundary complex has f-vector
`(10,15)`; at `d=5` it has `(25,105,105)`. Maximal nested collections have
`d-2` clusters, matching the deepest stable collision depth.

**Theorem 121.D (wonderful boundary receiver).** The weighted folds of
Theorem 121.B define a functor on the nested collision face category. The
complete incidence residual of Theorem 121.C is constant on multiplicity-
preserving strata and changes by the relative augmentation kernel across a
coarsening. Wonderful/nested and Bergman/tropical carriers may therefore
index the same boundary receiver, but their cells are identified only when
the source equality criterion holds; otherwise the map is a subdivision.

## 8. Consequences and boundary

The root geometry reveals three structures hidden in the fiberwise theorem:

1. the centered-root kernel is the tautological line;
2. the incidence residual is the tautological quotient; and
3. collision loss is a mass-weighted relative fold kernel.

This already connects poly/factorization labels, ETP incidence, fold,
object-per-relative-dimension, associahedral nested trees, and tropical
arrangement geometry. It does not yet identify the label-collision kernel
with nilpotent-monodromy vanishing cycles or extend smooth matrix-
factorization/Hodge statements across a repeated-root fiber.

> **Freeze evidence, not ontology.**
