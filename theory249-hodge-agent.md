# Theory 249 Hodge attacker — a reduced-axis nonsplit obstruction and a different semistable boundary

**Advisory status.** This is receiver-local mathematics, not an atlas or grammar
promotion. I used the Theory 249 plan's baseline commit
`d14b34c0554c6759b9b65bfc15932b0b74a807f9` and the inherited
[Theory 248 relative class](theory248-relative.md) with exact receipt digest
`c61434a5db43c73c158ba7769ef2192b2cfd4fa40ff2246353829995c65dbc9d`.
The [new exact receipt](theory249-hodge-agent.json) and
[`apoly/theory249_hodge_probe.py`](apoly/theory249_hodge_probe.py) audit finite
monomial, genus, deck, and singular-locus counts. The geometric arguments
below, not the checker, establish the Hodge-locus and semistable statements.
All fourfold cycle coefficients here are rational over the chosen complex
cover; no rational-field descent, integral saturation, or automatic promotion
is asserted.

## 1. A genuine nonsplit deformation excludes this *labelled* class

Let \(F_0=\sum_{i=0}^5z_i^8\), and put

\[
Q=z_0^4z_1^4-z_3^4z_4^4,
\qquad q=z_0^3z_1z_2z_3z_4z_5,
\qquad F_{t,s}=F_0+tQ+sq.
\tag{1}
\]

Near ((t,s)=(0,0)) this is a smooth analytic family. The nonzero class
(q\in R_8), for (R=\mathbf C[z_0,\ldots,z_5]/(z_i^7)), mixes the two
three-variable blocks and is nonzero modulo infinitesimal projective
coordinate changes. Thus (s\ne0) is a genuine transverse nonsplit
direction, not a reparametrization of the split pencil.

Fix the (a(0)=1) analytic branch of the finite étale cover
(a^4(1-t^2/4)=1). Let (\alpha_t=\operatorname{cl}(\mathcal S_t)) be the
*particular* nonzero rational class supplied by Theory 248 on the split
axis. Shrink a simply connected bidisc and use the Gauss–Manin
trivialization to define its unique flat continuation (\alpha_{t,s}).
This flat-specialization condition is necessary for any relative algebraic
cycle on (1) whose (s=0) class is (\mathcal S_t): cycle classes are locally
constant in the smooth proper Betti local system. It is not a condition on
unrelated classes on nearby fibres.

In the Fermat Jacobian ring, primitive (H^{2,2}), (H^{1,3}), and
(H^{3,1}) are represented by (R_{18},R_{26},R_{10}), respectively. Write
(P=\sum_{u\in\{1,3,5,7\}}c_uP_u) for the central selected orbit class,
where (P_u=z^{[u(1,1,6,5,5,6)]_8-1}). Theory 248's polarized graph
pairing proves (c_1\ne0); its rational orbit and Galois conjugates have
nonzero coefficients too. Exact multiplication gives

\[
qP_1=z^{(3,1,6,5,5,6)}\ne0,
\qquad qP_3=qP_5=qP_7=0\quad\text{in }R_{26}.
\tag{2}
\]

There is no cancellation: the infinitesimal variation of Hodge structure
(R_8\otimes R_{18}\to R_{26}) sends (qP) to exactly
(c_1z^{(3,1,6,5,5,6)}\ne0). To make this an actual period obstruction,
take (M=z_0^3z_1^5z_3z_4\in R_{10}). The degree-36 socle exponent is
((6,6,6,6,6,6)), and

\[
qM=z^{(6,6,1,2,2,1)}=P_7,
\qquad P_1qM=z^{(6,6,6,6,6,6)}.
\tag{3}
\]

For a standard homogeneous residue form (\Omega), define the holomorphic
period

\[
f(t,s)=\left\langle\alpha_{t,s},
\operatorname{Res}_{X_{t,s}}\frac{M\Omega}{F_{t,s}^{2}}\right\rangle.
\tag{4}
\]

The residue is a local section of (F^3H^4); hence (f(t,0)=0)
**identically** because the same flat (\alpha_t) is represented by the
Theory 248 relative algebraic cycle and has type ((2,2)) along the
chosen split branch. The Griffiths–Dwork derivative of (4) at the origin is

\[
\partial_s f(0,0)
=-2\left\langle\alpha_0,
\operatorname{Res}_{X_0}\frac{qM\Omega}{F_0^{3}}\right\rangle
=-2\kappa c_1\ne0,
\tag{5}
\]

