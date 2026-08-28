# Theory 18 — Derived Relative Solution Complexes

Status: promoted bounded theory.

Date: 2026-08-28.

Predecessor: `theory-17.md`.

Governing rule: **freeze evidence, not ontology**.

## 1. The promoted square-map theorem

Let

\[
q:\mathbb A^1_t\longrightarrow\mathbb A^1_x,
\qquad x=t^2,
\]

over \(\mathbb Q\).  The campaign constructs several carriers for this one
map and compares them only through typed adapters.  The promoted Relative
Square-Map Cotangent–Degree–Monodromy Theorem is the following collection of
compatible exact statements.

1. Its relative cotangent complex is

   \[
   L_{B/A}\simeq[B\xrightarrow{2t}B\,dt]
   \]

   in homological degrees one and zero.  It is acyclic on \(t\ne0\), but its
   branch fiber has one-dimensional \(H_1\) and \(H_0\).
2. The total root curve is smooth at the branch because the absolute gradient
   of \(t^2-x\) is \((-1,2t)\).  The projection ramifies there; the total
   space is not singular.
3. On \(\mathbb G_m\), algebraic de Rham cohomology has

   \[
   H^0_{dR}=\mathbb Q,
   \qquad H^1_{dR}=\mathbb Q[dt/t],
   \qquad q^*(dx/x)=2dt/t.
   \]
4. The oriented cellular boundary map has degree two.  With
   \(\langle d\log,\gamma\rangle=1\), pullback of the form and pushforward of
   the cycle both pair to two.
5. The nearby root monodromy is the swap matrix \(S\), and the two-edge
   boundary-cover matrix is literally \(S-I\).  Invariants and coinvariants
   both have rank one.
6. Filling through the branch point attaches \(f_0+f_1\) along the boundary
   cycle \(e_0+e_1\), changing homology from \((1,1)\) on the connected
   boundary to \((1,0,0)\) on the filled disk.
7. For a cyclic local system of any size \(N\),

   \[
   \delta_S\sim I_{2(N-1)}\oplus(S-I).
   \]

   Hence \(\operatorname{rank}\delta_S=2N-1\) and
   \((H^0,H^1)=(1,1)\), including \(N=10^{12}\) without materialization.
8. Logarithmic continuation sends winding \(n\) to root action \(S^n\) after
   parity.  The ordered factors \((y-r,y+r)\) acquire exactly the same swap.

The theorem's strongest conceptual point is not that these objects are the
same.  It is that local infinitesimal triviality and global topological
nontriviality coexist coherently:

\[
\boxed{
L_{B/A}|_{\mathbb G_m}\simeq0
\quad\text{while}\quad
\operatorname{Mon}(q)=S\ne I.
}
\]

Relative cotangent homology detects exact failure of étaleness.  It does not
reflect winding, connectedness, or monodromy.

## 2. Relative versus absolute differential information

For a one-variable hypersurface \(B=A[u]/(f)\), the relative two-term model is

\[
[I/I^2\xrightarrow{d_{rel}}B\,du].
\]

The campaign compares three controls.

| fixture | relative differential | branch/origin result | total-space result |
|---|---:|---|---|
| \(t^2-x\) | \(2t\) | rank drops at \(t=0\) | smooth, since \(\partial f/\partial x=-1\) |
| \(xu-1\) | \(x\) | a unit on the guarded localization | étale on \(x\ne0\) |
| \(y^2-x^3\) | \(2y\) | rank drops at the origin | singular, since the absolute gradient vanishes |

This establishes four separate observables:

- relative étaleness;
- ramification of a chosen projection;
- singularity of the total space;
- numerical conditioning of an inverse chart.

They may correlate on a fixture, but none is substituted for another.

## 3. The nonregular resolution boundary

For \(I=(x^2,xy)\subset\mathbb Q[x,y]\), the conormal Jacobian is

\[
\begin{pmatrix}2x&y\\0&x\end{pmatrix}.
\]

Its origin fiber is the zero map and has two-dimensional \(H_1\) and \(H_0\).
The Koszul complex carries the primitive cycle

