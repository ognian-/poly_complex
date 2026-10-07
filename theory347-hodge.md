# Theory347: an actual rational four-factor CM surface switch

This is an advisory, independently reconstructed **native product instance** of the selected surface criterion, with an exact cohomology companion. It supplies the surface, all four rational Hodge maps, a nonzero period, actual algebraic divisor kernels and actual rational codimension-two cycle representatives. Root alone adjudicates atlas publication. `automatic_promotions = 0`.

The instance uses (K=\mathbf Q(i)), whose two odd sign functions force every four-factor relation to be a permutation of its two-type multiset. It is therefore a small/permutation switch. It does **not** produce the non-permutation switches over general Galois CM fields or reconstruct the source's arithmetic/theta producer, universal CM Hodge theorem or its claimed consequences. The native result is stronger than a source recap and narrower than that general producer.

Baseline: repository commit `03b41f7af7ad094b7f20c257a9759e152f1850d6`, the campaign's frozen scope and blind halo in [theory347-scope.md](theory347-scope.md) and [theory347-blind-halo.json](theory347-blind-halo.json). Source lead: `literature/october-2026-high-value/mechanisms/batch-0118-cm-priority-v1.jsonl:5`. The card's relative `../openai/math` locator resolves to the read-only clone `/home/ogi-agent/github/openai/math`. Its `02-tensors.tex:332–398` and `03-surface.tex:10–124` have the card's exact digests, respectively `e7b6dee31ff3296e6fe1cbfda70441de47b5c6042c0a7216ac52b8b68eaa7e2f` and `0faa31073f2eec34a82a2ce7554dcc903c8136bb4bffc43d73a85bffee672d5b`. Supplemental type/action anchors `02-tensors.tex:195–259,306–330` were read to fix the native embedding labels. The general reduction in the first selected span remains source-scoped; the following local geometry is derived here.

## The surface, CM types and rational maps

Let (C) be the smooth projective elliptic curve (y^2=x^3-x), with origin at infinity. Its algebraic automorphism

\[
\rho(x,y)=(-x,iy)
\]

fixes the origin, has square ([-1]), and satisfies (\rho^*(dx/y)=i\,dx/y). Thus (\rho=[i]). Its period lattice is homothetic to (\mathbf Z[i]): a lattice stable under (i) is a rank-one fractional ideal over the Euclidean domain (\mathbf Z[i]). Choose positively oriented Betti generators (a,b\in H^1(C,\mathbf Q)) with (\int_C a b=1), so the holomorphic and antiholomorphic lines have generators

\[
\omega_+=a+ib,\qquad \omega_-=a-ib,
\qquad \rho^*a=-b,\quad \rho^*b=a.
\]

These are algebraic Betti coefficients, not an assertion that normalized analytic periods are algebraic.

Write (G_K=\{1,c\}). For (s=\pm1), let (v_s(1)=s), (v_s(c)=-s), and realize the source (B(v_s)) as the same geometric curve (C), with transported field action (i\mapsto[s i]^*) on cohomology. Identify (U(v_s)=K) with (H^1(C,\mathbf Q)) by the rational basis map

\[
1\longmapsto a,\qquad i\longmapsto-sb.
\]

This is field-linear: multiplication by (i) on the source intertwines with (s\rho^*). The identity-label eigenvector (1-i(i\in K)) maps to (a+i s b); its type is ((1,0)) exactly when (v_s(1)=1). The conjugate-label vector (1+i(i\in K)) maps to (a-i s b). This verifies the entire rational source Hodge realization, including the negative type, rather than identifying its labels by complex type alone.

Choose

\[
(v_1,v_2,v_3,v_4)=(v_+,v_-,v_-,v_+),\qquad
\lambda=(1,1,c,c).
\]

At both (g=1,c), (v_1(g)+v_2(g)=v_3(g)+v_4(g)=0); consequently the complete conjugate balance (v_1(g)+v_2(g)-v_3(g)-v_4(g)=0) holds. No other scalar conjugate yields a new (K)-label.

Set (S=C\times C), and take (f_1=f_2=\operatorname{pr}_1), (f_3=f_4=\operatorname{pr}_2). Define (h_j=f_j^*) after the preceding rational source identification. They are **rational Hodge maps** (U(v_j)\to H^1(S,\mathbf Q)), and the source criterion's integers (m_j) are all 1. Their matrices, with source columns (1,i) and surface rows (a_1,b_1,a_2,b_2), are

\[
M_1=\begin{pmatrix}1&0\\0&-1\\0&0\\0&0\end{pmatrix},\quad
M_2=\begin{pmatrix}1&0\\0&1\\0&0\\0&0\end{pmatrix},\quad
M_3=\begin{pmatrix}0&0\\0&0\\1&0\\0&1\end{pmatrix},\quad
M_4=\begin{pmatrix}0&0\\0&0\\1&0\\0&-1\end{pmatrix}.
\]

