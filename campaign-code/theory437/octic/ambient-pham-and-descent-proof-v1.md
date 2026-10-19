# An ambient integral splitting for the actual octic orbit

This is an advisory mathematical proof for root review, not an atlas admission.
The receiver, the surface and its cycle normalization are exactly those in the
Theory436 manuscript. We retain the signed model

\[
X:x_0^8+x_1^8-x_2^8+x_3^8+x_4^8-x_5^8=0,
\quad \zeta=e^{2\pi i/8},\quad s=\sqrt2=\zeta-\zeta^3.
\]

The actual integral classes
\(b_{uvw}=g_{(0,u,0,0,v,w)}^*[S]-16h^2\), with
\((u,v,w)\in\{0,1\}^3\), have inherited Gram matrix \(1024I_8\).
Write \(L_S=\sum\mathbf Zb_{uvw}\) and \(V=L_S\otimes\mathbf Q\).
The new assertion is

\[
\boxed{V\cap H^4(X,\mathbf Z)=L_S.}\tag{A}
\]

Here the integral cohomology is torsion free: by Lefschetz, \(H_3(X,\mathbf Z)=0\),
and the universal coefficient theorem makes \(H^4(X,\mathbf Z)\) free. The proof
below exhibits eight actual integral topological cycles dual to the eight b's.
It does not identify the integral Betti lattice with a polynomial coefficient
lattice, and does not require a census of all middle homology classes.

## 1. Actual topological cycles and orientation

Put \(\eta=e^{\pi i/8}\), so \(\eta^2=\zeta\) and \(\eta^8=-1\).
The coordinate isomorphism

\[
z_j=x_j\quad(j\ne2,5),\qquad z_2=\eta x_2,\quad z_5=\eta x_5
\]

takes X to the all-plus Fermat fourfold. In its chart \(z_0=1\), let

\[
D=\{z_j=\eta t_j\ (1\le j\le5):t_j\ge0,\ \sum_{j=1}^5t_j^8=1\}.
\]

Orient D by \((-\partial_{t_1},\ldots,-\partial_{t_4})\), which here is
the same as the ordinary \((t_1,\ldots,t_4)\) orientation. Let \(\gamma_j\)
multiply coordinate j by \(\zeta\), and set

\[
\Phi_a=\gamma_1^{a_1}\cdots\gamma_5^{a_5}
             \prod_{j=1}^5(1-\gamma_j^{-1})D.\tag{1}
\]

Every boundary face cancels in the product, so this is an integral singular
4-cycle. Its image in projective homology is also integral. These are exactly
the oriented Pham cycles in Degtyarev–Shimada, published §2, Theorem2.1, after
the displayed coordinate transport. In the signed x chart the simplex has
\(x_1=\eta t_1,x_2=t_2,x_3=\eta t_3,x_4=\eta t_4,x_5=t_5\).
Only indices a in \(\{0,1\}^5\) will be needed for the splitting.

## 2. A pole-three period calculation with all constants

Let \(\alpha=(\alpha_0,\ldots,\alpha_5)\), with \(1\le\alpha_j\le7\)
and \(\sum\alpha_j=24\). On the all-plus fourfold consider

\[
\omega_\alpha=\operatorname{Res}
    \frac{z^{\alpha-1}\Omega_z}{(\sum z_j^8)^3}.
\]

The convention for an integral class is that its normalized period is
\((2\pi i)^{-2}\int\omega\); this is Villaflor Loyola, §3, Remark3.1.
In the chart and substitution above put \(g(t)=\sum_{j=1}^5t_j^8\) and
\(A=\sum_{j=1}^5\alpha_j/8=3-\alpha_0/8\). The rational form becomes

\[
-\eta^{24-\alpha_0}
       \frac{t_1^{\alpha_1-1}\cdots t_5^{\alpha_5-1}
                    dt_1\cdots dt_5}{(g-1)^3}.\tag{2}
\]

