# Independent review of singular oriented-grove relations

Work 1315 reconstructs the proposed theory without importing the campaign's
relation, packet, valuation, fold, grove, information, grammar, search, or
ablation implementations.  It confirms the promoted spine, defeats seven
nearby shortcuts, and turns the Work 1313 review request into a new theorem.

## 1. The boundary object is a Lagrangian relation

Let \(X\) be the internal space, \(U\) the boundary-potential space, and let

\[
M:X\to X^*,\qquad B:U\to X^*,\qquad D:U\to U^*
\]

have \(M=M^*\) and \(D=D^*\).  No inverse of \(M\) is assumed.  Define

\[
R(M,B,D)=
\{(u,j):\exists x,\ Mx+Bu=0,\ j=Du+B^*x\}
\subset U\oplus U^* .
\]

For two witnesses \((u,x)\) and \((v,y)\), symmetry gives

\[
\begin{aligned}
\omega((u,j),(v,k))
 &=u^TB^Ty-v^TB^Tx\\
 &=(Bu)^Ty-(Bv)^Tx\\
 &=-(Mx)^Ty+(My)^Tx=0.
\end{aligned}
\]

Thus \(R\) is isotropic.  If

\[
H=\ker M\cap\ker B^*,
\]

then \(H\) is exactly the kernel of the witness-to-boundary map.  Moreover,
the transpose rank identity for \([B\;M]\) gives

\[
\dim\ker[B\;M]-\dim H=\dim U.
\]

Hence \(\dim R=\dim U\), so \(R\) is Lagrangian over a field.  The other
singular direction is

\[
M_{\rm vis}=B^*(\ker M),
\]

the current multivalue.  Its annihilator is precisely the potential domain:

\[
\operatorname{Dom}(R)=M_{\rm vis}^{\perp}.
\]

This proves why visible multivalue and silent gauge must remain separate.
The clean-room census verifies all statements on all 729 one-internal,
two-boundary symmetric blocks with coefficients in \(\{-1,0,1\}\), plus
mixed two-internal hostile fixtures.

## 2. The ordered determinant packet is the grove carrier

For a choice of potential columns \(P\) and current columns \(Q\), with
\(|P|+|Q|=\dim U\), the fraction-free coordinate is the signed bordered
minor

\[
\det
\begin{bmatrix}
M&B_Q\\
B^*_{\bar P}&D_{\bar P,Q}
\end{bmatrix}.
\]

If \(H\ne0\), a nonzero silent vector lies in the left kernel of every such
bordered matrix.  The whole packet therefore vanishes.  If \(H=0\), the
witness projection is injective and its determinant line maps to
\(\det R\); the bordered coordinates are exactly the Plucker coordinates of
\(R\), up to their one common determinant-line scalar.  Thus

\[
H=0\iff \text{the bordered packet is a nonzero projective presentation of }R.
\]

When the block is a graph Laplacian, Cauchy--Binet expands each coordinate
into signed incidence-minor terms.  The all-minors matrix-tree theorem reads
these terms as ordered rooted forests.  The grove packet and relation packet
are therefore not parallel decorations: they are the combinatorial and
exterior presentations of the same determinant-line element.  The
clean-room reconstruction checks 46 ordered coordinates and 426 nonzero
Cauchy--Binet terms, including a floating-component base locus.

## 3. Valuation compactifies the determinant line

Over a DVR with uniformizer \(t\), let \(p(t)\) be the nonzero ordered packet
on the generic fibre and set

\[
\delta=\min_I v_t(p_I),\qquad p^{\rm prim}=t^{-\delta}p.
\]

Then \(p^{\rm prim}(0)\ne0\) and defines the flat projective limit.  These are
three different objects:

\[
\text{raw special relation},\qquad
\text{unsaturated eliminated equations},\qquad
\text{primitive flat relation}.
\]

For a Smith-diagonal crossing, the order of the potential chart after common
content is removed is

\[
\mu= v_t(\det M)-\delta=\sum_i a_i,
\]

while the vertical defect counts the positive \(a_i\).  Contact therefore
refines rank defect; common determinant content is neither one.  The
independent panels recover simple, higher, full, and partial crossings, and
the control \(M=t^4,B=0,D=2\) has content four but contact zero.

## 4. New theorem: no finite response jet determines the germ

