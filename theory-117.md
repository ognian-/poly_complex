# Theory 117 -- Presentation-Invariant Points and Incidence Residuals

Status: scoped theorem synthesis; independent closure pending.
Date: 2026-09-11. Works 3015--3070.

## 1. Governing result

Theory 116 identified the marked relative presentation as the carrier of
higher-rank excess.  Theory 117 determines what makes that carrier intrinsic
and how its information propagates across dimensions:

\[
\boxed{
\begin{minipage}{0.86\linewidth}
An arranged computation has invariant meaning only after its selected point
descends through the native presentation groupoid.  When an observer, fold,
or dimensional projection forgets arrangement, the lost information is
carried by a typed residual object on the next incidence rank, together with
its relative history.
\end{minipage}}
                                                               \tag{117.41}
\]

This is an observer-resolution theorem, not an assertion that every residual
lives in one universal category.  Coherent, DG-quotient, coderived, formal,
pro, graded, and metric receivers can be jointly separating without being
equivalent.

## 2. Theorem 117.A -- pointedness must respect the native groupoid

For (R=\mathbb Q[t]_{(t)}), compare

\[
 Q_{1,3}=R/(t)\oplus R/(t^3),\qquad
 Q_{2,2}=R/(t^2)\oplus R/(t^2).
\]

The canonical nilpotent (t)-actions have power-rank profiles

\[
 (4,2,1,0)\quad\hbox{and}\quad(4,2,0),               \tag{117.42}
\]

so their Jordan/Smith partitions are recovered.  Every ordinary positive
power trace is zero and both characteristic polynomials are (X^4).  A
diagonal Smith matrix can distinguish the pair only after source and target
are identified.  Independent left/right basis changes of a lattice arrow do
not descend to conjugacy, so that endomorphism is not canonical.

The native arrow and cokernel repair the input.  The augmented square-zero
algebra (R\oplus Q_{\mathbf a}) recovers (Q_{\mathbf a}) as its intrinsic
augmentation ideal.  Filtered relative degree-zero Hochschild data recovers
the module, while the derived tensor word has cyclic exponents

\[
 (1,1,1,3)\quad\hbox{versus}\quad(2,2,2,2),           \tag{117.43}
\]

and total sizes six versus eight in both relevant derived degrees.  Campbell
et al. supply a source-native coefficiented THH/TR target for twisted
endomorphisms, but a presentation-invariant lift of the native arrow into
that target was not constructed.  Pointed cyclotomic Smith recovery remains
open.

## 3. Theorem 117.B -- quotient and curvature retain complementary wall data

For

\[
 B_2=\mathbb Q[t,x,y]/(x^2,xy-ty^2),\qquad B_3=B_2/(y^3),
\]

normal form gives the exact identity

\[
 \operatorname{Ann}_{B_2}(y^3)=(t^2,x-ty).             \tag{117.44}
\]

A finite DG microreceiver contains `Ann`, (J=(y^3)), (B_3), multiplication
by (y^3), and finite bar stages.  Quotienting by its full perfect
subcategory in Drinfeld's sense kills the marked perfect cone but sends the
two exact sequences to

\[
 J\simeq \operatorname{Ann}[1],\qquad
 B_3\simeq J[1],\qquad B_3\simeq\operatorname{Ann}[2]. \tag{117.45}
\]

Coherent/Cauchy history retains the sequences before this quotient loss.

The coherent factorization

\[
 B_2\xrightarrow{y}B_2\xrightarrow{y^2}B_2
\]

is legal for (W=y^3) over the coherent nonregular base.  On the zero fibre,
its even and odd homology modules are

\[
 \mathbb Q[t]\{x-ty\},\qquad \mathbb Q[t]\{x\}.        \tag{117.46}
\]

Thus parity sees the relation (x-ty), while formal support sees the
annihilator (t^2).  The finite factorization is compact; any new
derived-second-kind information must come from noncompact history, not the
word “coderived” alone.  The special (t=0) base change is nonflat, so no
ordinary fibre calculation is promoted to derived base change.  No direct
classical HMF or singularity-category equivalence is claimed.

## 4. Theorem 117.C -- bivariate residuals require transition-aware typing

Rees, HKR, Nygaard, bar, Tor, and pro-stage degrees are six distinct axes.  A
smooth polynomial control gives independent Rees and HKR directions rather
than an identification.

