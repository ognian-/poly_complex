# Theory 43 — Finite-cover metric realization and secondary lift boundary

Status: promoted synthesis after Works 613–625. Date: 2026-09-01.

## 1. The metric reopening

Theory 42 produced, for

\[
R=\mathbb Z[z,z^{-1}],\qquad q=z-1,\qquad
M_A=(\mathbb Z/N^2)^d,\qquad q|_{M_A}=NA,
\tag{43.1}
\]

an exact Laurent resolution and a finite \(4d+4\)-cell realization
\(X_A\). The new question was not whether that space has *a* metric, but
which metric constructions are mathematically legitimate, what they retain,
and where they stop.

The campaign produces two coupled ladders:

\[
\boxed{
\begin{aligned}
\text{Laurent chain}
&\longrightarrow \text{finite cyclic chain}
\longrightarrow (H_*,\text{torsion})\\
&\longrightarrow \text{declared Gram/Hodge data}
\longleftrightarrow \text{Fourier and determinantal shadows},
\end{aligned}}
\tag{43.2}
\]

and

\[
\boxed{
\text{three-skeleton}
\longrightarrow \Gamma(M_A)^d\text{-torsor of lifts}
\longrightarrow \text{cellular-chain forgetting}.}
\tag{43.3}
\]

Their intersection is a theorem of blindness: a fixed-chain metric is
constant on the attaching-lift torsor. This does not weaken the metric
line. It locates the precise interface at which secondary topology must
enter.

## 2. Exact finite cyclic covers

Let \(X_A^{(m)}\) be the connected degree-\(m\) cyclic cover of \(X_A\).
If \(T_m\) is the cyclic shift matrix and

\[
Q_m=T_m-I_m,
\tag{43.4}
\]

then its cellular boundary maps are obtained literally by the base change

\[
q\longmapsto Q_m.
\tag{43.5}
\]

The cell ranks are

\[
m(1,2,d+1,2d,d),
\tag{43.6}
\]

so the cover has \(m(4d+4)\) cells. Quotient base change is not flat, and
integral exactness is not inherited from the universal cover.

Let \(S=R/(z^m-1)=\mathbb Z[C_m]\). The length-one resolution of \(S\)
and the fact that only \(H_0=\mathbb Z\) and \(H_2=M_A\) survive upstairs
give

\[
\boxed{
H_0=H_1=\mathbb Z,\qquad
H_2=\operatorname{coker}(mNA),\qquad
H_3=\ker(mNA),\qquad H_4=0.}
\tag{FC-1}
\]

Here \((I+NA)^m-I=mNA\pmod {N^2}\). The two finite middle groups have
equal order, while

\[
b_\bullet(X_A^{(m)};\mathbb Q)=(1,1,0,0,0).
\tag{43.8}
\]

Thus finite torsion survives exactly where real Hodge nullity cannot see it.

## 3. Declared cellular Hodge geometry

Declare the lifted cellular basis orthonormal. For
\(D_k:C_k\to C_{k-1}\), put

\[
\Delta_k=D_{k+1}D_{k+1}^{\mathsf T}+D_k^{\mathsf T}D_k.
\tag{43.9}
\]

Then

\[
\boxed{\dim\ker\Delta_\bullet=(1,1,0,0,0)}
\tag{HG-1}
\]

and

\[
\operatorname{tr}\Delta_k
=\lVert D_k\rVert_F^2+\lVert D_{k+1}\rVert_F^2.
\tag{43.11}
\]

The nullities are homological. The nonzero eigenvalues, their moments, and
their characteristic polynomials belong to the declared presentation
metric.

More generally, for positive chain Grams \(G_k\),

\[
D_k^\dagger=G_k^{-1}D_k^{\mathsf T}G_{k-1},\qquad
\Delta_k=D_{k+1}D_{k+1}^\dagger+D_k^\dagger D_k.
\tag{43.12}
\]

Changing the positive Grams preserves nullities and may change every
nonzero spectral observable. There is no canonical metric inferred from
the nonregular CW construction.

## 4. Fourier blocks are a characteristic-zero explanation

Over \(\mathbb C\), the discrete Fourier transform diagonalizes \(T_m\).
Consequently the unit Hodge operator is an orthogonal direct sum of small
blocks obtained by

