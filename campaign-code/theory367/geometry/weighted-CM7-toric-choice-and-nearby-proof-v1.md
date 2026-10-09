# Regular weighted CM7 models, all retained factor orders and full nearby correction

Author advisory, root review required; `automatic_promotions = 0`. Fresh
primary spans, pertinent completed parent queries and exact constructor
proposals were frozen before execution. Theory366's nodal CM7 comparison
and full motivic normalization are necessary fixed inputs. This pass
changes the previously singular three-base total space by actual proper
modifications; it does not replay their old proofs.

## The actual weighted receiver

The inherited family is the base change of
\(B=\operatorname{Bl}_{(p,0)}(C_7\times\mathbb A^1)\), with
\(C_7:v^2=u^7-1\), along

\[
t=\tau=t_1t_2^2t_3^3.
\]

Its node chart has **exactly**

\[
z\xi=t_1t_2^2t_3^3. \tag{1}
\]

The actual CM7 local chart is étale over this toric chart: its additional
unit \(A\) obeys \(A^6(A-1)=z^{14}\), with derivative
\(A^5(7A-6)\) a unit near \(A=1\). Hence regularity and the explicitly
constructed toric maps below pull back to the actual curve family. Away
from the node the inherited family is smooth over the three-base, so
the modification is confined to this node neighbourhood and glues with
the identity elsewhere.

Choose an ordered word \(w=(u_1,\ldots,u_6)\) of the six labelled factors

\[
\{t_1,t_2,t_2,t_3,t_3,t_3\}.
\]

There are sixty different parameter words. The copies of a repeated
factor are kept as positions in the construction. Sixty words are not
asserted to give sixty nonisomorphic abstract families. A compiler must
retain the word and its maps rather than quotienting choices without a
comparison.

Write \(P_i=\prod_{j<i}u_j\) and \(Q_i=\prod_{j>i}u_j\). The six charts of
the chosen model are

\[
U_i:\quad u_i=a_i b_i,\qquad
z=P_i a_i,\qquad \xi=Q_i b_i. \tag{2}
\]

After substituting the first relation, the chart coordinate ring is

\[
\mathbb Q[a_i,b_i,t_j,t_k],
\]

where \(t_j,t_k\) are the two base parameters different from the
parameter represented by \(u_i\). Repeated occurrences of that same
parameter in \(P_i,Q_i\) are replaced by \(a_i b_i\); no extra variables
or independent valuations are introduced. The identity
\(P_iQ_i a_i b_i=\tau\) proves that the maps land on (1).

On the overlap \(b_i\ne0\) of consecutive charts,

\[
a_{i+1}=b_i^{-1},\qquad b_{i+1}=u_{i+1}b_i. \tag{3}
\]

The inverse is \(b_i=a_{i+1}^{-1}\), \(a_i=u_i a_{i+1}\). These equations
continue to hold when the consecutive factors are the same base
parameter. They preserve every base parameter and both \(z\) and
\(\xi\). Thus they are literal localized coordinate isomorphisms, not
just equality of divisorial valuations.

The checker verifies (2),(3) for all sixty words: 360 polynomial chart
identities and 300 localized overlap identities. Its exact receipt is
`weighted-toric-exact-receipt-v1.json`.

## Why these charts form a proper global modification

The chart construction comes from the following five ordinary blowups,
not from gluing an arbitrarily chosen affine cover. Let

\[
P^{(k)}=u_1\cdots u_k,\qquad 1\le k\le5.
\]

Let \(E\) be the exceptional Cartier divisor of the inherited blowup
\(B\), and let \(\mathcal I_E\) denote its pullback ideal on \(B_\tau\).
The base change is flat: \(\mathbb Q[t_1,t_2,t_3]\) is torsion-free
over the PID \(\mathbb Q[t]\) under \(t\mapsto\tau\). Thus this
pullback remains a Cartier ideal, and its node generator is a
nonzerodivisor.
Define the global coherent ideals
\[
\mathcal J_k=\mathcal I_E+P^{(k)}\mathcal O_{B_\tau}.
\]
Successively blow up their pullbacks on the current model. At the node
\(\mathcal I_E=(z)\), so these are exactly \((z,P^{(k)})\).
Outside \(E\) each ideal is the unit ideal. On \(E\) away from its
intersection with the other component, \(\xi\) is a unit and
\(z=\tau/\xi\); since \(P^{(k)}\mid\tau\), the ideal is
\((P^{(k)})\), hence invertible. Thus these global blowups are the
identity away from the indicated node locus; no arbitrary extension of
a local ideal is needed. The first blowup's \(z\)-chart
has \(u_1=z b_1\), so the strict transform of (1) is
\(\xi=b_1u_2\cdots u_6\): this is \(U_1\). The other chart has
\(z=u_1 z_1\) and strict equation