The search suggested collisions at the second, third, and fourth jet.  The
independent reconstruction reveals the whole family.  For every \(k\ge2\),
take a two-leg star with

\[
a(t)=t,\qquad b_k(t)=t+t^k.
\]

All members have the same determinant content and primitive flat relation as
the balanced star \(a=b=t\).  Their effective conductances satisfy

\[
c_k(t)=\frac{t(1+t^{k-1})}{2+t^{k-1}},\qquad c_0(t)=\frac t2,
\]

and direct subtraction gives

\[
\boxed{
c_k(t)-c_0(t)=\frac{t^k}{2(2+t^{k-1})}
             =\frac14t^k+O(t^{2k-1}).
}
\]

Consequently their response jets agree through order \(k-1\) and first
differ at order \(k\).  Given any finite order \(r\), choosing \(k>r\)
produces distinct relation germs with the same primitive flat and the same
\(r\)-jet.  Therefore no fixed finite response-jet truncation classifies this
elementary family of singular relation germs.

This does not diminish the value of jets.  It identifies their correct
status: a filtration of increasingly discriminating finite observations,
not a terminal invariant.

## 5. Folds are strict at endpoints and parented in trajectories

Forgetting ports means imposing zero current on them and existentially
projecting their potentials.  This is coisotropic reduction of a Lagrangian
relation, so direct and staged endpoint reductions agree.  The spaces of
internal witnesses fit into the corresponding kernel exact sequence.  Along
an ordered flag this yields

\[
e_{02}=e_{01}+e_{12},\qquad
\det E_{02}\cong\det E_{01}\otimes\det E_{12},
\]

with the order supplying the Koszul sign.  All 243 independently generated
three-to-two-to-one flags pass both strict endpoint equality and excess
additivity.

Over \(\mathbf F_q\), a trajectory fibre of dimension \(e\) has exactly
\(q^e\) elements.  Therefore counting measure pushes forward with factor
\(q^e\), and the normalized unit filler is \(q^{-e}\).  Eighteen direct
enumerations over \(q=2,3,5\) recover those exact fibres.  No probability
meaning is assigned to signed or zero-mass packets.

The endpoint-only hostile pair makes the distinction concrete.  A horizontal
two-port relation and the direct sum of a horizontal kept port with a
vertical dropped port both reduce to the same horizontal endpoint.  Their
trajectory excesses are respectively one and zero.

## 6. Coefficient fibres and information survive on guarded strata

Coefficient histories are defined before numerical normalization.  The
fibres of \((x+y)^n\) have cardinalities \(\binom nk\) independently of
parenthesization.  At \(x=1,y=-1\), the total vanishes but every combinatorial
fibre remains.  Thus the Theory 75 coefficient-fibre associator extends to
the cleared singular packet, whereas division by a vanishing total does not.

For positive fixed support, the Fisher determinant has the affine-basis
expansion

\[
\det\operatorname{Cov}_p(X)
=\frac{1}{W^{d+1}}
 \sum_{|I|=d+1}
 \left(\prod_{i\in I}w_i\right)
 \det\begin{bmatrix}1&X_i\end{bmatrix}_{i\in I}^{\!2}.
\]

Cauchy--Binet proves the identity and positivity prevents cancellation.  A
constant feature direction produces a zero Fisher direction, matching the
invisibility of a positive floating gauge.  With signed weights \((1,-2)\)
on features \((0,1)\), the formal covariance is \(-2\); this defeats an
unguarded signed-information interpretation.

## 7. Hostile boundaries retained

Seven attacks remain part of the theorem rather than discarded failures:

1. two generalized inverses of a singular signed star give different graph
   responses, both with the wrong potential domain;
2. endpoint equality forgets trajectory excess;
3. \(\mathbf Z(0,2)\) and \(\mathbf Q(0,1)\) have the same rational line but
   Fitting/saturation index two, so the integral relation is not a direct
   summand;
4. raw substitution of \(M=t^2,B=t\) gives a zero packet while saturation
   gives the nonzero flat line;
5. forgetting signs identifies \((1,1)\) and \((1,-1)\);
6. signed Fisher weights destroy positivity;
7. every fixed finite jet depth has a later perturbation that it misses.

The exact independent evidence is frozen in
[`evidence/singular-oriented-grove-cleanroom-v1.json`](evidence/singular-oriented-grove-cleanroom-v1.json).

> **Freeze evidence, not ontology.**
