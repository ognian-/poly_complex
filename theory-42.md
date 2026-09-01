# Theory 42 — Orientation descent and quadratic realization

Status: promoted synthesis after Works 597–611. Date: 2026-09-01.

## 1. The reopening

Theory 41 ended with a constructive candidate:

\[
P_A=[N^2I_d\mid qI_d-NA],\qquad
S_A=\begin{bmatrix}-(qI_d-NA)\\N^2I_d\end{bmatrix},
\quad q=z-1.
\tag{42.1}
\]

It was known only in a rank-two prime-modulus sector. The reopening asked
whether (42.1) works for arbitrary finite rank and composite \(N\), whether
it has an actual finite CW realization, and what orientation reversal sees.

The answer is stronger than a dimension generalization. One matrix
coordinate now supports the exact ladder

\[
\boxed{
A\rightsquigarrow(P_A,S_A)\rightsquigarrow M_A
\rightsquigarrow[A]_\pm
\rightsquigarrow\check H^0_{\rm sign}
\rightsquigarrow X_A
\rightsquigarrow\Gamma(M_A)=\pi_3(X_A).}
\tag{42.2}
\]

This ladder crosses polynomial presentation, ETP, systems of equations,
fold descent, action jets, object-per-dimension, factorization, and actual
homotopy. Its maps are not all reflecting.

## 2. Arbitrary-rank composite resolution

Let

\[
R=\mathbb Z[z,z^{-1}],\qquad N\ge2,\qquad d\ge1,\qquad
A\in M_d(\mathbb Z/N).
\tag{42.3}
\]

Choose any integral lift of \(A\), put \(q=z-1\), and let

\[
M_A=(\mathbb Z/N^2)^d,\qquad q\cdot x=NAx.
\tag{42.4}
\]

Then \(z=I+NA\) is invertible because \((NA)^2=0\pmod {N^2}\).

The displayed maps form an exact free resolution:

\[
\boxed{
0\longrightarrow R^d\xrightarrow{S_A}R^{2d}
\xrightarrow{P_A}R^d\longrightarrow M_A\longrightarrow0.}
\tag{OR-1}
\]

The proof does not use primality or semisimplicity. Modulo \(N\), the
equation \(P_A(u,v)=0\) gives \(qv=0\). Multiplication by \(q\) is injective
on \((\mathbb Z/N)[z,z^{-1}]\): after shifting a Laurent polynomial to an
ordinary polynomial, its leading coefficient survives multiplication by
the monic polynomial \(z-1\). Hence \(v=Nv_1\). A second divisibility step
gives precisely the image of \(S_A\). Torsion-freeness of \(R\) proves
injectivity of \(S_A\).

If the integral lift is changed to \(A+NB\), the block shear

\[
D_B=\begin{pmatrix}I&-B\\0&I\end{pmatrix}
\tag{42.6}
\]

satisfies \(P_{A+NB}=P_AD_B\), with the inverse shear transporting
syzygies. Thus the resolution depends only on \(A\bmod N\), although its
display uses an integral lift.

## 3. Exact module classification

The coefficient extension

\[
0\longrightarrow NM_A\longrightarrow M_A
\longrightarrow M_A/NM_A\longrightarrow0
\tag{42.7}
\]

has normalized connecting action

\[
\beta_q:M_A/NM_A\longrightarrow NM_A,\qquad
\beta_q([x])=qx/N=A[x].
\tag{42.8}
\]

An \(R\)-module isomorphism induces the same change of basis on source and
target. Conversely, a conjugator of \(A\) lifts to an \(R\)-module
isomorphism. Therefore

\[
\boxed{M_A\cong_R M_B\iff A\sim B\text{ in }M_d(\mathbb Z/N).}
\tag{OR-3}
\]

Rank, characteristic polynomial, scalar \(q\)-profiles, and reduced support
can all be strictly weaker.

## 4. A finite \(4d+4\)-cell realization

