# Theory 244 — a native local cone correspondence, not a global Hodge lift

Write (S={g(y)=y_1^8+cdots+y_4^8=0}\subset\mathbf P^3) and
(D_1={x^2+g(y)-T^8=0}\subset\mathbf P(4,1,1,1,1,1)). The exceptional
fourfold is smooth: its only ambient weighted singular point has (y=T=0)
and cannot lie on (D_1). The projective cones
(E_\pm={x=\pm T^4}\subset D_1) have distinct vertices and base (S) at
(T=0). Resolving either vertex gives the usual \(\mathbf P^1\)-bundle over
\(S\), and hence algebraic incidence correspondences

\[
 \Gamma_\pm:H^2(S,\mathbf Q)(-1)\longrightarrow H^4(D_1,\mathbf Q),
 \qquad \Delta=\Gamma_+-\Gamma_- .
\tag{1}
\]

For an actual divisor curve (Z\subset S), these are the cone classes
(Q_\pm(Z)). In particular, the 64 Theory 240 differences are
(D_{mn}=\Delta(L_{mn})). The hyperplane class is killed:
(Q_\pm(H)=E_\pm\cdot h_D=4h_D^2), so (1) factors through primitive
(H^2(S,\mathbf Q)). No explicit equation for a nonline divisor is
asserted by this construction.

## Injectivity and exact pairing

One independent injectivity proof uses Ran's *projective join theorem*.
Set

\[
 \widetilde D=\{u^8+g(y)-T^8=0\}\subset\mathbf P^5,
 \quad q:\widetilde D\to D_1,\quad x=u^4.
\]

This is a finite degree-four quotient. The eight points
(V'=\{u^8-T^8=0\}\subset\mathbf P^1) carry the primitive zero-cycle
(\delta=\sum_{j\text{ even}}[u=\zeta^jT]-\sum_{j\text{ odd}}[u=\zeta^jT]).
Pullback of the two cone incidences gives, on primitive cohomology,

\[
 q^*\Delta(\alpha)=\delta*\alpha .\tag{2}
\]

The equality is checked on the resolved incidence correspondence: each
equation (u^4=\pm T^4) splits into four reduced linear factors, with
no unrecorded multiplicity. Ran's Theorem 4.8 proves the projective join
injective on primitive homology, including a zero-dimensional factor.
Since (\delta\ne0), (2) is injective in (\alpha); equivalently
(q_*q^*=4) supplies a second descent check. This is a *source-aided,
receiver-local algebraic correspondence*, not an unproved assertion that
the local vanishing-cycle basis has become Chow.

There is also a receiver-local intersection calculation. Let (h) be
the hyperplane of (S), (h^2=8). For divisor curves (Z,W\subset S),
the degree-two projection (\pi:D_1\to\mathbf P^4_{y,T}) gives
(Q_+(Z)+Q_-(Z)=\deg(Z)h_D^2). The two opposite-sign cones meet at
(T=0); locally their equations are (x-T^4=x+T^4=0), so each
transverse point of (Z\cap W) contributes length four. Bilinearity
and moving on the smooth surface then give

\[
 \boxed{\Delta(Z)\cdot\Delta(W)
   =2\deg(Z)\deg(W)-16(Z\cdot W)_S
   =-16(Z_{\rm prim}\cdot W_{\rm prim})_S.}\tag{3}
\]

One can state the same calculation intrinsically using the resolved
incidence correspondences: their mixed refined intersection is four
times the diagonal of (S), while push-pull along (\pi) is the
degree packet. For a Fermat line (L), (L^2=-6) and (\deg L=1);
line pairs sharing one root have intersection one, and pairs sharing
none have intersection zero. Formula (3) yields exactly (98,-14,2),
independently recovering Theory 240's entire raw Gram. This exact
normalization is a hostile control against a sign, degree, or contact
order error. The factor (4) is the (T^4) contact multiplicity, and
the pairing factor (16) is **not** an unproved trace or period map.

By Hodge index, primitive (NS(S)_\mathbf Q) is negative definite, so
(3) already proves injectivity on its 175-dimensional rational
((1,1)) part without Ran. Equation (2) extends injectivity to all
301 primitive cohomology directions. The deck map
\(\rho:[x:y:T]\mapsto[x:y:\zeta_8T]\) exchanges (E_+) and (E_-),
so (\Delta) lands in (H^4(D_1)_{\rho=-1}). The open (T\ne0) is the
Milnor fibre (F=\{x^2+g(y)=1\}). Since the boundary (T=0) is fixed
pointwise by (\rho), the Gysin/localization terms at that boundary
have trivial deck action, including the complex Thom orientation.
Consequently restriction gives a rational isomorphism

\[
 H^4(D_1,\mathbf Q)_{\rho=-1}
 \;\xrightarrow{\ \sim\ }\;H^4(F,\mathbf Q)_{\sigma=-1}.
\tag{4}
\]

Theory 243 computes the target dimension as 301. Thus (1), (2), and
(4) produce a rational Hodge isomorphism from the primitive surface
cohomology, Tate-shifted, to the local odd Milnor sector. In particular,
Lefschetz ((1,1)) makes **all 175 rational Hodge directions there
locally algebraic**, not merely the 127 line directions. The other 48
have existential divisor preimages on (S), hence cone images on
(D_1\) and affine-plane/general-divisor Borel–Moore restrictions on
(F); equations and an integral lattice remain to be constructed.

The abstract Thom–Sebastiani isomorphism and this concrete cone map
have the same source and target, but their scalar and integral
normalizations have **not** been compared. The correspondence is not a
native map from the labelled local real rays to Chow. Nor does it
construct a cycle on the smooth global octic, identify its inherited
rank-49 Chow projector, or prove the classical Hodge conjecture.

**Source authority:** J. Ran, *Cycles on Fermat hypersurfaces*,
Compositio Mathematica 42(1) (archive metadata 1980; printed header
1981), §4, Theorem 4.8, primary scan
<https://www.numdam.org/item/CM_1980__42_1_121_0.pdf>. Ran proves
join injectivity; equations (2)–(4) and the weighted-quotient
application are receiver-local deductions here. The primary scan was
read externally, not modified or pinned inside the read-only corpus
mirror. The exact finite line/character checks and a hostile trace
control are in `apoly/theory244_cone.py`.