where (\kappa\ne0) is the nondegenerate residue-pairing normalization.
The exact nonvanishing is (3); no numerical value of (\kappa) or
orientation-normalized integral period is claimed. Holomorphic division now
gives \(f(t,s)=s\,g(t,s)\) with \(g(0,0)\ne0\), so \(g\) stays a unit on a
smaller bidisc. The Hodge locus of this **flat labelled class within the
two-parameter slice (1)** is therefore exactly the reduced split axis
(s=0): the relative cycle supplies inclusion of the axis, while the
single native period (4) excludes every nearby point with (s\ne0).
This is stronger than a tangent-only obstruction, but it neither rules out
other nonsplit directions or differently labelled algebraic classes nor
constructs an absolute-Hodge statement for general octics. In particular,
the **specific decomposable construction** \(\mathcal S_t\cdot\{2\}\)
cannot extend by first extending its codimension-two factor
\(\mathcal S_t\) over this nonsplit bidisc. An unrelated higher-Chow
deformation is not excluded. The period obstruction is a native comparison
*on the same smooth fourfold family*, not a collision-ray comparison.

## 2. The (t=\pm2) curve-factor boundary has an explicit semistable model

For either factor (C_t:x^8+y^8+t x^4y^4=w^8), put
(h=1-t^2/4), which is a local coordinate up to a unit at either
boundary. At (t=2), (C_2) is the union of the smooth plane quartics
(x^4+y^4=\pm w^4); at (t=-2), use (x^4-y^4=\pm w^4).
The two quartics meet at four points on (w=0), each with intersection
multiplicity four. These are four (A_7) tacnodes, each with
(\delta=4). Thus (2\cdot3+4\cdot4-1=21), the smooth octic genus.

The local smoothing equation is exact, not just a leading-term model.
At (t=2+\epsilon), on (x=1) near a root (y^4=-1), let
(U=1+y^4+\epsilon/2). At (t=-2+\epsilon), near (y^4=1), let
(U=1-y^4-\epsilon/2). In both cases the curve equation becomes

\[
U^2=w^8-h.\tag{6}
\]

Make the eighth-root base change (h=r^8). The weighted transform of
(6) has the two covering charts

\[
\begin{array}{ll}
w=rW,\ U=r^4V &: V^2=W^8-1,\\
r=wR,\ U=w^4V &: V^2=1-R^8,\quad r=wR.
\end{array}\tag{7}
\]

In the second chart the central fibre (r=0) consists of the smooth
exceptional tail (w=0) and the two strict-transform branches (R=0),
meeting transversely at (V=\pm1). The (U)-leading weighted chart
does not meet the strict transform, so (7) resolves the local total
space. The compactified tail (V^2=W^8-1) has genus three and two
points at infinity. Performing (7) at all four tacnodes produces a
regular semistable **curve** model: two original genus-three quartics,
four genus-three tails, and eight nodes. Its dual graph is (K_{2,4}),
with first Betti number (8-6+1=3); the genus check is
(2(3)+4(3)+3=21).

On the branch of the Theory 248 cover with (a=r^{-2}) and
(b=i r^{-4}), the deck generator (r\mapsto\zeta_8r) acts on a tail by
((W,V)\mapsto(\zeta_8^{-1}W,-V)). Consequently its action on
(W^k dW/V), (k=0,1,2), has exponents (3-k=3,2,1\pmod8).
Each tail's (H^1) thus has eigenvalues
(\zeta_8^{\pm1},\zeta_8^{\pm2},\zeta_8^{\pm3}); each occurs on
four tails. The two quartic components and graph are deck-fixed.
The semistable curve monodromy logarithm has rank three, one size-two
unipotent block per cycle of (K_{2,4}). This is a statement about
(H^1(C_t)), **not** about the fourfold (H^4) packet or an integral
ray lattice. The eighth-root base contains the fourfold parameter cover,
but the deck phase and (a,b) branches must not be erased.

The quotient (D_t:Y^2=1-tX^4-hX^8) has its own, smaller stable
boundary. Its finite component at (t=2) is
(E_+:Y^2=1-2X^4). In the inverse chart (Z=1/X),
(W_D=Y/X^4), put (v=r^2), so (h=v^4), and scale
(Z=v\xi,W_D=v^2\upsilon). The tail equation is

\[
\upsilon^2=v^4\xi^8-t\xi^4-1,
\qquad E_+^{\rm tail}:\upsilon^2=-2\xi^4-1.
\tag{8}
\]

Both the finite and tail components are elliptic, joined at two nodes;
their dual-graph cycle restores genus three. At (t=-2), the corresponding
equations are (E_-:Y^2=1+2X^4) and
(E_-^{\rm tail}:\upsilon^2=2\xi^4-1). Base change from (v) to (r)
can create an (A_1) total-space point at each node; inserting a rational
bridge resolves it without changing the stable elliptic components.

