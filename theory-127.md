# Theory 127 -- Gorenstein complements, operadic DAG recovery, and trace--cotrace relift

Status: scoped synthesis. Date: 2026-09-12.

## Theorem 127.A -- Canonical Gorenstein complement

Let (R=K[x_1,\ldots,x_6]/(x_1^6,\ldots,x_6^6)), with its coefficient-
complement Macaulay pairing into (R_{30}\), and let (P\in R_{15}\) be the
alternating Fermat residue tensor over (K=\mathbf Q(\zeta_{14})\).  The two
multiplication maps

\[
P:R_7\longrightarrow R_{22},\qquad P:R_8\longrightarrow R_{23}
\]

have rank 144.  Their adjointness therefore induces a canonical perfect
pairing

\[
K_7:=\ker(P:R_7\to R_{22})
\quad\times\quad
C_7:=\operatorname{coker}(P:R_8\to R_{23})
\longrightarrow R_{30},
\]

with dimensions (612\times612\).  Descending kernel pivots and complementary
monomials give explicit dual bases at 29 and 43 and over
\(\mathbf Q(\zeta_{14})\); the construction is (S_3\)-covariant.  A single
\(\mathbf Q\)-basis is ill typed because (P\) is not rational over
\(\mathbf Q\).  No arbitrary linear complement is promoted.

## Theorem 127.B -- Complementary Hessian transport

Macaulay duality canonically identifies

\[
Q_{22}^{\vee}=\ker(P:R_8\to R_{23})
\]

and curries the finite Hessian as
\(\bar H:K_7\to C_7\otimes Q_{22}\).  Over both good primes its full response
has raw rank 723, quotient rank 579, curried rank 420, and radical 192.  Its
output-dual kernel has dimension 438.  On the object lift domain
\(L_{588}\subset K_7\), the corresponding ranks are 687, 543, and 396, with
output-dual kernel 474.  The conormal \(\operatorname{Ann}_{C_7}(L)\) has
dimension 24, and the restriction loses exactly 36 output directions.

These are finite algebraic response statements.  They do not identify the
map with an analytic period-map or Kuranishi Hessian.

## Theorem 127.C -- Free-operad recovery and the copy separator

For the ordered signature with one nullary constant and one binary EML gate,
the pinned nine-axiom expression-tree theorem recovers the free
nonsymmetric operad.  Direct enumeration through four vertices gives exact
counts

\[
1,2,4,12,40,
\]

hence 59 canonical tree indexes; all 4,603 bounded associativity tests pass.
The shared term \(E(E(I,C),E(I,C))\) has seven tree occurrences but four
hash-consed DAG nodes.  A free operad does not provide fanout: a typed
diagonal/comonoid, cartesian operad, Lawvere theory, or PROP-like wiring
adapter is additional structure.

## Theorem 127.D -- Guarded folded EML DAGs

For (U=E(a,b)\) and (F=E(U,U)\) at ((a,b)=(0,1)\), the tree and shared DAG
agree in value and guarded domain.  Over \(\mathbf Q[e]\),

\[
\nabla F=(e-1)(1,-1),\qquad
\operatorname{Hess}F=
\begin{pmatrix}2e&-(e+1)\\-(e+1)&2e\end{pmatrix},
\]

whose determinant (3e^2-2e-1\) is nonzero.  Thus the second jet has rank two
and zero radical.  Occurrence provenance survives sharing.  A hostile pair
of ambient subterms collides after diagonal pullback through order two but is
separated by its ambient jets and domain keys; logarithm deck shifts further
force branch sheet into the fold key.  Value equality alone never authorizes
hash-consing.

## Theorem 127.E -- Finite trace--cotrace relift

For (S=M_2(\mathbf F_5)\), the commutator quotient (HH_0(S)\) and center
\(HH^0(S)\) are both one-dimensional.  Exhaustive matrix tests establish
cyclic trace, conjugation invariance, the Morita dual-pair triangles, and

\[
\operatorname{Tr}((\lambda I)\phi)=\lambda\operatorname{Tr}(\phi)
\]

in all 3,125 interplay cases.  The same dual-basis formula formally relifts
through the 612-dimensional Gorenstein pair.  For upper-triangular
\(T_2(\mathbf F_5)\), however, \(\dim HH_0=2\) and \(\dim HH^0=1\).  Hence
trace/cotrace supply a guarded shadow--coshadow pairing, not a natural direct
identification for all algebras.

## Theorem 127.F -- Joint occurrence--trace cell

The occurrence diagonal \(\delta=(1,1)^T\) and outer EML response
\(r=(t,-1)\) form a rank-one rectangular cyclicity square:

\[
\operatorname{tr}(\delta r)=r\delta=t-1.
\]