The minus sign is from \((1-g)^3=-(g-1)^3\), not a choice of orientation.
For \(\Theta=\sum_{j=1}^5(-1)^{j-1}t_j\,dt_1\cdots\widehat{dt_j}\cdots dt_5\),
direct differentiation gives

\[
d\left(\frac{t^{\alpha'-1}\Theta}{(g-1)^r}\right)
=8(A-r)\frac{t^{\alpha'-1}dt}{(g-1)^r}
 -8r\frac{t^{\alpha'-1}dt}{(g-1)^{r+1}}.
\]

Thus pole order three reduces cohomologically to pole order one with factor
\((A-1)(A-2)/2\). Choose as representative of the reduced residue class
\(\rho_\alpha=((A-1)(A-2)/2)t^{\alpha'-1}\Theta/8\).
The simplex D has boundary, so we do not assert that cohomological pole
reduction preserves an integral over D of an arbitrary representative.
We integrate this chosen \(\rho_\alpha\) on D and then apply the full
Pham difference operator. Only the resulting closed \(\Phi_a\) is used
for the cohomological period. Substituting \(u_j=t_j^8\) gives

\[
\int_D\rho_\alpha
=\frac{\prod_{j=1}^5\Gamma(\alpha_j/8)}
        {2\,8^5\Gamma(1-\alpha_0/8)}.
\]

This is the ordinary Dirichlet simplex integral and the two Gamma recurrences;
no inferred comparison constant occurs. Reflection converts the quotient to
\(\prod_{j=0}^5\Gamma(\alpha_j/8)\sin(\pi\alpha_0/8)/\pi\).
Combining (1), (2) and \((2\pi i)^2=-4\pi^2\) therefore yields

\[
\frac1{(2\pi i)^2}\int_{\Phi_a}\omega_\alpha
=\frac{\eta^{24-\alpha_0}}{8^6}
  \frac{\prod_{j=0}^5\Gamma(\alpha_j/8)}{\pi^3}
  \sin\frac{\pi\alpha_0}{8}
  \prod_{j=1}^5(1-\zeta^{-\alpha_j})\zeta^{a_j\alpha_j}.\tag{3}
\]

This reconstructs the actual affine comparison needed here. MMRV §2.4,
Propositions2.2–2.3 and equations(11)–(12) provide the same pole-reduction
and simplex-period mechanism on their larger affine receiver, but that
receiver's infinity map is not silently used as an integral isomorphism.

As an independent normalization control, apply (3) to the plane
\(z_1=\eta\zeta^{d_0}z_0,z_3=\eta\zeta^{d_1}z_2,
z_5=\eta\zeta^{d_2}z_4\). Its literal interleaved determinant gives primitive
residue coefficients \(128\eta^{k_0+k_1+k_2}\zeta^{\sum d_jk_j}\)
on characters \((k_0,8-k_0,k_1,8-k_1,k_2,8-k_2)\).
Reflection reduces (3) to the finite Fourier product and gives exactly

\[
s_8(d_0-a_1)s_8(d_1+a_2-a_3)s_8(d_2+a_4-a_5),
\quad s_8(0)=1,\ s_8(7)=-1,
\]

with all other residues zero. This is Degtyarev–Shimada Theorem2.2, including
its sign. Six changed/nonzero/zero cases are checked exactly in
`pham-probe-v1.json`. The general Fourier reduction, not those samples,
explains the agreement.

## 3. The eight-character simplification

The established source-normalized residue polynomial of \(b_{000}\) is

\[
Q=-2048s(x_0^4-x_1^4)(x_3^4-x_4^4)x_2x_5
              (x_2^4x_5^4-2x_0^2x_1^2x_3^2x_4^2).
\]

There are two groups of four characters. For \(\ell,r\in\{0,1\}\), add 4
at positions \(\ell\) and \(3+r\), starting either with
\((1,1,6,1,1,6)\) or with \((3,3,2,3,3,2)\). Denote the resulting set by
\(\mathcal A\), and attach \(\epsilon_\alpha=(-1)^{\ell+r}\).
The Q coefficients are respectively \(-2048s\epsilon_\alpha\) and
\(4096s\epsilon_\alpha\).

Duplication followed by reflection gives the exact identities

\[
\Gamma(1/8)^2\Gamma(5/8)^2\Gamma(3/4)^2=4\sqrt2\,\pi^3,
\qquad
\Gamma(3/8)^2\Gamma(7/8)^2\Gamma(1/4)^2=2\sqrt2\,\pi^3.
\]

The signed-to-all-plus coordinate change contributes
\(\eta^{-(\alpha_2+\alpha_5)}\), equal to i for the first group and −i
for the second. In both groups
\(\prod_{j=0}^5(1-\zeta^{-\alpha_j})=4\).
Substitution into (3), using \(\eta^{24}=-1\), now gives the particularly
small integer-period formula

\[
\boxed{(b_w,\Phi_a)=\frac18\sum_{\alpha\in\mathcal A}
 \epsilon_\alpha\zeta^{\sum_{j=1}^5\alpha_j(w_j+a_j)}.}\tag{4}
\]

The finite arithmetic program checks the unsimplified expression (3) against
(4) entry by entry. The Gamma identities above are analytic identities,
not fitted numerical constants or consequences of a desired Smith form.

## 4. Actual unit pairing and ambient saturation

For each \((u,v,w)\in\{0,1\}^3\), choose the actual integral cycle

\[
\Psi_{uvw}=\Phi_{(1-u,\,0,\,0,\,1-v,\,1-w)}.
\]

If \(u'\ne u\) or \(v'\ne v\), the corresponding pair of signed terms
in (4) cancels: its exponent sum is even and the two characters differ
by 4. When \(u'=u,v'=v\), those two sums contribute \(4i\) in the first
character group and \(-4i\) in the second. The remaining sum is

\[
\frac18\bigl(4i\zeta^{6(1-w+w')}-4i\zeta^{2(1-w+w')}\bigr)
=\delta_{ww'}.
\]

Consequently \((b_{u'v'w'},\Psi_{uvw})=\delta_{uu'}\delta_{vv'}\delta_{ww'}\).
For an arbitrary integral class \(v=\sum q_{uvw}b_{uvw}\in V\), each
\(q_{uvw}=(v,\Psi_{uvw})\) is an integer. This proves (A). Equivalently,
pairing with the eight actual \(\Psi\)'s is an integral retraction from
\(H^4(X,\mathbf Z)\) onto \(L_S\cong\mathbf Z^8\).

The ambient saturation result retains the inherited Gram \(1024I_8\) and
discriminant \(2^{80}\). A primitive sublattice need not be unimodular.
This result concerns precisely this eight-dimensional rational span;
it does not saturate the rank36 Aoki lattice or all Hodge classes of X.

## 5. Arithmetic field action on the actual cycle lattice

Let \(K=\mathbf Q(\zeta)\), \(G=(\mathbf Z/8)^\times\), and
\(\sigma_a(\zeta)=\zeta^a\). This paragraph concerns arithmetic
conjugation of algebraic cycle equations. It is different from MMRV
§2.5's action on the coefficient extension
\(H^4(X,\mathbf Q)\otimes\mathbf Q(\zeta)\), which fixes rational Betti
classes and permutes normalized character summands.

For a=3 or5, \(\sigma_a(s)=-s\). The actual torus equations of S are
\(Q_1=Ax_5^2-Bx_2^2, Q_2=sA^2U-x_2^4V,
Q_3=2A^4-x_3^8-x_4^8\). For
\(d=(0,0,1,0,0,1)\), direct substitution gives

\[
g_d^*(Q_1,Q_2,Q_3)=(iQ_1,-\sigma_a Q_2,Q_3).
\]

Thus \(S^{\sigma_a}=g_d^*S\) as the actual saturated schemes: the
coordinate-product saturation commutes with these invertible substitutions.
For a=1 or7 the seed equations are fixed. The eight source characters
satisfy \(g_d^*b_{000}=-b_{000}\). Together with
\(\sigma_a(g_w)=g_{aw}\), this computes an honest action on the lattice
of geometrically conjugated classes, not an action inferred from similarity
of polynomial fields. Coefficient conjugation of the actual source residue
formula gives the same four signed integer matrices.

With basis order 000,001,010,011,100,101,110,111, the generators act as follows:

| a | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
|---|---|---|---|---|---|---|---|---|
| 3 | −000 | 001 | 011 | 010 | 101 | 100 | 110 | −111 |
| 5 | −000 | −001 | 010 | 011 | 100 | 101 | −110 | −111 |
| 7 | 000 | −001 | 011 | 010 | 101 | 100 | −110 | 111 |

Therefore the integral G-module is

\[
L_S\cong \mathbf Z_{\chi_{\sqrt2}}^2\oplus
 \mathbf Z_{\chi_{\sqrt{-2}}}^2\oplus
 \mathbf Z[G/\langle5\rangle]^2.\tag{5}
\]

Its rational representation contains each of the four characters twice.
Its invariant lattice is generated by
\(c_1=b_{010}+b_{011},c_2=b_{100}+b_{101}\), with Gram \(2048I_2\).
In view of (A), this is also the full ambient integral invariant lattice
inside V for this action.

Finite pushforward for \(X_K\to X_{K^H}\), followed by base change, is the
cycle sum \(N_H=\sum_{a\in H}\sigma_a\); this follows from proper/flat
base change (Stacks tag02RF, Lemma42.15.1) and
\(K\otimes_{K^H}K\cong\prod_{a\in H}K\). Thus the matrices compute actual
transfer classes. The indices of \(N_H L_S\) in \(L_S^H\) are

| H | Fixed field | Fixed rank | Transfer index |
|---|---|---:|---:|
| {1} | K | 8 | 1 |
| {1,3} | Q(sqrt(−2)) | 4 | 4 |
| {1,5} | Q(i) | 4 | 16 |
| {1,7} | Q(sqrt2) | 4 | 4 |
| G | Q | 2 | 4 |

In particular, \(N_Gb_{010}=2c_1\) and \(N_Gb_{100}=2c_2\).
The actual Q-cycles \(\frac12p_*([g_{010}^*S]-16h^2)\) and
\(\frac12p_*([g_{100}^*S]-16h^2)\), with rational coefficients, represent
c1 and c2 after base change. This gives a concrete rational field-descent
theorem. The factor1/2 is explicit: the transfer index does not show that
all integral cycles defined over Q have even primitive coordinates. Nor
does a fixed class assert that its individual surface scheme descends to
the same smaller field. Integral Chow descent beyond these transfer classes
remains a separate question.

## 6. Source scope and a necessary-condition control

Aoki's Remark2.2 and join/deletion theorem already provide algebraicity of
the standard character pieces. Villaflor's Remark8.1 supplies necessary
integrality tests, not a converse based on the coefficient ring. The
inherited Aoki lattice gives a concrete illustration: the cross-pairing
matrix of its integral basis with the eight b's has Smith factors
\(256^{[8]}\). Hence \(b_{000}/2\) pairs integrally with every cycle of
that Aoki lattice and has integral even square256, but it is not ambient
integral, because its pairing with \(\Psi_{000}\) is1/2. Our new sufficiency
argument uses actual topological cycles unavailable in that algebraic test.

The fixed-plane primitivity theorem of Degtyarev–Shimada does not apply
directly to S. Their oriented Pham cycles do, and the explicit periods above
are the new receiver adapter. Aljovin–Movasati–Villaflor §3 confirms the
integral vanishing-cycle framework; its plane-specific period formula is
not applied to our non-plane support. These comparisons are bounded to
the cited exact passages, with no claim of exhaustive novelty priority.

All source bytes, outputs and guards are pinned in this directory. No
native atlas ports or formal Lean proof are asserted. Root admission and
independent scrutiny of (2)–(4) remain required; automatic_promotions=0.
