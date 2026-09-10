# Theory 113 -- Jointly Faithful Spectral Receivers

Status: scoped theorem synthesis. Date: 2026-09-10. Works 2799--2862.

## 1. Governing result

Theory 113 tests whether one universal receiver can replace the collection of
polyhedral, spectral, real-topological, higher-incidence, and derived
semantics.  The answer is more useful than either a yes or a no:

\[
 \boxed{\text{the universal object is a typed passage with its relative
 receiver, not one coefficient algebra.}}
\]

For a rich object \(X\), a coarse receiver \(q:X\to Y\), and a residual
receiver \(r:X\to Z\), the useful comparison is

\[
 X\xrightarrow{(q,r)}Y\times Z.                         \tag{113.1}
\]

On every frozen panel below, the pair is jointly separating although the
coarse component is not.  The category containing \(Z\) changes with the
problem; that type difference is mathematical information.

## 2. Spectral Yoneda is oscillation, not a canonical Dirac

For a unital C-star algebra \(A\), take every bounded star representation
\(\pi:A\to B(H)\) and every self-adjoint contraction \(T\).  For
self-adjoint \(a\), set

\[
 L_{SY}(a)=\sup_{\pi,T=T^*,\|T\|\le1}\|[T,\pi(a)]\|.
\]

### Theorem 113.A

\[
 L_{SY}(a)=\operatorname{diam}\sigma(a)
 =2\operatorname{dist}(a,\mathbb R1).                  \tag{113.2}
\]

Its kernel is exactly the scalars, and its state metric is half the dual norm
distance.  Thus on \(\mathbb C^m\) it is total variation; on \(M_2\) it is
half the Bloch-sphere chord metric.

The entire pointed-probe fibration transports across the nontrivial Kähler
path presentation pair with redundant generator \(c=ba\).  This closes that
decorated pair.  It does not close arbitrary Conjecture 5.8.

There is also a structural no-go.  Naturality under all intertwiners and
countable amplifications forces an algebraically natural bounded probe into
the commutant; a natural compact-resolvent choice fails because amplification
gives every resolvent singular value infinite multiplicity.  Spectral Yoneda
is therefore a Grothendieck fibration of pointed probes, not a canonical
section of Dirac operators.

This sharpens the role of Connes reconstruction.  A Dirac, grading, reality,
orientation, and finiteness structure cannot be recovered merely by asking
for a natural operator over every representation.  Such geometry is extra
pointed data, with its axioms separately checked.

## 3. The real n=14 receiver

Using \(Cl_n=Cl_{0,n}\), the low Atiyah--Bott--Shapiro quotients are

\[
 \mathbb Z/2\{\eta\},\qquad \mathbb Z/2\{\eta^2\}.
\]

Explicit representatives are the one-dimensional symbol \(c_1(x)=x\) and

\[
 c_2(x,y)=\begin{pmatrix}x&y\\y&-x\end{pmatrix},
 \qquad \det c_2=-(x^2+y^2).                            \tag{113.3}
\]

They realize the three-coordinate row
\((\eta^2,\eta,\eta)\), assemble over fourteen labels, and descend to three
coinvariant real classes.  Complexification kills all three.

### Theorem 113.B

For \(A=\mathbb Z^2\oplus\mathbb Z/2\) and
\(B=(\mathbb Z/2)^3\), the unrestricted ordinary target
\(H^3(K(A,1);B)\) has twelve binary coordinates.  Wedge/product factor
restrictions, cohomological dimension, and instability reduce the actual
ordinary two-type class to zero.  Nevertheless the stable Picard coherence

\[
 Sq^2(\eta)=\eta^2                                      \tag{113.4}
\]

is nonzero.  The ordinary two-type splits while the stable infinite-loop
structure does not.  Higher Postnikov rows and a global real spectral
attachment remain open.

## 4. AdjUX cannot realize in frozen Work2

At the fourteen addressed shells, the walking adjunction has relative chain
complex

\[
 \mathbb Z^{14}\xrightarrow{I_{14}}\mathbb Z^{14},
\]

whereas the historical Work2 fragment has

\[
 0\longrightarrow\mathbb Z^{14}.
\]

### Theorem 113.C

A cellular shadow fixing the fourteen two-boundaries would have to satisfy

\[
 I_{14}=0.                                               \tag{113.5}
\]