It survives an explicit two-coordinate Gorenstein relift and the finite
trace--cotrace comparison.  The chosen coordinates are neither intrinsic nor
\(S_3\)-equivariant.  Equal trace is nonfaithful, and a Hessian is not an
endomorphism without extra self-duality.  Seven guarded adapters are
promoted; five tempting casts are rejected.

## Theorem 127.G -- Derived cube receiver obstruction

For the eight Fermat planes indexed by a three-cube, Hamming-distance-one
pairs meet cleanly in lines with global off-diagonal Ext dimensions
\((0,2,0,3,0)\); distance-two pairs contribute one Ext2 class, and
distance-three pairs are disjoint.  After parity shifts, the alternating
direct sum has total Ext dimensions

\[
(32,0,300,0,60).
\]

Its off-diagonal degree-zero radical is square-zero of dimension 24 and
splits into two 12-dimensional symmetry packets.  This numerically matches
\(K/L\) and its Gorenstein conormal, but no natural map among them is known.
Ext1 vanishes, so this associated graded supplies no Maurer--Cartan gluing;
its 216-dimensional diagonal and 300-dimensional full Ext2 receivers are
both too small to carry a rank-543 linear response.  The negative statement
applies to this tested object, not every perfect complex.

## Theorem 127.H -- Reduced type-B formal germs

For each of the three factor pairs and primes 29 and 43, the 120-by-73
transverse-slice Jacobian has rank 73.  Explicit maximal-minor residues are

\[
24,5,5\pmod {29},\qquad 37,6,6\pmod {43}.
\]

The sliced completed local ring is the ground field and the unsliced ring is
the single reciprocal factor-scaling orbit (k[[s]]\).  Field extension and
orbit symmetry therefore make all 45 type-B geometric germs reduced, with no
other local branch through them.  Remote components and global closure
incidences remain unclassified.

## Theorem 127.I -- Exact angular decomposition and zero elevator

On (Y=\mathbf P^1\times\mathbf P^1\), the compact angular cycle is the tame
boundary of

\[
\left\{\frac{st-1}{t-s},\frac{s-1}{s+1}\right\}
\]

up to the residual component \((s=-1,-1)\).  Consequently its class is
decomposable of order dividing two and vanishes after inverting two.  The
basepoint-free map

\[
[s_0:s_1],[t_0:t_1]\longmapsto
[s_0t_0+s_1t_1:s_0t_1:s_1t_0]
\]

constructs a proper flat codimension-three universal-line correspondence to
a fixed Fermat plane.  It sends the angular class to \([P,-1]\), which extends
over the constant family and has zero ordinary localization boundary.  Thus
the typed elevator exists, but this source cannot produce the required
nonzero rational external cycle.

## Theorem 127.J -- Full coupled discriminant boundary

For the coupled family, the critical Jacobian determinant factors as

\[
\frac{49}{5}(x^6-z^6)^2,
\]

and the full reduced base discriminant is

\[
t_1t_2(t_2^6-t_1^6)=0.
\]

It has eight lines over the algebraic closure.  Their common origin is not
SNC, while one blowup makes the total reduced transform SNC.  Treating the
eight dependent equations as coordinates on \(\mathbf A^8\) is invalid.
The central rank-36 projector remains defined on the special fiber, but no
horizontal extension across the six new meridians or resolved total-space
descent has been constructed.

## Theorem 127.K -- Reflection and assurance

Thirty-five typed schemas split into 21 native or exact-negative rules and
fourteen open requests.  Twenty-one rules fire.  Search retains twelve
multi-input candidates, led by the three 24-dimensional packets, but gives
them visibility only.  All 192 prospective masks retain their answer-free
hashes, all 48 hostile lanes reject, and 45 adjudications split as

\[
21\text{ accepted scoped},\quad8\text{ deferred open},\quad16\text{ rejected casts}.
\]

A standalone defining-formula reconstruction passes 29 checks, and 38 Lean
statements compile warning-free with all hostile controls.

## Theorem 127.L -- Integrated status

The append-only grammar reaches 2,629 productions.  The atlas reaches 3,429
nodes, 4,590 edges, 3,682 higher cells, 126,891 proof/search/control routes,
and 1,827 residual signatures.  Its strongest unifying principle is now:

\[
\boxed{\text{recover syntax freely, add wiring explicitly, pair kernels with
complementary receivers, and retain every loss in its native type.}}
\]

Theory 127 does not construct a non-torsion external ordinary cycle, identify
the finite Hessian with an analytic period map, internalize all 612
deformations in one perfect object, prove resolved nearby descent, classify
the global incidence scheme, or prove the unrestricted Hodge conjecture.

> **Freeze evidence, not ontology.**
