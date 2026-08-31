# Theory 38 — Presentation matrices, cellular resolutions, and the quadratic boundary

Status: promoted synthesis after Works 538–550. Date: 2026-08-31.

## 1. From one filler to a resolution

Theory 37 showed that one (3)-cell attached along (p(z)Sigma) presents
the Laurent module (R/(p)).  The successor question was whether the
complex can carry several independent identities, several fillers, and an
actual relation among those fillers without collapsing candidate data,
coefficient algebra, and topology into one state.

The answer is yes.  On a rank-two identity module, the (3)-cell attaching
maps form a presentation matrix.  A coefficient syzygy becomes a cellular
boundary only when an actual (4)-cell realizes it.  This yields the first
finite free-resolution fragment intrinsic to the typed complex.

The main result is the chain of structures

\[
\boxed{
\text{based face geometry}
\to\text{identity module}
\to\text{presentation matrix}
\to\text{Fitting support}
\to\text{cellular resolution}
\to\Gamma(\pi_2).}
\tag{38.1}
\]

The last arrow is a boundary, not an identification of linear and quadratic
data: resolving cellular (H_3) exposes rather than removes the Whitehead
quadratic layer.

## 2. Typed states through dimension four

The additive v4 format separates four states:

~~~text
absent 3-cell            no topological cell;
explicit null 3-cell     a cell with zero attaching vector;
coefficient syzygy       a kernel vector among existing 3-cell columns;
actual 4-cell            a topological realization of that syzygy.
~~~

It also records an ordered identity basis, canonical Laurent matrix entries,
the ordered (3)-cell basis, and a (4)-cell multiplier.  Laurent terms are
combined, zero coefficients removed, and exponents sorted.  A declared
syzygy is accepted only after its matrix product is recomputed as zero.

Thus object-per-dimension acquires an exact rule:

\[
\boxed{
\begin{array}{c|l}
2&\text{identity generators among face boundaries}\\
3&\text{relations/fillers among those identities}\\
4&\text{relations/fillers among the 3-cell attachments.}
\end{array}}
\tag{38.2}
\]

Dimension records relation degree; species, basis, and attachment state
record what is asserted there.  Thirty hostile v4 mutations verify these
distinctions without changing v1–v3 evidence.

## 3. The rank-two carrier

Use the same nested forest and alternate route as Theory 37,

\[
u\xrightarrow f m\xrightarrow g r,
\qquad h:u\to r,
\qquad x:r\to r,
\tag{38.3}
\]

but add a third copy of the relator:

\[
\partial A=fgxg^{-1}f^{-1},\qquad
\partial B=gxg^{-1},\qquad
\partial C=x.
\tag{38.4}
\]

At (u), two unfilled candidates are

\[
\Sigma_1=A({}^{f}B)^{-1},\qquad
\Sigma_2={}^{f}B({}^{fg}C)^{-1}.
\tag{38.5}
\]

Both based edge boundaries freely reduce to the identity, and their face
vectors are

\[
S_1=(1,-1,0),\qquad S_2=(0,1,-1).
\tag{38.6}
\]

The ordinary source profile is

\[
(b_2,b_1,b_0)=(2,1,1).
\tag{38.7}
\]

The two (H_2) directions are the candidates, while (H_1) is the
independent alternate route.

## 4. Survival beyond Peiffer coherence

Put (R=\mathbb Z[z,z^{-1}]).  A crossed-module witness which retains the
full deck action is

\[
0:R^3\longrightarrow\langle z\rangle,
\tag{38.8}
\]

where (R^3) is additive and (z) shifts Laurent exponents.  Send (x) to
the identity and (A,B,C) to the standard basis.  Universal Peiffer words
map to zero, whereas the candidates map to (S_1,S_2).

If (aS_1+bS_2=0), the first coordinate gives (a=0) and the third gives
(b=0).  Hence the complete Laurent orbit of both classes survives, and

\[
\boxed{
\ker[1\ 1\ 1]
=RS_1\oplus RS_2\cong R^2.}
\tag{PMR-1}
\]

This is stronger than ordinary independence: it detects every finite deck
combination after the Peiffer quotient.

## 5. Forest-order coherence becomes matrix coherence

Three legal contractions were compared:

\[
f\text{ then }g,\qquad g\text{ then }f,
\qquad\{f,g\}\text{ directly}.
\tag{38.10}
\]

They agree before free reduction on the rooted faces, both identity words,
the basis (S_1,S_2), every Laurent matrix entry, the coefficient syzygy,
the actual (4)-cell, its multiplier, and ten tested deck translates.  The
residual loop has compatible sections

\[
g^{-1}f^{-1}h,\quad g^{-1}h,\quad f^{-1}h,\quad h.
\tag{38.11}
\]

Orientation reversal acts entrywise by

\[
z\longmapsto z^{-1}.
\tag{38.12}
\]

For example (2-zmapsto2-z^{-1}).  Applying the involution twice restores
the full coefficient archive.  No path letters are commuted, and the
directed nonunit control is never inverted.

This promotes a scoped forest theorem: legal contraction order is
irrelevant for this frozen invertible forest when the complete based typed
pushforward is retained.

## 6. Universal-cover chain convention

At the root,

\[
\langle x,z\mid A:x,B:x,C:x\rangle,
\qquad\pi_1=\langle z\rangle\cong\mathbb Z.
\tag{38.13}
\]

The first boundaries are

\[
d_1=\begin{pmatrix}0&z-1\end{pmatrix},\qquad
d_2=\begin{pmatrix}1&1&1\\0&0&0\end{pmatrix}.
\tag{38.14}
\]

The identity-basis embedding in the face module is

\[
B=\begin{pmatrix}1&0\\-1&1\\0&-1\end{pmatrix}.
\tag{38.15}
\]

If a (2\times n) presentation matrix (P) gives the (3)-cell
coordinates in the identity basis, then the cellular boundary is

\[
\boxed{d_3=BP.}
\tag{38.16}
\]

Keeping (B) separate from (P) prevents a silent row/column or basis
convention change.

## 7. The principal redundant family

Let (p\ne0) and

\[
P_p=p\begin{pmatrix}1&0&1\\0&1&1\end{pmatrix}.
\tag{38.17}
\]

It attaches along (pS_1,pS_2,p(S_1+S_2)).  Since (R) is a domain,

\[
\ker P_p=R(-1,-1,1),\qquad
\operatorname{coker}P_p\cong(R/(p))^2.
\tag{38.18}
\]

An actual (4)-cell is attached by

\[
d_4(1)=(-1,-1,1).
\tag{38.19}
\]

The products (d_1d_2,d_2d_3,d_3d_4) vanish, and

\[
0\longrightarrow R\xrightarrow{d_4}R^3
\xrightarrow{P_p}R^2\longrightarrow(R/(p))^2\longrightarrow0
\tag{PMR-2}
\]

is exact.  Before the (4)-cell, (H_3=R(-1,-1,1)); afterward
(H_4=H_3=0), while

\[
H_2(\widetilde X)=\pi_2(X)=(R/(p))^2.
\tag{38.21}
\]

The signed maximal minors are (p^2,p^2,-p^2), so

\[
\operatorname{Fitt}_0=(p^2),\qquad
\operatorname{Fitt}_1=(p),\qquad
\operatorname{Supp}=V(p).
\tag{38.22}
\]

This lifts the scalar factorization law of Theory 37 to a matrix
presentation while retaining the same divisor support.

## 8. The mixed arithmetic–monodromy resolution

Put (q=z-1) and consider

\[
H=\begin{pmatrix}2&q&0\\0&2&q\end{pmatrix}.
\tag{38.23}
\]

Its coefficient syzygy is

\[
s=(q^2,-2q,4)^T,
\qquad Hs=0.
\tag{38.24}
\]

It generates the full kernel.  From (2a+qb=0), primality of (q) gives
(a=qt), hence (b=-2t).  The second equation gives (qc=4t), so
(t=qu) and ((a,b,c)=us).

Attaching an actual (4)-cell along (s) yields

\[
0\longrightarrow R\xrightarrow{s}R^3
\xrightarrow{H}R^2\longrightarrow M\longrightarrow0,
\qquad M=\operatorname{coker}H.
\tag{PMR-3}
\]

Again (H_4=H_3=0), but (M\ne0).  Its determinantal invariants are

\[
\operatorname{Fitt}_1(M)=(2,q),\qquad
\operatorname{Fitt}_0(M)=(4,2q,q^2)=(2,q)^2.
\tag{38.27}
\]

