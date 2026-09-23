# Theory 246 — same-object Chow/Betti/filtered comparison for both joins

The carrier is the **same smooth Fermat octic fourfold**
\(X=\{\sum_{i=0}^5z_i^8=0\}\).  For a 2+4 coordinate split let \(B=S\),
the Fermat surface, and let \(W\to S\) resolve the join of \(S\) to one
binary root.  For a 3+3 split let \(B=C\times C'\), with the resolved join
\(W=\mathbf P_B(\mathcal O(-1,0)\oplus\mathcal O(0,-1))\).
In both cases \(\pi:W\to B\) is a \(\mathbf P^1\)-bundle and
\(j:W\to X\) is proper onto a three-dimensional join locus.  The map
\[
J_B=j_*\pi^*:CH^1(B)_{\mathbf Q}\longrightarrow CH^2(X)_{\mathbf Q}
\tag{1}
\]
is algebraic.  In the 2+4 case, taking signed sums of the eight labelled
root maps gives the root-augmentation version of Theory 245.  In the 3+3
case, a rational divisor in the \(H^1(C)\otimes H^1(C')\) summand of
\(H^2(B)\) gives the 180 missing Fermat Hodge directions described in
[`theory246-fermat-join-closure.md`](theory246-fermat-join-closure.md).

With the Tate convention \(\mathbf Q(p)=(2\pi i)^p\mathbf Q\), the
cycle-class and algebraic de Rham comparison maps form, for each \(B\),
the commuting diagram
\[
\begin{array}{ccc}
CH^1(B)_{\mathbf Q}&\xrightarrow{\ J_B\ }&CH^2(X)_{\mathbf Q}\\
\downarrow {\rm cl}_{B,B}&&\downarrow {\rm cl}_{B,X}\\
H^2_B(B,\mathbf Q(1))&\xrightarrow{j_*\pi^*}&H^4_B(X,\mathbf Q(2))\\
\downarrow {\rm per}_{B}&&\downarrow {\rm per}_{X}\\
H^2_{\rm dR}(B)&\xrightarrow{j_*\pi^*}&H^4_{\rm dR}(X).
\end{array}                                                     \tag{2}
\]
The bottom row is understood after extension to \(\mathbf C\).
Functoriality of flat pullback and proper Gysin with algebraic de Rham
comparison proves commutativity.  The images of the **algebraic cycle
classes** in the bottom row lie in \(F^1H^2_{\rm dR}(B)\) and
\(F^2H^4_{\rm dR}(X)\), respectively; general Betti classes in the
middle row need not have those filtration degrees.  Gysin raises Hodge
filtration by one.
This is the requested coefficient- and filtration-correct **same-\(X\)**
comparison, rather than an equality of unrelated dimensions on separate
fibres.  For an integral four-cycle \(\gamma\) and a codimension-two
algebraic class \(D\), the chosen normalization is
\[
\int_\gamma {\rm cl}_{\rm dR}(D)
=(2\pi i)^2\langle {\rm PD}(D),\gamma\rangle.            \tag{3}
\]
No integral saturation or global period matrix is inferred from (2).

There is a useful explicit coordinate for a selected plane.  Choose
\(\eta^8=-1\) and three paired linear equations
\(z_0=\eta_0z_1,\ z_2=\eta_1z_3,\ z_4=\eta_2z_5\), each
\(\eta_j^8=-1\).  Their plane \(A\subset X\) is a complete intersection
in \(\mathbf P^5\).  [Villaflor Loyola, Theorem 1.1](https://arxiv.org/pdf/1812.03964v5)
gives, in its Griffiths-residue convention,
\[
{\rm cl}_{\rm dR}(A)
=\tfrac18h_X^2-\tfrac14\operatorname{Res}
\left(\frac{\det\operatorname{Jac}(f_1,g_1,f_2,g_2,f_3,g_3)\,\Omega}{F^3}\right)^{2,2},
\tag{4}
\]
where \(F=\sum z_i^8=\sum f_jg_j\),
\(f_j=z_{2j}-\eta_jz_{2j+1}\), and
\(g_j=\sum_{k=0}^{7}z_{2j}^{7-k}(\eta_jz_{2j+1})^k\).
Direct differentiation gives
\[
\det\operatorname{Jac}(f_1,g_1,f_2,g_2,f_3,g_3)
=512\eta_0\eta_1\eta_2
\prod_{j=0}^{2}\sum_{k=0}^{6}\eta_j^k z_{2j}^{6-k}z_{2j+1}^k.
\tag{5}
\]
For a difference of two such planes, the \(h_X^2/8\) terms cancel.  This
supplies a genuine filtered-residue/period coordinate for the selected
Theory 245 line-join class, on the same \(X\) that carries its Chow class.
The exact tangent test in
[`theory246-nonsplit-ivhs.md`](theory246-nonsplit-ivhs.md) uses this
polynomial.  Formula (4) is not asserted for an arbitrary existential
curve-product divisor without an equation.  The diagram (2) still holds
for those divisors and is enough to place their classes in \(F^2\).

The source on Fermat-surface line periods
[arXiv:1705.00084v3](https://arxiv.org/abs/1705.00084) is retained as a
calibration of possible half-step phases on the *surface*; its formula is
not simply substituted for the fourfold period in (4).  Likewise the
very-general independently varying binary-form rank \(343\) in
[arXiv:2609.03784v1](https://arxiv.org/abs/2609.03784) has a different
carrier and cannot replace the fixed-Fermat target rank \(5881\).