The reciprocal map has a **native componentwise limit**. The exact
(a=1/v,b=i/v^2) formulas give

\[
E_+^{\rm finite}\longrightarrow E_-^{\rm tail}:
(\xi,\upsilon)=(X,iY),
\qquad
E_+^{\rm tail}\longrightarrow E_-^{\rm finite}:
(X',Y')=(\xi,i\upsilon).
\tag{9}
\]

Indeed (i^2=-1) turns each source quartic equation into the displayed
target one. On the elliptic holomorphic differential the pullback in
each direction is (d\xi/(iY)=-i,dX/Y). Thus (9) is a same-family,
branch-labelled *factor-period* comparison, not a normalized fourfold
filtered-period matrix.

There is also a concrete limit for the quotient map. Each original
quartic component of (C_2) maps to (E_+^{\rm finite}) with degree four:
on (x^4+y^4=\varepsilon w^4),
(Y=\varepsilon(x^4-y^4)/w^4), and four choices of (x) remain
after (X,Y) are fixed. Near a tacnode with (y\to\beta),
(\beta^4=-1), (7) and the quotient formula give on its tail

\[
(\xi,\upsilon)=\left(\frac{W^2}{c\beta},-V\right),
\qquad c^4=2,
\tag{10}
\]

a degree-two map to (E_+^{\rm tail}). The same degrees hold at
(-2). The four tails (degree two each) and two quartics (degree four
each) separately account for the generic quotient degree eight on the
respective components. The involution induced by (x\mapsto-x) acts
as (X\mapsto-X) on each finite and tail elliptic component, hence as
(-1) on their (H^1); it fixes the two attachment points and is
trivial on the graph cycle. Therefore the odd quotient-graph component
has a nonzero weight-one factor-correspondence limit: (9) exchanges
elliptic (H^1) summands, and (10) pulls them nontrivially to the
quartic/tail components. This is a cohomological component statement;
it does not identify the full limiting fourfold cycle.

## 3. What specializes on the fourfold, and what does not

The original ambient pencil

\[
X_t:\sum_{i=0}^5z_i^8+t z_0^4z_1^4-t z_3^4z_4^4=0
\tag{11}
\]

does **not** become a regular semistable fourfold model merely by (7).
At (t=2), the first and second three-variable blocks have four
singular directions each; their pairwise projective joins are the
sixteen singular lines of (X_2). Along each line the total-space
parameter derivative is a nonzero binomial in the eighth powers of
the two line coordinates, and vanishes at eight interior points.
Hence the original total space has **128 singular points over (t=2)**;
the same count holds over (t=-2). At line endpoints the parameter
derivative is nonzero, so they are not extra total-space singularities.
This explicit hostile rules out applying a regular-SNC/prelog Chow
specialization directly to (11).

Abstract projective semistable reduction in characteristic zero does
permit a further finite base change and resolution of the **fourfold**
total space. On any such chosen regular semistable model, the proper
closure of the already existing rational (\mathcal S_t) gives a
well-defined Chow specialization of the *generic* class. Its nearby
cohomology image is the nonzero flat class, so this specialization is
not cohomologically zero. This existence statement does not determine
its exceptional components, weight-spectral differential, or an
integral saturated lattice; different regular models can alter the
cycle representative by vertical classes. The explicit factor
correspondence (9)–(10) is not by itself an exceptional-
(CH^2) coordinate on a resolved (X_{\pm2}).

The decomposable class (\mathcal S_t\cdot\{2\}\in CH^3(X_t,1)_{\mathbf Q})
still has the smooth-locus regulator (\log(2)\operatorname{cl}(\mathcal S_t)),
but the constant unit has zero localization boundary. Neither the
(t=\pm2) factor limit nor this zero-boundary regulator is the selected
(x^2+\sum y_i^8) collision with its oriented (49)-ray packet.
The present singular locus is sixteen lines, not the isolated weighted
collision. A fourfold regular model, its componentwise Chow class and
normal function/filtered period, and any deck-equivariant local-to-global
ray comparison remain uncomputed. Rational coefficients, the
((2\pi i)^2) Tate normalization, deck phase, possible 2-primary
torsion, orientation, and effectivity must stay separate.

**Bounded conclusion.** The selected Theory 248 class has a reduced
split-axis Hodge locus in the explicit nonsplit two-parameter slice
(1); this is the first exact obstruction to relifting that *same* class
there. At the distinct split-pencil boundary, the curve factors admit
an explicit regular semistable model and the odd quotient graph has a
nonzero elliptic weight-one limit. The ambient fourfold needs further
semistable resolution before exceptional Chow or filtered-period
comparison. No classical-Hodge hard gate is discharged.
`automatic_promotions=0`.