\[
q=\zeta-1,\qquad \zeta^m=1.
\tag{43.13}
\]

This is more than a computational shortcut: it identifies the finite cover
as a block-circulant realization of the original Laurent relation. Exact
moments reconstructed from the Fourier blocks agree with those of the
integral matrices.

No modular semisimplicity is implied. In characteristic dividing \(m\),
the group algebra can be nonsemisimple; for example
\(z^2-1=(z-1)^2\) in characteristic two.

## 5. Reversal splits into geometry and normalization

Let \(J_me_j=e_{-j}\). Then

\[
J_mQ_mJ_m=T_m^{-1}-I_m.
\tag{43.14}
\]

Applying the corresponding deck permutation in each cellular degree gives
an orthogonal chain isomorphism. Therefore literal deck-coordinate reversal
is a unit-Hodge isometry.

Normalizing the reversed module back to the standard \(-A\) chart is a
different operation. If \(m>1\) and
\(G=B_d^{\mathsf T}B_d\), then

\[
\boxed{
\operatorname{tr}\Delta(A)-\operatorname{tr}\Delta(-A)
=4Nm\bigl(0,0,\operatorname{tr}(GA),
\operatorname{tr}(GA)+\operatorname{tr}A,
\operatorname{tr}A\bigr).}
\tag{MR-8}
\]

The standard presentations can therefore be nonisospectral even though the
underlying orientation reversal is isometric.

Likewise, replacing an integral lift by \(A+NB\) gives an explicit chain
isomorphism whose degree-three part is the shear

\[
D_B=\begin{pmatrix}I&-B\\0&I\end{pmatrix}.
\tag{43.16}
\]

Unit spectra can change. Pulling back the target Gram by the chain
isomorphism makes the map an isometry. Metric transport is exact, but a
choice of unit presentation is not a module or homotopy invariant.

## 6. A residual orthogonal symmetry

Let \(J_d\) reverse the path-difference basis. There is an all-rank
orthogonal chain isomorphism between the finite-cover presentations of
\(A\) and \(J_dAJ_d\), degreewise given by

\[
(I,\operatorname{diag}(-I,I),-J_{d+1},
\operatorname{diag}(J_d,J_d),J_d)\otimes I_m.
\tag{43.17}
\]

Thus path reversal is a genuine metric symmetry, not merely a collision in
a finite table. In the frozen rank-two \(\mathbb F_2/\mathbb F_3\) panel,
every collision of the complete four-moment signature is one of these
orbits. The bounded observation motivates further invariant theory but is
not promoted as a global completeness theorem.

## 7. Candidate-free observer discovery

The frozen grammar contains all rank-one actions for \(2\le N\le16\), all
raw rank-two matrices over \(\mathbb F_2\) and \(\mathbb F_3\), and cover
degrees \(2\le m\le8\):

~~~text
rank-one actions                 135
rank-two raw actions              97
discovery records               1624
degree-one collapse controls      232
candidate / score / filter     none / none / none
~~~

Similarity classes were retained only as annotations. Work 616 had already
proved that the unit metric does not descend to that quotient, so quotienting
before observation would have been ill-typed.

A property-only tournament found the pair

\[
A=\begin{pmatrix}0&1\\1&2\end{pmatrix},\qquad
B=\begin{pmatrix}1&0\\2&1\end{pmatrix}
\quad\text{over }\mathbb F_3.
\tag{43.18}
\]

They are not signed-similar. For every frozen cover they have the same
finite middle-torsion order and the same full trace vector. On the twofold
cover, however,

\[
\operatorname{tr}(\Delta_2^2)(A)=199378,
\qquad
\operatorname{tr}(\Delta_2^2)(B)=195922.
\tag{43.19}
\]

The second moment detects an interaction invisible to torsion and every
first spectral moment.

## 8. Metric gauge and the CRT orientation obstruction

For rank one, the canonical representative \(0\le a<N\), and \(m>1\),

\[
\boxed{
\operatorname{tr}\Delta_4
=m(N^4+2+N^2a^2+2Na)}
\tag{MG-1}
\]

is strictly increasing in \(a\). When local signed equivalence is already
known, equality of these canonical traces selects the plus chart and
inequality selects the minus chart. It therefore recovers the Theory-42
rigid CRT sign cocycle:

\[
(1,5):(=,\ne)\leftrightarrow(+,-),\qquad
(1,7):(\ne,=)\leftrightarrow(-,+)
\tag{43.21}
\]

on the \((4,3)\) components of \(N=12\).

This is a gauge-fixed witness, not an intrinsic spectrum. Transporting each
local metric through its chosen reversal erases the local mismatch. The
obstruction is the failure to choose one global transport.

The observer intersections are genuinely transverse:

- \(a=1,5,7\) at \(N=12\) have the same finite-cover torsion orders but
  distinct canonical trace vectors;
- the Theory-42 \(\Gamma\)-nonreflection pair has isomorphic full
  \(\Gamma\)-actions and is separated by every frozen unit trace;
- the pair in (43.18) collides in torsion and all traces, but is separated by
  a second Hodge moment, normalized \(\pi_2\), full \(\Gamma\), and full
  Fitting thickness.

No observer repairs another functorially.

## 9. Factorization and Hodge meet by Cauchy–Binet

For every real matrix \(D\),

\[
\boxed{
e_j(DD^{\mathsf T})
=\sum_{|I|=|J|=j}\det(D_{I,J})^2.}
\tag{FH-1}
\]

Thus the elementary spectral coefficients are Archimedean sums of squared
determinantal minors. Fitting geometry retains the ideals, divisibility,
base-change behavior, and scheme-theoretic thickness of those same minors;
Hodge geometry aggregates their metric magnitudes.

The bridge is exact and nonreflecting in both directions. The rows
\((5,5)\) and \((1,7)\) have the same Gram value \(50\) but entry ideals
\((5)\) and \((1)\). Conversely, \((1,1)\) and \((1,2)\) generate the same
ideal \((1)\) but have Gram values \(2\) and \(5\).

This is the first direct formula joining the factorization and metric
lineages without identifying them.

## 10. Metric types and loss-declared adapters

Eight metric-bearing types remain distinct:

1. support graph;
2. algebraic support-dual graph;
3. cellular Hodge;
4. Euclidean cell;
5. declared abstract simplex;
6. directed operation cost;
7. ETP proof length or area;
8. EML jet pullback.

Thirteen adapters record what is constructed, what is preserved, what is
forgotten, and whether reversal is authorized. Three controls make the
separation concrete:

- equal cycle graphs do not determine rhombus angle, diagonal, or area;
- equal operation one-skeleta do not determine whether a proof \(2\)-cell
  fills a diamond;
- \(J^{\mathsf T}GJ\) for an EML jet and \(D^{\mathsf T}GD\) for a
  cellular boundary share a Gram construction but measure different typed
  objects.

Because \(X_A\) is not known regular, its support dual is algebraic
incidence, not a claimed geometric dual cellulation.

## 11. The attaching-lift torsor

Let \(Y_A\) be the three-skeleton before the \(d\) four-cells are attached.
Whitehead's exact sequence specializes to

\[
\boxed{
0\longrightarrow\Gamma(M_A)
\longrightarrow\pi_3(\widetilde Y_A)
\xrightarrow{h}H_3(\widetilde Y_A)
\longrightarrow0.}
\tag{AL-1}
\]

The lifts of a prescribed syzygy column form a
\(\Gamma(M_A)\)-torsor. The ordered raw choices for all \(d\) four-cells
form a

\[
\boxed{\Gamma(M_A)^d\text{-torsor}.}
\tag{43.25}
\]

Its order is

\[
|\Gamma(M_A)^d|=
\begin{cases}
N^{d^2(d+1)},&N\text{ odd},\\
2^{d^2}N^{d^2(d+1)},&N\text{ even}.
\end{cases}
\tag{43.26}
\]

There is no preferred origin, and compatible self-equivalences can identify
raw tuples. Hence the torsor is not itself a classification of the spaces.

## 12. Chain blindness and the secondary boundary

All attaching lifts in (43.25) have the same Hurewicz image, so their
cellular boundary \(D_4=S_A\) is identical. Therefore integral homology,
Smith data, every finite cyclic base change, support incidence, fixed-Gram
Hodge spectra, Fourier blocks, and cellular torsion are constant on the
torsor.