Begin with one vertex, two \(1\)-cells, and \(d+1\) repeated \(2\)-cells
whose difference basis has rank \(d\). Attach \(2d\) \(3\)-cells using the
columns of \(P_A\), then attach \(d\) \(4\)-cells along spherical lifts of
the columns of \(S_A\). The result has

\[
1+2+(d+1)+2d+d=4d+4
\tag{42.9}
\]

cells and universal-cover chain complex

\[
0\to R^d\xrightarrow{S_A}R^{2d}
\xrightarrow{B_dP_A}R^{d+1}\to R^2\to R\to0,
\tag{42.10}
\]

where \(B_d\) embeds the difference basis. Exactness yields

\[
H_4=H_3=H_1=0,\qquad H_2=M_A,\qquad H_0=\mathbb Z.
\tag{42.11}
\]

Hence

\[
\pi_1(X_A)=\mathbb Z,\qquad \pi_2(X_A)=M_A.
\tag{42.12}
\]

The construction is finite and cellular. It does not make the spherical
lifts canonical or the CW complex regular.

## 5. The actual quadratic layer

For the simply connected universal cover, Whitehead's certain exact
sequence contains

\[
H_4(\widetilde X_A)\longrightarrow\Gamma(\pi_2X_A)
\longrightarrow\pi_3X_A\longrightarrow H_3(\widetilde X_A)\longrightarrow0.
\tag{42.13}
\]

Both outer groups vanish, so naturally for the deck action,

\[
\boxed{\pi_3(X_A)\cong\Gamma(M_A).}
\tag{OR-6}
\]

This is the central object-per-dimension effect. The \(4\)-cells remove the
linear \(H_3\) represented by syzygies, but do not erase dimension-three
homotopy. They expose the universal quadratic residue of \(\pi_2\).

## 6. Marked and orientation-free \(2\)-types

The group \(\mathbb Z\) has cohomological dimension one:

\[
0\to R\xrightarrow{z-1}R\to\mathbb Z\to0.
\tag{42.14}
\]

Thus \(H^3(\mathbb Z;M_A)=0\), so there is no additional \(2\)-type
\(k\)-invariant. With the generator of \(\pi_1\) marked, the \(2\)-type is
classified by \(M_A\), hence by similarity of \(A\).

If the generator may reverse, \(z\mapsto z^{-1}\), then

\[
z^{-1}-1=-z^{-1}(z-1).
\tag{42.15}
\]

The Laurent unit \(z^{-1}\) disappears from the normalized extension class,
leaving \(A\mapsto-A\). Consequently

\[
\boxed{
\mathcal P_2(X_A)\simeq\mathcal P_2(X_B)
\text{ without marked orientation}
\iff B\sim A\text{ or }B\sim-A.}
\tag{OR-8}
\]

If neither similarity holds, no homotopy equivalence can exist between any
of the corresponding spherical-lift realizations. The converse is asserted
for \(2\)-types, not for the full CW spaces.

## 7. Candidate-free CRT discovery

Before testing any local/global property, the rank-one grammar enumerated:

~~~text
moduli 2 through 30       29
raw ordered unit pairs    3889
quotient pairs            1111
candidate                 none
score                     none
~~~

The quotient used only pair exchange and simultaneous global negation.
Independent local negation was deliberately not built into the grammar.

A subsequent property-only tournament found thirty pairs that are
signed-equivalent on every maximal prime-power component but have no global
sign. The earliest modulus is \(12\), with two complementary winners:

\[
(1,5):(+,-)\text{ on }(4,3),\qquad
(1,7):(-,+)\text{ on }(4,3).
\tag{42.17}
\]

This was discovery, not a theorem by ranking. It led to the general CRT
criterion.

## 8. Global orientation is sign descent

Write \(N=\prod_iQ_i\) for its maximal prime-power factors and define

\[
S_i(A,B)=\{\varepsilon\in\{\pm1\}:B_i\sim\varepsilon A_i\}.
\tag{42.18}
\]

Then