Let (\alpha_j) be the preceding eigenvector of source label (\lambda_j). In the geometric (C)-basis their physical Hodge signs are (\epsilon=(+,-,+,-)), so their pullbacks are (\omega_{+,1},\omega_{-,1},\omega_{+,2},\omega_{-,2}). Therefore

\[
k=\int_S h_1\alpha_1 h_2\alpha_2 h_3\alpha_3 h_4\alpha_4
=(-2i)^2=-4\ne0.
\]

The equality uses (\omega_+\omega_-=-2i\,ab) on each curve and the complex product orientation. It is also independently checked as a (4\times4) determinant.

## A functional from an actual surface cycle

Let (A=\prod_j B(v_j)=C^4) and (f=(f_j)). The map (f(u,v)=(u,u,v,v)) is a closed embedding of degree 1 onto (\Delta_{12}\times\Delta_{34}). Hence

\[
z=f_*[S]=[\Delta_{12}]\,[\Delta_{34}]\in\mathrm{CH}^2(A),\qquad
Z=\operatorname{cl}(z)\in H^4(A,\mathbf Q)
\]

is an actual algebraic cycle. Put (t_\alpha=\alpha_1\alpha_2\alpha_3\alpha_4\in H^4(A,K)). The projection formula gives (\int_A Zt_\alpha=-4). This realizes a nonzero **functional** on the switch line. (Z) has additional Künneth components and is not itself the pure switch tensor.

## Explicit opposite-label divisor kernels

For one old/new pair (C\times C'), use the order (a,b,a',b'). Let (F_1=\{0\}\times C'), (F_2=C\times\{0\}), with classes (ab,a'b'), and let (\Gamma_\rho\) denote the graph ((u,\rho u)). Define actual integral divisor combinations

\[
T=[\Delta]-[F_1]-[F_2],\qquad
R=[\Gamma_\rho]-[F_1]-[F_2].
\]

Their entire cycle classes are

\[
\operatorname{cl}(T)=ba'-ab',\qquad
\operatorname{cl}(R)=aa'+bb'.
\]

For example the graph restricts (a',b') to (-b,a); all six pairings against a basis of (H^2(C^2,\mathbf Q)) verify the displayed formula. There is no unproved projection of an arbitrary divisor onto its pure (H^1\otimes H^1) component: subtraction of the two **actual fibers** already realizes that component as a divisor combination.