\[
s=(-y,x),
\qquad d_1s=0,
\qquad d_2=x(-y,x).
\]

Thus \(H_1(K(x^2,xy))\cong\mathbb Q[x,y]/(x)\).  The exact ideal-module
resolution begins with this same syzygy.  After base change to
\(B=R/I\), however, \(x s=0\); adding a next map \(d_3=x\) leaves both \(x\)
and \(y\) in its kernel.

This is positive evidence for higher structure and negative evidence for a
premature derived claim.  A simplicial or cofibrant polynomial-algebra
resolution is the exact missing datum.  The conormal truncation, Koszul
homology, and ideal-module resolution are not identified with that object.

## 4. The branch-filled cellular and constructible carriers

The source disk is the cone on a two-edge circle:

\[
C_0=(c,p_0,p_1),\quad
C_1=(r_0,r_1,e_0,e_1),\quad
C_2=(f_0,f_1).
\]

Here \(c\) is the branch stratum and \((p_0,p_1,e_0,e_1)\) is the nearby
cover.  The cellular map to the cone on a one-edge circle is a chain map in
all degrees.  Its boundary generator maps by

\[
e_0+e_1\longmapsto2e.
\]

The coefficient companion has nearby stalk \(V=\mathbb Q^2\), branch stalk
\(W=\mathbb Q\), swap monodromy \(S\), and maps

\[
\eta(1)=(1,1),
\qquad \epsilon(a,b)=a+b.
\]

The sequence through \(\eta,S-I,\epsilon\) is exact, and
\(\epsilon\eta=2\).  Over \(\mathbb Q\), \(\epsilon/2\) splits \(\eta\).
The anti-invariant sign component has no branch stalk and is acyclic.

This is bounded two-stratum constructible data.  It does not by itself prove a
theorem about arbitrary constructible sheaves.

## 5. dlog, EML, roots, and factorization

Five typed squares connect the analytic and topological readings.

\[
\frac{\Delta\log}{2\pi i}=n
\quad\Longrightarrow\quad
r(x)=\exp(\tfrac12\log x)\mapsto(-1)^n r(x)
\quad\Longrightarrow\quad
S^{n\bmod2}.
\]

For the EML gate \(E(a,b)=e^a-\log b\), continuation of the second input has
normalized additive cocycle \(-n\).  For

\[
y^2-x=(y-r(x))(y+r(x)),
\]

the root swap becomes a swap of the ordered factors.  Unordered polynomial
factorization forgets this action; occurrence order retains it.  A source
loop maps to base winding two, so its lifted root sheet closes.

These comparisons clarify EML's role.  EML supplies a uniform elementary
syntax and an analytic continuation cocycle.  It does not replace the
relative cotangent, cellular, local-system, or factor carriers.  The typed
complex records how its log/root macros act on them.

## 6. AD, fold provenance, and conditioning

On the positive root chart \(x=t^2,y=t\),

\[
dq=2t,
\qquad d\sqrt{x}=\frac1{2t},
\qquad d(\sqrt{t^2})=1.
\]

Forward and reverse AD satisfy exact transpose pairings.  As \(t\) halves,
inverse sensitivity doubles while punctured relative homology remains zero.
At the branch the inverse derivative is undefined and relative homology jumps
to \((1,1)\).

The multiplication presentation of \(t^2\) has two occurrence contributions
\((t,t)\), folded to \(2t\).  At \(t=0\) their numerical values vanish but
their occurrence identifiers survive.  Thus:

- cotangent homology explains exact rank loss, not conditioning magnitude;
- fold provenance explains cotangent accumulation, not monodromy;
- topology explains winding and sheet action, not the numerical condition
  number.

This three-channel separation is a stronger unification than collapsing them.

## 7. Factor proof evidence and the ETP boundary

The nonregular cycle has a native addressed factor trace:

\[
(-y)(x\cdot x)+x(x\cdot y)=0.
\]