\[
\boxed{
B\sim\pm A\pmod N
\iff
\bigcap_iS_i(A,B)\ne\varnothing.}
\tag{OR-10}
\]

One direction restricts the global conjugator. In the other, a common sign
allows the local conjugators to assemble by CRT. There is only one global
orientation choice.

When every \(S_i\) is a singleton, the signs form a \(0\)-cochain on the
finite component set. Quotienting by the diagonal sign gives

\[
[\varepsilon]\in\widetilde H^0(\{Q_i\};\mathbb Z/2),
\tag{42.20}
\]

and the class vanishes exactly when the signs glue. If \(s\) factors are
active, there are

\[
2^{s-1}-1
\tag{42.21}
\]

nonzero defects. For non-singleton sign sets, the intersection criterion
remains exact, while the reduced-\(H^0\) shorthand requires enrichment.

## 9. Exact quadratic transport

For \(G=(\mathbb Z/N^2)^d\), use generators
\(\gamma(e_i)\) and cross effects \(e_i\times e_j\), \(i<j\). Then

\[
\Gamma(G)\cong
\begin{cases}
(\mathbb Z/N^2)^{d+\binom d2},&N\text{ odd},\\
(\mathbb Z/2N^2)^d\oplus(\mathbb Z/N^2)^{\binom d2},
&N\text{ even}.
\end{cases}
\tag{OR-13}
\]

Let \(L_A=A\odot1+1\odot A\) denote the infinitesimal symmetric-square
action. For odd \(N\),

\[
\Gamma(I+NA)=I+NL_A.
\tag{42.23}
\]

For even \(N\), the doubled orders of the diagonal divided squares retain
one more term:

\[
\boxed{\Gamma(I+NA)=I+NL_A+N^2D_{\bar A}.}
\tag{42.24}
\]

Here \(D_{\bar A}\) sends
\(\gamma(e_j)\) to \(\sum_i(\bar A_{ij})\gamma(e_i)\) and vanishes on cross
generators. The correction is exact, not a coordinate artifact. Orientation
remains functorial: \(\Gamma(I-NA)=\Gamma(I+NA)^{-1}\).

## 10. The \(N=12\) observer intersection

For rank one and \(a\in\{1,5,7\}\), put

\[
M_a=\mathbb Z/144,\qquad qx=12ax.
\tag{42.25}
\]

All three have \(qM_a=12M_a\) and \(q^2M_a=0\). Thus every scalar
coefficient/\(q\)-profile collides. Their reduced Fitting support also
collides:

\[
\sqrt{(144,q-12a)}=(6,q).
\tag{42.27}
\]

But the normalized extension \(a\), the full ideals

\[
\operatorname{Fitt}_0(M_a)=(144,q-12a),
\tag{42.28}
\]

and the full quadratic actions separate. Since
\(\Gamma(\mathbb Z/144)=\mathbb Z/288\), the deck multipliers for
\(a=1,5,7\) are

\[
169,\qquad265,\qquad25.
\tag{42.29}
\]

Their scalar \(q\)-profiles again collide: the \(q\)-image has order \(12\)
and \(q^2=0\). No single observer in this panel is universal.

The actions \(1\) versus \(5\), and \(1\) versus \(7\), give actual
eight-cell spaces that are locally orientation-equivalent at each CRT
component but globally homotopy-inequivalent by their \(\pi_2\)-modules.

## 11. The orientation quotient has branch strata

Let \(C_i\) be the similarity classes over the \(i\)-th CRT component with
involution \([A]\mapsto[-A]\). There is a natural map

\[
\left(\prod_iC_i\right)/\Delta(\mathbb Z/2)
\longrightarrow
\prod_i(C_i/(\mathbb Z/2)).
\tag{42.30}
\]

If exactly \(k\) local orientation factors are chiral, its fibre has
\(2^{k-1}\) points for \(k\ge1\), and one point for \(k=0\). In rank two at
\(N=12\):

~~~text
product of local orientation types     176
global orientation orbits              200
local types with double global fibre    24
~~~