For slot (j), choose (\beta_j=\omega_{-\epsilon_j}'\) on the copied curve, which has the required opposite field label (c\lambda_j). Then the explicit algebraic-coefficient divisor

\[
d_j=R_j+i\epsilon_j T_j\in\mathrm{CH}^1(C_j\times C_j')_K
\]

has entire class (D_j=\alpha_j\beta_j), because

\[
(a+i\epsilon b)(a'-i\epsilon b')
=aa'+bb'+i\epsilon(ba'-ab').
\]

Every scalar conjugate of this divisor tensor has two opposite Hodge types. Only centrality of (c) inside (G_K) is involved. The concrete formulas give algebraic cycles without invoking the general Lefschetz/scalar-descent supply step. These are divisors with coefficients in (K), and need not be single rational cycle classes. “Rational cycle” here refers to coefficients in (\mathrm{CH}(X)_\mathbf Q) on a fixed complex variety; it does not mean a cycle defined over the number field (\mathbf Q).

## Pushforward to a vector, codimension and rational cycles

On (A\times A'), let (q_j) select the (j)-th old/new pair and let (p,p') be the old/new projections. Put (\mathcal K=\prod_j q_j^*d_j). Order all old slots before all new slots. Moving each new degree-one factor past the later old ones makes (3+2+1=6) Koszul swaps. Thus

\[
\operatorname{cl}(\mathcal K)=(-1)^6t_\alpha t_\beta=t_\alpha t_\beta,
\qquad t_\beta=\beta_1\beta_2\beta_3\beta_4.
\]

Since (\deg_A t_\alpha=4), only the complementary old degree of (Z) contributes. Proper pushforward of these actual cycle combinations defines

\[
W=p'_*\bigl(p^*z\cdot\mathcal K\bigr)\in\mathrm{CH}^2(A')_K,
\qquad \operatorname{cl}(W)=-4t_\beta.
\]

The exact codimension is (2+4-4=2); the cohomological degree is (4+8-8=4). In contrast to (Z), the output is a **vector** on the pure tensor line. The copied labels are ((c,c,1,1)). Scalar coefficient conjugation on the same fixed complex (A') sends (t_\beta) to the required ((1,1,c,c)) vector (t_\alpha) and preserves the rational cycle span. The copied factors are identified with the original curves and transported actions.

To make rational cycle supply completely explicit, define (\mathcal K_R=\operatorname{Re}\mathcal K), (\mathcal K_I=\operatorname{Im}\mathcal K) by expanding the four factors (R_j+i\epsilon_jT_j) **in the cycle group**. An even subset (J\subseteq\{1,2,3,4\}) supplies the term

\[
(-1)^{|J|/2}\Bigl(\prod_{j\in J}\epsilon_j\Bigr)
\prod_{j\in J}T_j\prod_{j\notin J}R_j
\]

of (\mathcal K_R). For an odd subset, the analogous coefficient in (\mathcal K_I) is ((-1)^{(|J|-1)/2}\prod_{j\in J}\epsilon_j). Each is a sum of eight actual rational divisor products. The rational cycles

\[
C_R=-\tfrac14p'_*(p^*z\cdot\mathcal K_R),\qquad
C_I=-\tfrac14p'_*(p^*z\cdot\mathcal K_I)
\]

have classes (\operatorname{Re}t_\beta) and (\operatorname{Im}t_\beta). They are independent, nonzero rational classes, each having eight nonzero exterior coefficients. Their (K)-span contains (t_\beta=\operatorname{Re}t_\beta+i\operatorname{Im}t_\beta). The pure (K)-tensor itself is not relabelled a rational class.

An alternate native path is available precisely because this switch is a two-type permutation. On (A') use the same (R_{12},T_{12},R_{34},T_{34}). The classes of

\[
\widetilde C_R=R_{12}R_{34}-T_{12}T_{34},\qquad
\widetilde C_I=-R_{12}T_{34}-T_{12}R_{34}
\]

are the same real and imaginary tensors, since (t_\beta=(R_{12}-iT_{12})(R_{34}-iT_{34})) at the level of cycle classes. The companion checks this independent product route against the surface pushforward route. It asserts equality **of cycle classes**, not rational equivalence of the two cycle constructions or Chow idempotence.

## Hostile control and verification boundary

Take (D=\mathbf C/(\mathbf Z+i\sqrt2\,\mathbf Z)), a projective elliptic curve, and (S_*=D^2). Its holomorphic generator in a rational Betti basis is (a+i\sqrt2 b). Holomorphic/antiholomorphic generators from the two factors give the same physical sign pattern ((+,-,+,-)) and a nonzero complex period ((-2i\sqrt2)^2=-8).

Nevertheless (\operatorname{Hom}_{\mathrm{Hdg}}(U(v_s),H^1(D^2,\mathbf Q))=0) for both (s=\pm1). For one factor, write a rational map from the square-lattice Hodge structure as (M=\left(\begin{smallmatrix}p&q\\r&s\end{smallmatrix}\right)). Preserving the holomorphic line forces (r=-\sqrt2 q) and (s=\sqrt2 p). Irrationality of (\sqrt2) forces all four rational entries to vanish. Projection to either factor proves the product assertion. The two source types are isomorphic as rational Hodge structures through field conjugation, so the argument covers both. This counterexample has even a nonzero **rational-valued** complex period, but no required rational source-map images. It therefore fails the source's complex-span hypothesis. Complex classes, algebraic Betti coefficients and a nonzero period do not supply the missing rational maps.

[apoly/theory347_hodge.py](apoly/theory347_hodge.py) uses only exact `Fraction` arithmetic and (K=\mathbf Q(i)). The frozen evidence contains all 256 kernel coefficients and the full 16-coefficient output, source digests and provenance. [tests/test_theory347_hodge.py](tests/test_theory347_hodge.py) verifies rational map/Hodge intertwiners, every source eigenlabel, both conjugate balances, every graph divisor pairing, opposite-label kernels, the six-swap sign, the full pushforward, rational cycle extraction and the alternate product cycles. A separate determinant and insertion-sort alternating product reconstruct the essential numerical identities. Hostiles reject changed labels/types, an incorrect kernel, zero-period repeated forms, wrong degree, complex-only source images, altered geometry and coefficient/type coercions.

The executable receiver exports one strictly typed native fixture. Changing the curve, rational maps, labels, orientation, divisor count or coefficient authority requires new receiver-local adjudication and is rejected; it is not a generic CM/Hodge service. Its `INPUT_SORT`, `OUTPUT_SORT`, `MODES`, `fixture`, `receive_packet` and `certificate` are integration hooks, with integer `automatic_promotions=0` preserved.

Authority: the displayed native geometry and Chow representatives have written proofs; finite cohomology/sign/degree identities have an exact computational receipt and independent algorithms. There is no Lean kernel proof, imported arithmetic producer or whole-source verification. The standing classical Hodge client retains its global producer and functoriality debt. The strongest successor is a **non-permutation higher-CM quadruple**, with complete type data and actual rational maps to one specified projective surface having a nonzero required-label period. That geometric producer, rather than a new search or a complex period alone, reopens the general switch frontier.