It also has the separate divisibility witness showing it is not a Koszul
boundary.  None of the frozen ETP constructors accepts this polynomial
syzygy boundary: their signatures describe dg-route corrections,
factor-incidence transport, or four-generator Taylor cells.

The exact reopening object is
`missing/polynomial-syzygy-proof-cell/v1`.  It would require a coefficient
ring, ordered boundary generators, coefficient vector, occurrence addresses,
declaration, child traces, a zero-residual law, and a separate nonboundary
witness.  No ETP proof meaning is inferred from equality alone.

## 8. Coupled symbolic scale and extraction

For rank-\(r\) fibers on \(\mathbb Z/N\), define

\[
(\delta_Mv)_i=v_{i+1}-v_i\quad(i<N-1),
\qquad
(\delta_Mv)_{N-1}=Mv_0-v_{N-1}.
\]

The first \(N-1\) differences eliminate symbolically, leaving \(M-I\).
Consequently

\[
\operatorname{rank}\delta_M=rN-\dim\ker(M-I),
\qquad H^0=\ker(M-I),
\qquad H^1=\operatorname{coker}(M-I).
\]

The swap, trivial, and sign controls give respectively

\[
(1,1),\qquad(2,2),\qquad(0,0)\text{ over }\mathbb Q.
\]

Integrally, the sign case has \(H^1=\mathbb Z/2\); in characteristic two it
becomes \((1,1)\).

At \(N=10^{12}\), four schemas suffice.  Tiling by 256, cyclic reindexing,
and seam transport preserve the law.  Proper path restrictions have
\((H^0,H^1)=(2,0)\) and cannot reflect global holonomy.  Extraction checks
coefficient, fiber, incidence, and holonomy types before cost and returns a
lazy strategy descriptor rather than an ambient matrix.

## 9. What is unified

The campaign sharpens the roles of the previously separate lines.

| lineage | strengthened role |
|---|---|
| main polynomial/factor line | exact relation, syzygy, divisibility, and ordered-factor traces |
| ETP | proof-admission layer with an explicit missing polynomial-syzygy constructor |
| EML | uniform analytic syntax whose logarithmic deck cocycle controls roots |
| fold/HDAG | occurrence provenance and cotangent accumulation |
| Work2 topology | cover monodromy, branch attachment, cellular degree, and twisted homology |
| object-per-dimension | constraint, syzygy, chain, cochain, and branch-stratum degrees carry different native data |
| virtual/polyhedral compiler line | coupled indexed fibers, symbolic coordinate changes, seam-aware scheduling, typed extraction |

The emerging global structure is therefore a typed relative solution complex:

\[
\boxed{
\text{local equations}
\;\leftrightarrow\;
\text{infinitesimal complex}
\;\leftrightarrow\;
\text{stratified carrier}
\;\leftrightarrow\;
\text{local system/period}
\;\leftrightarrow\;
\text{symbolic family},
}
\]

with proof, factor, EML, and fold data attached through typed, often
nonreflective arrows.

## 10. Characteristic control and frontier

Characteristic two is not a cosmetic exception.  There \(2t=0\),
\(q^*d\log=0\), the cellular degree reduces to zero, sign becomes trivial,
and the normalized nearby/branch split is unavailable.  Some squares still
commute after reduction, but the coefficient functor does not reflect the
integer degree or complex analytic monodromy.

The most valuable reopening paths are:

1. construct a genuine cofibrant resolution for the nonregular fixture and
   compute its higher cotangent homology;
2. decide whether a polynomial-syzygy ETP constructor is natural enough to
   add without changing the frozen ETP ontology;
3. upgrade the bounded nearby/branch data to a verified constructible-sheaf
   or exit-path comparison;
4. enrich the symbolic family with metric/conditioning regions without
   claiming topology determines numerical stability;
5. test higher-degree covers \(t\mapsto t^n\), where degree, cyclic monodromy,
   ramification, and characteristic divisibility vary independently.

The independent Work-298 reconstruction rebuilt every promoted matrix, rank,
sign, period, and symbolic law before importing the theorem.  Its 21
post-seal comparison fields agree.

> **Freeze evidence, not ontology.**