The double fibres are exactly products of chiral mod-\(4\) and chiral
mod-\(3\) factors. This is an intrinsic branch stratification of the fold
quotient. Calling it a ramification divisor awaits an algebraic moduli
object.

## 12. \(\Gamma\) is not a reflector

Over \(\mathbb F_3\), let

\[
A=\begin{pmatrix}0&0\\0&1\end{pmatrix},\qquad
B=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\tag{42.31}
\]

The trace/determinant pairs of \(A,-A,B\) are
\((1,0),(2,0),(0,2)\), so \(A\not\sim\pm B\). Nevertheless their
quadratic actions

\[
L_A=\begin{pmatrix}0&0&0\\0&2&0\\0&0&1\end{pmatrix},\qquad
L_B=\begin{pmatrix}0&0&2\\0&0&2\\1&1&0\end{pmatrix}
\tag{42.32}
\]

are intertwined by

\[
V=\begin{pmatrix}1&1&1\\2&1&1\\0&1&2\end{pmatrix}.
\tag{42.33}
\]

The lift of \(V\) also intertwines the full \(I+3L\) actions on
\((\mathbb Z/9)^3\). Exhaustively, eight signed source orbits map to seven
signed quadratic-action orbits.

Thus the corresponding twelve-cell spaces have isomorphic deck-equivariant
\(\pi_3\)-modules but inequivalent orientation-free \(\pi_2\)-types. The
functor \(\Gamma\) can amplify, preserve, or erase distinctions. A global
theory must keep source, constructor, and observer as separate coordinates.

## 13. Unified meaning

The ten lineage readings of (42.2) are now unusually concrete:

| lineage | reading of the common object |
|---|---|
| poly complex | Laurent relation and syzygy matrices |
| factorization | Fitting thickness and determinant shadows |
| fold | global orientation descent and branch strata |
| ETP | typed relations and proofs among relations |
| EML/action | value, tangent, and quadratic action jets |
| equation systems | constraints with a complete first resolution |
| object-per-dimension | generators, relations, syzygies, quadratic residue |
| Work2 topology | actual finite \(\pi_1/\pi_2/\pi_3\) fragment |
| Whitehead \(\Gamma\) | universal quadratic transport |
| reflective discovery | obligated candidate-to-realization paths |

Reflective r5 implements nine loss-declared constructors and four composed
promotions. Algebraic \(\Gamma\)-transport and cellular
realization-plus-Whitehead form a discharged comparison square. CRT
restriction and gluing form a typed descent loop whose gluing precondition
is the sign-set intersection.

The common content is not one invariant. It is a typed network of exact
constructors, nonreflecting observers, descent conditions, and comparison
cells.

## 14. Evidence and live frontier

The promoted theorem has eighteen scoped parts and eighteen forbidden
extensions. All 108 adversarial attacks pass. A standard-library-only
clean room independently passes 74 checks without importing campaign
modules, invoking subprocesses or network access, or replaying old work.

The strongest live reopenings are:

1. dependence of full homotopy type on spherical attaching lifts;
2. a moduli stack whose inertia turns branch strata into ramification;
3. \(\pi_4\) and the next Postnikov invariant;
4. exponent-\(N^e\) divided-power transport;
5. groupoid-valued descent for nonrigid sign sets;
6. nonlinear branch-aware EML germs whose jets recover this ladder;
7. subcategories on which Fitting or \(\Gamma\) is conservative.

These are mathematical triggers, not frozen failures.

## References

- J. H. C. Whitehead, *Elements of Homotopy Theory*, Graduate Texts in
  Mathematics 61, Springer, 1978,
  [doi:10.1007/978-1-4612-6318-0](https://doi.org/10.1007/978-1-4612-6318-0).
- J. H. C. Whitehead, “A Certain Exact Sequence,” *Annals of Mathematics*
  52 (1950), 51–110,
  [doi:10.2307/1969511](https://doi.org/10.2307/1969511).

> **Freeze evidence, not ontology.**
