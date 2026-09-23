# Theory 245 — a native 175-direction return on a smooth split octic

Let (g(y)=y_1^8+cdots+y_4^8), (S={g=0}\subset\mathbf P^3_y), and let (f(u,v)) be a squarefree binary octic with ordered roots (p_1,\ldots,p_8\in\mathbf P^1_{u,v}). Then

\[
X_f=\{f(u,v)+g(y)=0\}\subset\mathbf P^5
\]

is a smooth octic fourfold. For a Cartier divisor curve (Z\subset S), write (A_i(Z)=J(p_i,Z)\subset X_f) for its projective join with a root. This is an **actual codimension-two algebraic cycle on the smooth fourfold**. It is not a cycle on an arbitrary nonsplit octic.

## Integral Chow construction and intersection law

The ambient threefold (J(\mathbf P^1,Z)\subset\mathbf P^5) has degree (m=\deg Z). Scheme-theoretically on it, (g(y)=0), so the restriction of the equation of (X_f) is the product of the eight distinct root linear forms of (f). Proper refined intersection with (X_f) therefore gives the integral Chow identity

\[
\sum_{i=1}^8[A_i(Z)]=m h_X^2\quad\text{in }CH^2(X_f).\tag{1}
\]

For (i\ne j), the two joins (A_i(Z)) and (A_j(W)) meet on the base (S\subset\{u=v=0\}). Moving divisor representatives on the smooth surface makes intersections transverse: their tangent directions in the binary plane are the two independent root directions, and their remaining intersection is exactly that of (Z) and (W) on (S). The refined formula, extended bilinearly to arbitrary divisor classes, is

\[
A_i(Z)\cdot A_j(W)=(Z\cdot W)_S\qquad(i\ne j).\tag{2}
\]

The root-incidence symmetry and (1) now determine the same-root pairing. Intersect (1) with (A_j(W)): its right side is (m\deg W), while seven terms on the left are (2). Hence

\[
A_j(Z)\cdot A_j(W)=\deg Z\deg W-7(Z\cdot W)_S.\tag{3}
\]

For two distinct roots set (D_{ij}(Z)=A_i(Z)-A_j(Z)). Equations (2)–(3) give the exact smooth-fibre law

\[
\boxed{D_{ij}(Z)\cdot D_{ij}(W)
=2\deg Z\deg W-16(Z\cdot W)_S
=-16(Z_{\rm prim}\cdot W_{\rm prim})_S.}\tag{4}
\]

The last equality uses (H_S^2=8) and (Z_{\rm prim}=Z-(\deg Z/8)H_S). Since primitive divisor classes are negative definite by Hodge index, (4) proves injectivity of (D_{ij}) on (NS(S)_{\mathbf Q}/\mathbf QH_S). Theory 244's character computation and Lefschetz ((1,1)) give this space dimension **175**. Thus a selected smooth split octic has a native, rational, 175-dimensional algebraic join-difference image. The three Fermat-line pairings supply a 127-dimensional subimage; the previously traced plane-pair packet was only 49-dimensional. Relative to that packet the additional known line directions are 78, and the remaining 48 directions come from nonline divisors on (S). These 48 are constructive as joins once a divisor representative is supplied, but explicit equations for the representatives are still missing.

There is a broader fixed-(S) corollary, separate from the selected collision. For root-augmentation vectors (c,d\in\ker(\mathbf Q^8\xrightarrow{\sum}\mathbf Q)), put (A_c(Z)=\sum c_iA_i(Z)). The same diagonal/off-diagonal matrix gives
\[
A_c(Z)\cdot A_d(W)=-8(c\cdot d)(Z_{\rm prim}\cdot W_{\rm prim})_S.
\]
Both factors are nondegenerate, so all seven root-augmentation directions jointly give a **1225-dimensional algebraic image** on a smooth split fibre with the transverse Fermat surface held fixed. Only one 175-dimensional root-difference slice is selected by the present two-root collision. This high-rank special-family result must not be compared unguardedly with the 343-dimensional primitive Hodge target on a *very-general* split octic where the transverse binary forms vary.

For a line (L\subset S), adjunction gives (L^2=-6). Equations (2)–(4) yield (A_i(L)^2=43), (A_i(L)\cdot A_j(L)=-6), and (D_{ij}(L)^2=98); lines meeting once or not at all give (-14) or (2). These exactly recover the Theory 241/244 Gram. The numerical checks and deliberate wrong-contact/missing-mixed hostiles are in `theory245-global-join.json`; the geometry above, not the code, proves (1)–(4).