For the nodal normalization conductor powers, the stage residual

\[
 \Delta_r=\operatorname{coker}(A/I^r\to B/J^r)\cong\mathbb Q
                                                               \tag{117.47}
\]

is the constant-term difference and all transition maps are identities.
Crossing it externally with the computed Tor pattern gives a genuine vector-
space grid: every even homological row is (mathbb Q) and every odd row is
zero.  Finite interchange holds for this separable constant grid.

It does not follow in general.  In the triangular grid
(V_{r,n}=\mathbb Q) for (n\le r), each row tower is surjective and
Mittag--Leffler, but inverse limit of row sums is a product, whereas the sum
of coordinatewise limits is a direct sum.  Thus ML alone does not license an
unbounded limit/realization interchange.  Likewise, the parity/formal grid
has two nonzero towers but zero Euler fold.

## 5. Theorem 117.D -- normal-crossing excess packet

Let (S=\mathbb Q[t,u]_{(t,u)}) and

\[
 M_s=S/(t^a)\oplus S/(u^b),\qquad M_c=S/(t^au^b).
\]

They have the same zeroth Fitting ideal and divisor
(a[t]+b[u]), but

\[
 \operatorname{Fitt}_1(M_s)=(t^a,u^b),\qquad
 \operatorname{Fitt}_1(M_c)=S.                            \tag{117.48}
\]

The standard ideal square supplies

\[
 0\to M_c\to M_s\to C_{a,b}:=S/(t^a,u^b)\to0.             \tag{117.49}
\]

The genuine bifiltration is strict on this sequence.  (C_{a,b}) is the
canonical codimension-two rectangle of length (ab), and its support ideal
is the higher Fitting ideal of (M_s).  Ordinary Smith form already fails for
the row `[t u]`, because ((t,u)) is not principal.  The positive replacement
on this normal-crossing family is divisor plus intersection object plus
extension, not one exponent list.

Metric shadows acquire incidence meaning: (a+b) is boundary perimeter and
(ab) is intersection area.  Together they recover the unordered branch
orders as roots of (z^2-(a+b)z+ab).

## 6. Theorem 117.E -- reflective compression with resolution guards

The frozen deck added 52 answer-free signatures to the global grammar.
Bounded search retained 306 routes across H1--H24.  Native adjudication kept
all positive, negative, separating, and open dispositions and promoted
exactly four guarded macros:

```text
DescendPointThroughPresentationGroupoid
ResolveWallByComplementaryReceivers
BuildSeparableResidualGrid
MaterializeNormalCrossingIntersectionResidual.
```

No pointed-cyclotomic, universal-interchange, or universal two-dimensional
classification macro was promoted.  Lean proves the finite algebraic spine;
an independent standard-library reconstruction verifies the hostile panels,
source hashes, receipts, commits, and search digests.

## 7. Consequences for the unified lineages

- **Poly** gains presentation ports, higher Fitting support, and exact
  incidence objects.
- **Factorization** gains a legal coherent nonregular receiver whose parity
  is complemented by formal support.
- **Fold** gains presentation, quotient, and graded residual forms with
  calculable information loss.
- **ETP** gains a genuine two-directional incidence geometry and typed
  multiparameter attachments.
- **Object-per-relative-dimension** places divisor, intersection object,
  extension, and coherence on successive ranks.
- **Work2** contributes cones, exact sequences, quotient shifts, pro towers,
  and higher coherence.
- **Metrics** become elementary-symmetric shadows of incidence ranks.
- **EML** gains a strict compilation guard: lazy analytic refinement may not
  erase branch, point, coefficient, or presentation data required later.

The common carrier is now

\[
 (\text{presentation groupoid},\text{selected object},
  \text{relative history},\text{observer resolution},
  \text{incidence residuals},\text{interchange/source guards}). \tag{117.50}
\]

## 8. Retained frontier

Open are presentation-invariant pointed cyclotomic descent, the noncompact
bar/IndCoh comparison, an absolute-to-coderived selected-object theorem, a
Tor-corrected special wall fibre, categorical pro/Tor comparison, a positive
bounded interchange theorem, multiparameter Hochschild/cyclotomic structure,
and a multibranch intersection-poset excess calculus.  These are atlas
frontiers, not implied corollaries.

> **Freeze evidence, not ontology.**