The classical control

\[
S^2\vee S^4=S^2\cup_0e^4,
\qquad
\mathbb{CP}^2=S^2\cup_\eta e^4
\tag{43.27}
\]

has identical cellular chains and unit Hodge data, but its degree-two
generator satisfies respectively

\[
x^2=0,\qquad x^2=y.
\tag{43.28}
\]

Thus chain blindness can hide genuine topology. The first legitimate new
coordinate is the orbit of the attaching lift in the Hurewicz fibre; its
possible shadows include cup/Hopf and Whitehead products, the next
Postnikov invariant, \(\pi_4\), and secondary operations.

The control is external to the \(X_A\) family. It does **not** prove that
two raw lifts of a fixed \(X_A\) yield distinct homotopy types. Constructing
a lift-sensitive, self-equivalence-invariant, nonconstant \(X_A\) shadow is
the principal open obligation.

## 13. Unified consequences

The new layer strengthens each lineage differently:

| lineage | new exact relation | boundary retained |
|---|---|---|
| poly complex | Laurent relation becomes a finite block-circulant operator | presentation metric is not intrinsic |
| finite topology / Work2 | actual cyclic covers have exact integral homology | middle torsion is invisible to real nullity |
| fold | deck reversal isometric; normalized sign is a metric gauge change | no canonical global Gram |
| factorization | minors and Hodge coefficients meet by Cauchy–Binet | neither observer reflects the other |
| ETP | proof boundaries admit Hodge linearization | a graph cannot remember a proof filler |
| EML | semantic Jacobians and cellular boundaries share pullback-Gram algebra | jet and incidence metrics remain typed |
| object-per-dimension | adjacent Hodge terms couple \(k-1,k,k+1\) | attaching Hopf data lies beyond the chain |
| systems | relation matrices gain torsion, singular-value, and conditioning views | changing presentation changes unit geometry |
| \(\Gamma\) | the same functor governs \(\pi_3(X_A)\) and the lift fibre | raw torsor coordinates need quotienting |
| reflection | r6 expresses metric routes and a candidate-only secondary route | search cannot self-certify the open shadow |

The unification is therefore not “everything is one metric.” It is a
commuting family of typed constructions with explicit gauge, loss, and
secondary boundaries.

## 14. Reflective discovery and evidence

Reflective r6 contains twelve constructors. Eleven are externally
discharged; the lift-to-secondary-shadow constructor is candidate-only and
has one open obligation. Three composed routes are promoted. A homological
sieve may reject impossible candidates, but it is constant on the lift
torsor and cannot certify lift sensitivity.

The promoted theorem has eighteen scoped parts and eighteen forbidden
extensions. All 108 adversarial attacks pass. An independent
standard-library clean room rebuilds 34 finite checks without campaign
imports, subprocesses, network access, or historical Work replay.

The campaign's finite census contains 1624 discovery records and 232
collapse controls. It was candidate-free; the selected pair was chosen only
by a later property tournament.

## 15. Live frontier

The evidence now points to six high-value reopenings:

1. construct the first nonconstant attaching-lift shadow inside the
   \(X_A\) family and quotient it by compatible self-equivalences;
2. determine whether a natural geometric realization can select or compare
   Grams without erasing transport data;
3. classify residual orthogonal symmetries beyond path reversal and measure
   how much of the moment tower they explain;
4. develop arithmetic Hodge or analytic-torsion observers that retain some
   finite \(H_2/H_3\) data;
5. lift Cauchy–Binet from a numerical identity to a functorial comparison of
   determinantal and spectral stratifications;
6. connect branch-aware EML jets and ETP proof fillers to the same secondary
   operation layer without collapsing their types.

These are evidence-triggered paths, not frozen failures.

## References

- J. H. C. Whitehead, *Elements of Homotopy Theory*, Graduate Texts in
  Mathematics 61, Springer, 1978,
  [doi:10.1007/978-1-4612-6318-0](https://doi.org/10.1007/978-1-4612-6318-0).
- J. H. C. Whitehead, “A Certain Exact Sequence,” *Annals of Mathematics*
  52 (1950), 51–110,
  [doi:10.2307/1969511](https://doi.org/10.2307/1969511).

> **Freeze evidence, not ontology.**