There is an explicit witness that the enlargement is not merely a rank extrapolation. Let η⁸=-1, ω⁸=1, let the old 64 lines be (L_{ab}:y_1=ηω^a y_2,\ y_3=ηω^b y_4), and choose the cross-pair line (M:y_1=η y_3,\ y_2=η y_4). Then (M\cdot L_{ab}=1) exactly when (a=b), and zero otherwise. By (4), (D(M)· D(L_{ab})=-14) on the eight diagonal labels and (2) on the other 56. This vector has zero row and column sums. The old Gram is (128(P\otimes P)), hence the squared norm of its orthogonal projection is ((8\cdot14^2+56\cdot2^2)/128=14). Since (D(M)^2=98), the orthogonal residual has square (84>0). Thus this *explicit* smooth-octic plane-pair difference and its cone limit lie outside the old 49-dimensional packet. The full 127 line rank still uses the inherited independent surface-character calculation.

## The selected collision and semistable return

Take (f_s=(u^2-s^2v^2)G_6(u,v)), with (G_6) squarefree, (G_6(0,1)\ne0), and (s\ne0) avoiding the other six roots. Then (X_s) is smooth and the roots (p_\pm=[\pm s:1]) are ordered. The ideals ((u\mp sv,I_Z(y))) defining (A_\pm(Z)) become constant after the linear coordinate change (u\mapsto u\mp sv), so each join is flat over the ordered (s)-base. Their difference (D_s(Z)) is an honest horizontal relative Chow class, not merely a prelog candidate.

Put (t=s^2=r^8), so (s=r^4), and use the Theory 240 weighted semistable model. The weighted initial equations of the joins on its exceptional component are the two cone equations (Q_\pm(Z)). Both restrict on the double locus (T=0) to the same (Z), while the strict-transform components of the two joins agree. Consequently the central difference has componentwise packet ((Q_+(Z)-Q_-(Z),0)), ordered as (exceptional (D_1), strict transform (D_2)), and its double-stratum restriction is zero. This is a positive **native specialization** for this particular smooth split family, not a converse to prelog compatibility. The regular-model hypothesis in the prelog specialization theorem remains necessary; after ramified base change without a regular model only the appropriately saturated statement is available.

More explicitly, in homogeneous weighted radial coordinates (u=λ^4x, y=λ Y, r=λ T), the two root equations become λ⁴ ((x\mp T^4)=0) and the homogeneous ideal (I_Z(y)) has initial ideal (I_Z(Y)). The leading exceptional equation has a factor (G_6(0,1)\ne0), absorbed by the same unit normalization used in Theory 240. Working only in the (T=1) chart would miss the double locus (T=0). On the coarse (t)-disc the root swap sends (D_s(Z)) to (-D_s(Z)), so a nonzero labelled class does not descend as a single-valued class; the ordered (s)-cover is intrinsic to this construction.

The specialization gives a geometric comparison of the *algebraic join differences* with their cone limits. It does **not** identify individually labelled real thimbles, fix the integral Thom–Sebastiani normalization, calculate the full nearby lattice, or construct a 175-direction family on a nonsplit octic. The condition that (g) stays fixed is essential. Under a general (y)-deformation, a fixed (Z\subset S) need not lie on the deformed surface, so the join equations cease to define cycles. Their Hodge persistence and possible replacement cycles are separate questions. A special-fibre or split-family lift cannot discharge the classical Hodge benchmark for general smooth octics.

## Authority and sources

Equations (1)–(4) and the flat join construction are receiver-local algebraic arguments, independently attacked in this campaign. The rank 175 and 127 inputs are inherited exact character computations from Theory 244. The statement that specializations of generic Chow classes land in the prelog ring, under a regular total space and reduced SNC fibre, follows the version-pinned primary source: Böhning–Graf von Bothmer–van Garrel, *Prelog Chow rings and degenerations*, [arXiv:1911.08930v3](https://arxiv.org/abs/1911.08930), mirrored source-tar SHA-256 `bd27d94f818fa5b0fa31bf1d2e587481d8b54e37eb86206ec73398573574e1b2`. The source proves no converse lift. The semistable receiver and its weighted equations are inherited from Theory 240; this campaign extends their addressed line calculation to arbitrary divisors by the unchanged homogeneous ideal (I_Z(y)).