Therefore

\[
\boxed{\operatorname{Supp}M=V(2,z-1).}
\tag{PMR-4}
\]

This is a codimension-two arithmetic–monodromy intersection.  Although
(2) and (q) have gcd (1), ((2,q)) is proper because (R) is not a
Bézout domain:

\[
R/(2,z-1)\cong\mathbb F_2.
\tag{38.29}
\]

Reducing (H) at this point gives the zero matrix and a two-dimensional
cokernel.  Gcd reasoning, a root set alone, or separate valuations would
all lose the joint support.

## 9. Specialization sees action depth and nonflat defects

Let (z) act on an (n)-dimensional field space (V) by an invertible
operator (T), and put (A=p(T)).  The principal matrix sends

\[
(u,v,w)\longmapsto(A(u+w),A(v+w)).
\tag{38.30}
\]

After the (4)-cell,

\[
\boxed{
H_4=0,\qquad
H_3=(\ker p(T))^2,\qquad
H_2=(\operatorname{coker}p(T))^2.}
\tag{PMR-5}
\]

Thus the matrix resolution detects generalized (p)-primary action modes
twice.  Jordan probes distinguish (z-1) from ((z-1)^2).

The mixed ordinary augmentation is more singular:

\[
H(1)=\begin{pmatrix}2&0&0\\0&2&0\end{pmatrix},\qquad
d_4(1)=(0,0,4)^T.
\tag{38.32}
\]

Consequently

\[
H_4=0,\qquad H_3=\mathbb Z/4,
\qquad H_2=(\mathbb Z/2)^2.
\tag{PMR-6}
\]

Over (R), (H_3) was zero.  The new class is a concrete nonflat
base-change defect.  Among seven finite field fibers, every tested fiber is
exact in degrees (2)–(4) except characteristic (2) with deck
eigenvalue (1).  At that point both (H) and (d_4) vanish and

\[
(\dim H_4,\dim H_3,\dim H_2)=(1,3,2).
\tag{38.34}
\]

Cells persist under specialization; their boundaries can lose rank.

## 10. Resolving cellular (H_3) exposes a quadratic (pi_3)

For the integral simply connected universal cover (Y), Whitehead's
low-degree exact sequence is

\[
H_4(Y)\longrightarrow\Gamma(\pi_2Y)
\longrightarrow\pi_3Y\longrightarrow H_3(Y)\longrightarrow0.
\tag{38.35}
\]