Hence the demanded boundary-preserving pseudofunctor is obstructed.  The
first relative Kan obstruction is the unimodular identity in
\(\operatorname{Hom}(\mathbb Z^{14},H_2(W,\partial W))\), detected
coordinatewise by the private-chord basis.

Two repairs now have exact types.  The free completion adjoins fourteen
fillers and admits the initial lift; it is not historical Work2.  The quotient
shadow kills all fourteen cycles and closes; it is not faithful.  KK,
correspondence, and endpoint JLO classes can likewise close after forgetting
incidence.  JLO transgression retains analytic path data, but cannot create a
missing cell.

## 5. Derived spectral categories see a flat lci wall

For a finite augmented algebra, define the packet

\[
 \mathfrak S_N(R)=
 (\operatorname{Perf}_{dg}(R),\mathcal D_{sg,dg}(R),B_{\le N}(R),
 d+d^\dagger,\operatorname{Tr}D^{2j},L_{R/k},
 \operatorname{Tor}^R(k,k),R_{C^*}).                   \tag{113.6}
\]

The bar complex and dg fields are functorial; the adjoint and its finite
spectral moments depend on the chosen basis and inner product.  This packet is
not called a Connes spectral triple.

The Theory 112 nonflat Artin pair has Betti sequences \(n+1\) and \(2^n\).
Theory 113 adds two exact flat tests.  The stronger constant-Hilbert-function
family is

\[
 B=\mathbb Q[t,x,y]/(x^2,xy-t y^2,y^3),                \tag{113.7}
\]

free on \(1,x,y,y^2\).  It is generically a two-quadric complete
intersection and specially the non-lci fibre
\(\mathbb Q[x,y]/(x^2,xy,y^3)\).  Its residue growth jumps from \(n+1\) to
\(2^n\), while its length and Hilbert function remain constant.

The prospectively frozen rank-three test is

\[
 C=\mathbb Q[t,x,y]/(x^2-t y,xy,y^2),                  \tag{113.8}
\]

free on \(1,x,y\), generically \(\mathbb Q(t)[x]/x^3\), and specially the
two-generator square-zero algebra.

### Theorem 113.D

The normalized bar differential commutes strictly with specialization.  For
(113.7), the cutoff-two based Hodge moments are

\[
 \operatorname{Tr}D_t^2=40+32t^2,
 \qquad
 \operatorname{Tr}D_t^4=80+160t^2+88t^4.              \tag{113.9}
\]

The reduced C-star point is constant, but cotangent perfection and minimal
Tor growth detect the lci wall.  Flatness therefore does not imply constancy
of derived singularity type.

## 6. The unified lineage picture

### Theorem 113.E

Poly, fold, ETP, EML, factorization, Work2, and object-per-dimension now have
specific complementary roles:

- poly gives exact incidence matrices, polynomial identities, and monic
  flatness certificates;
- fold packages a coarse image with the fibre it would otherwise lose;
- ETP types receiver operations without forcing a common coefficient object;
- EML gives lazy analytic scalar refinement and derivative macros, with
  domain and branch guards;
- factorization localizes the stage where kernel, quotient, completion,
  coefficient change, or derived reduction loses data;
- Work2 tests whether semantic equality reflects actual higher incidence;
- object-per-dimension places data by relative attachment rank rather than
  one absolute geometric dimension.

The common law is diagrammatic: relative receivers compose when their
variance, domain, coefficient, and realization types compose.  There is not
yet one universal residual-transfer functor covering all categories.

## 7. Reflective discovery

Thirty-two new rules extend the grammar from 1,651 to 1,683 productions.
Prospective search retained 38,112 candidates over twelve frozen questions.
Native score-free review recovered the scoped theorems, exposed the stricter
rank-three obligation, retained four negative/open results, and rejected the
Horn spectral homonym.

The search mechanism is now practically useful as a visibility layer.  It is
not a proof engine: every promotion in this theory is backed by a native
argument, source contract, exact computation, or formal certificate.

## 8. Boundary of the theorem

Theory 113 does not prove global Kähler Conjecture 5.8, provide a canonical
Dirac over every representation, realize the full n=14 object by a real
spectral triple, add source-native Work2 fillers, make finite Hodge moments
basis-free derived invariants, or establish a universal residual algebra.

What it does prove is stronger connective tissue: each apparent collision
between semantic levels is now either an exact equivalence or an exact loss
with a typed receiver.  That turns previously vague unification into a
computable and falsifiable program.

> **Freeze evidence, not ontology.**