\[
z_1\xi=u_2\cdots u_6.
\]

At the next step, \((z,P^{(2)})\) on this remaining chart has the common
principal factor \(u_1\), so its blowup is the blowup of
\((z_1,u_2)\). On \(U_1\), the ideal is already principal:

\[
(z,P^{(2)})=z(1,b_1u_2)=(z).
\]

Consequently the second step changes only the remaining chart and
produces \(U_2\). Induction gives the stated six charts. At the final
remaining chart \(z_5\xi=u_6\), the ring is already a polynomial ring;
there is no sixth nontrivial blowup. All cancellations occur on the
integral strict transform of the irreducible equation \(z\xi-\tau\),
not on a component added by an unsaturated raw Rees equation.

Ordinary blowups are projective over their receiver. The finite
composition is therefore a proper birational morphism

\[
R_w\longrightarrow B_\tau
\]

which is an isomorphism where all three \(t_i\ne0\), and also away from
the indicated node modifications. Pullback of the actual exceptional
Cartier ideal supplies the gluing just described; its generators differ
by units on the actual CM7 charts. The
projective blowup construction is the imported foundation pinned in the
inherited Stacks 01OF input. Nodal base-change hypotheses are freshly
pinned at [Stacks 0C58](https://stacks.math.columbia.edu/tag/0C58).

Each chart is regular, and the base morphism is

\[
(a_i,b_i,t_j,t_k)\longmapsto(a_i b_i,t_j,t_k)
\]

up to permutation of parameters. It is flat: the nodal polynomial ring
\(\mathbb Q[a_i,b_i]\) is torsion-free over the PID
\(\mathbb Q[u_i]\), and adjoining the other parameters is flat base
extension. Regularity/flatness are local on the total space. The reduced
pullback of \(t_1t_2t_3=0\) is the coordinate normal-crossings divisor

\[
a_i b_i t_j t_k=0.
\]

Thus this is an actual regular semistable/toroidal family over the
normal-crossings three-base, with all six inherited monomial factors
retained. It supplies the regular-total-space operand missing from the
Theory366 weighted base change. The genus-three carrier is not a log
Calabi–Yau curve, and this does not supply the general log-CY-Fano triple
or independently generated multi-Rees valuation filtration asked for by
the broader parent. The freshly read valuation source's one-parameter
minimum filtration is kept distinct from those missing independent data.

## Explicit retained geometric maps and all choices

The proper composition

\[
R_w\to B_\tau\to C_7\times\mathbb A^3\to C_7
\]

exists over \(\mathbb Q\). It is unchanged on the six marked double-cover
loops of the inherited integral \(H^1(C_7,\mathbb Z)\). These loops avoid
the infinity point, hence avoid every modification centre and lift
literally to every \(R_w\). The period frame
\(du/v,u\,du/v,u^2du/v\) is pulled back by this map; its zero residues
remain zero on every rational tail.

Over \(K_7=\mathbb Q(\zeta_7)\), the inherited order-seven action fixes
the \(t_i\) and \(A\), and has

\[
z\mapsto\zeta_7^3z,\quad
\xi\mapsto\zeta_7^{-3}\xi,
\quad a_i\mapsto\zeta_7^3a_i,
\quad b_i\mapsto\zeta_7^{-3}b_i.
\]

Equations (2),(3) commute with it. All Abel maps, graph operators and
normalized Poincaré divisors on the fixed \(C_7\times C_7\) pull back
along \(R_w\times R_w\to C_7\times C_7\). This is an actual map of
carriers with its field and graph labels. The cusp target map still
contracts the positive-genus component and kills its degree-one middle
realization; a resolution does not repair that cusp contraction.

For two words \(w,w'\), take the closure of the graph of their common
generic-fibre identification in
\(R_w\times_{B_\tau}R_{w'}\), and normalize it. This produces a concrete
proper correspondence \(G_{w,w'}\) with actual proper arrows to both
models. It is the projective toric common refinement locally. It is not
asserted regular without further subdivision. A regular toric common
resolution can be obtained by the usual fan subdivision, but its extra
charts are not counted among the 360 checks above. The comparison of the
retained CM7 loops and divisors needs no unsupported regularity claim on
that graph: both arrows followed by the displayed map to \(C_7\) agree,
and their inverse on the complement of the marked infinity point is
literal. In degree one the full marked comparison matrix is the identity
six-by-six for all word choices. No physical Fermat GL10/74/84 matrix is
substituted for that different carrier's marking.

## Every positive DVR arc and the full nearby correction

Take an actual positive DVR arc

\[
t_i=\epsilon_i s^{n_i},\qquad n_i>0,
\]

with units \(\epsilon_i\). The original node thickness is

\[
r=n_1+2n_2+3n_3,
\]

not \(n_1+n_2+n_3\). In chart \(U_i\), the arc gives
\(a_i b_i=\epsilon_j s^{n_j}\) when its factor is \(t_j\).
This ramified base-change surface is **not** regular for \(n_j>1\):
the partial derivatives of \(ab-s^{n_j}\) vanish at its origin.
The preceding regular four-dimensional total-space result is not being
applied as though regularity survived this ramified base change.

Absorb the unit by replacing \(b_i\) with \(b_i/\epsilon_j\).
For a local equation \(ab=s^n\), take the subsequent proper strict
transform from successively blowing up \((a,s^j)\), \(1\le j<n\).
It has \(n\) regular charts, indexed by \(0\le k<n\):
\[
s=A_kB_k,\qquad
a=s^k A_k,\qquad b=s^{n-1-k}B_k. \tag{4}
\]
For the chosen DVR \(R\), the coordinate ring is
\(R[A_k,B_k]/(A_kB_k-s)\). At the node it is a two-dimensional
regular local ring: \(A_k,B_k\) generate its maximal ideal and
\(s=A_kB_k\). Away from the node one factor is invertible and the
chart is smooth. The polynomial prototype over \(K[s]\) is exactly
\(K[A_k,B_k]\); the formal model has the indicated \(s\)-adic
completion. Substitution gives
\(ab=s^{n-1}A_kB_k=s^n\).
On \(B_k\ne0\), the consecutive overlap is
\[
A_{k+1}=B_k^{-1},\qquad B_{k+1}=sB_k,
\]
with inverse \(B_k=A_{k+1}^{-1}\), \(A_k=sA_{k+1}\).
It preserves \(a,b,s\). The same prefix-ideal blowup calculation as
above proves properness; here the factors are exactly the \(n\)
copies of the uniformizer. Along each old node the divisor components
are Cartier away from that node, so these modifications glue to the
identity off the singular points. The reduced central divisor in
every new chart is \(A_kB_k=0\), and both multiplicities are one.
The order-seven action has weights \(3,-3\) on \(A_k,B_k\) and
commutes with the displayed maps.

Thus the *subsequently resolved DVR model*, rather than the raw
ramified six-chart surface, is the actual SNC model used below.
This adds \(n_j-1\) rational components at each old node.
The initial six nodes insert

\[
(n_1-1)+2(n_2-1)+3(n_3-1)=r-6
\]

additional rational components. The final proper semistable central
curve is \(C_7\) with a chain of \(r\) rational tails: \(r+1\) components
and \(r\) nodes, all of multiplicity one. This is a tree. Its graph
incidence matrix has a maximal minor of determinant one, so no graph
torsion or weight-zero loop is hidden in the integral comparison.

The full motivic normalization must include the rational components and
the nodes. With the inherited normal-crossing nearby formula, write
\(\mathbb L\) for the Lefschetz class. The sum of the open components is

\[
[C_7]+r(1+\mathbb L)-2r=[C_7]+r(\mathbb L-1).
\]

Each node contributes \(1-\mathbb L\), so

\[
\Psi=[C_7]+r(\mathbb L-1)+r(1-\mathbb L)=[C_7].
\]

All component multiplicities are one after the indicated regular DVR
refinement; the gcd cyclic covers at nodes are therefore \(\mu_1\),
trivial. This checks the cyclic-cover input rather than suppressing it
on the original thick singular model. The formula is the full nearby
class, including Tate corrections, not a receipt only for \(H^1\).
Its application uses the actual semistable characteristic-zero DVR
model and the pinned inherited nearby-cycle foundation. Six explicit
arc controls verify the written general thickness/tree/correction
formulas; the general argument is not inferred from a bounded sample.
The additional receipt weighted-DVR-refinement-receipt-v2.json checks
every chart and overlap of (4) for \(1\le n\le25\), plus the assembled
six weighted arc controls. The proposal and root-feedback chronology
are retained in constructor-choice-DVR-refinement-feedback-v2.json.

The resulting fixed-family limiting \(H^1\) stays the pure integral
CM7 lattice, with \(N=0\), and its full marked forms and order-seven
graphs are carried. More general non-isotrivial families, independent
log-CY valuations, affine integral MHS marks, native compiler operational
ports and standing Hodge target maps remain separate pending operands.
Reopen with any changed node equation, a nonpositive arc, a new valuation
producer, or an actual target correspondence requiring data beyond the
displayed \(C_7\) projection.