Here (Gamma) is the universal quadratic functor; see
[J. H. C. Whitehead, *A Certain Exact Sequence* (1950)](https://doi.org/10.2307/1969511).
This is an integral homotopy statement, not a rule for arbitrary coefficient
fibers.

For both displayed resolutions, (H_4(Y)=H_3(Y)=0).  Hence

\[
\boxed{\pi_3(X)\cong\Gamma(\pi_2(X)).}
\tag{PMR-7}
\]

The distinction is decisive.  In the principal (p=2) lane,

\[
\pi_2=(\mathbb F_2[z,z^{-1}])^2
\tag{38.38}
\]

contains (mathbb Z/2) as an abelian retract.  Functoriality retains this
retract under (Gamma), and
(Gamma(\mathbb Z/2)\cong\mathbb Z/4).  Therefore

\[
\boxed{H_3(\widetilde X)=0\quad\text{but}\quad\pi_3(X)\ne0.}
\tag{PMR-8}
\]

The (4)-cell kills the linear cellular syzygy; it does not erase quadratic
composites of surviving (2)-spheres.

For the mixed matrix the conclusion is presently

\[
\pi_3\cong\Gamma(M),
\qquad M=\operatorname{coker}H,
\tag{38.40}
\]

with (Gamma(M)) not yet computed.  This is a precise successor problem,
not a guessed vanishing.

## 11. The supported aspherical lane

If (p) is a Laurent unit, (p=\pm z^k), then the principal matrix is
surjective and (pi_2=0).  The full universal cover has zero reduced
homology in every degree and is simply connected.  Hurewicz induction and
Whitehead's theorem give

\[
\widetilde X\simeq *,
\qquad X\simeq K(\mathbb Z,1)\simeq S^1.
\tag{PMR-9}
\]

This is the only promoted asphericity lane.  Every nonunit principal lane
has nonzero (pi_2); the mixed lane has the nonzero module (M).

## 12. Consequences across the unified lineages

### Poly complex

The face module no longer merely evaluates a polynomial.  It supplies the
basis in which higher attachments become matrices, so scalar factorization
extends to determinantal invariants.

### Fold

The fold is a semilinear morphism of a finite resolution fragment.  It
transports generators, matrices, syzygies, actual fillers, deck action, and
orientation—not only final values.

### ETP

(S_1,S_2) are independent proof ambiguities.  The three (3)-cells are
higher identifications, their syzygy is a relation among identifications,
and the (4)-cell is a coherence-of-coherences.  Coefficients remain an
adapter; proof constructors are not declared to be Laurent scalars.

### EML/action

The scalar filter (p(T)) becomes a coupled system (H(T)).  Stable
alternatives are classified by kernels and cokernels of a matrix polynomial,
including generalized eigenspaces and an exceptional arithmetic–spectral
intersection.

### Factorization, primes, valuations, and roots

Fitting ideals replace a single annihilator.  The support
(V(2,z-1)) proves that arithmetic primes and deck roots must be intersected.
Separate valuations or root sets do not determine a height-two ideal.

### Object-per-dimension

The 2/3/4-cell hierarchy is now an actual resolution hierarchy.  It gained
its strongest concrete evidence so far, while species and attachment state
remain essential.

### Crossed complexes and homotopy

The crossed-module identity module feeds a cellular free resolution, and
the resolved linear layer feeds Whitehead's quadratic functor.  This is the
first explicit passage in the project from Peiffer coherence to a computed
boundary of the (3)-type.

## 13. Nonreflection and the discovered boundary

Thirteen observers share the carrier, but nine collision panels show that
none reflects it.  In particular:

- a coefficient syzygy and an attached (4)-cell have the same matrix and
  Fitting ideals but different cellular (H_3);
- (p=1) and (p=z) have the same aspherical homotopy type but different
  typed coefficients;
- principal (p=2) and mixed augmentation share ordinary
  ((\mathbb Z/2)^2) in (H_2), but only the latter has
  (mathbb Z/4) in (H_3);
- root (z=1) alone misses characteristic (2);
- equal cell counts miss divisor versus codimension-two support.

Thirty-six boundary attacks preserve the scoped theorems and expose one
constructive format boundary: v4 accepts an additional isolated vertex.
The connected-carrier theorem therefore does not follow from format
validation alone.  V4 is not changed; a v5 reopening should add explicit
component declarations and componentwise identity bases.

## 14. Promoted theorem family

The attacked claims are:

1. typed state separation through dimension four;
2. rank-two Peiffer survival and Laurent generation;
3. legal forest-order transport of the full typed resolution;
4. the principal free-resolution and Fitting family for nonzero (p);
5. the mixed arithmetic–monodromy resolution and support;
6. action specialization and explicit base-change defects;
7. the Whitehead quadratic boundary and (p=2) nonvanishing control;
8. Laurent-unit asphericity;
9. adapter compatibility without reflection or ontology collapse.

Nine sealed inputs and twenty independent standard-library calculations
reconstruct the decisive algebra without importing campaign modules.

## 15. Successor frontier

The highest-value next problem is now sharply localized:

\[
\boxed{
M=\operatorname{coker}
\begin{pmatrix}2&z-1&0\\0&2&z-1\end{pmatrix}
\quad\Longrightarrow\quad
\Gamma(M),\ \pi_3,\ \text{and the resulting }3\text{-type}.}
\tag{38.41}
\]

A discovery-driven successor should combine four probes:

1. compute or bound (Gamma(M)) after localization and completion at
   ((2,z-1)), then compare with integral descent;
2. construct explicit quadratic/Whitehead products of the two spherical
   generators and test their deck action;
3. generalize the matrix transport theorem from the frozen two-edge forest
   to arbitrary finite invertible forests without commuting path order;
4. design additive v5 component indexing and test whether disconnected
   carriers decompose or couple through higher cells.

The first two attack the new mathematical core; the latter two test how far
the carrier geometry can transport it.  Fitting ideals, roots, valuations,
and field fibers should remain probes, not replacements for the integral
quadratic module.

> **Freeze evidence, not ontology.**
