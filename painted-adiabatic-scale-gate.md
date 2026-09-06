# Quantitative painted adiabatic scale gate

Status: exact conditional theorem; three witnessed lemmas remain. Date:
2026-09-06.

Let $u^{\rm app}_{\varepsilon,r}$ be an approximate solution associated to a
painted Morse tree.  Suppose the rescaled linearization has a right inverse
$Q_{\varepsilon,r}$ and constants $A,C,L,\alpha>0$, uniform in the coupling,
translation, $J_3$ collars, the Work 1470 edge parameter $r$, and
$\varepsilon$, such that

$$
\begin{aligned}
\|Q_{\varepsilon,r}\|&\le C,\\
\|\mathcal F(u^{\rm app}_{\varepsilon,r})\|&\le A\varepsilon^\alpha,\\
\|D\mathcal F(u)-D\mathcal F(v)\|&\le L\|u-v\|.
\end{aligned}
\tag{1477.1}
$$

Then the contraction argument applies uniformly for

$$
\boxed{
\varepsilon\le\varepsilon_0
=\min\left\{\varepsilon_{\rm cap},
(4AC^2L)^{-1/\alpha}\right\}.}
\tag{1477.2}
$$

Indeed $2C^2LA\varepsilon^\alpha\le1/2$, and there is a unique zero in
the declared Newton ball with

$$
\|u-u^{\rm app}\|\le2CA\varepsilon^\alpha.
\tag{1477.3}
$$

Compactness and no escape are already available in the admissible-data
class, and ordinary/translation-equivariant positive-scale regularity has
been constructed.  The conditional theorem therefore leaves three exact
inputs:

1. **PA-LIN:** prove the Work 1476 tree-spliced right-inverse estimate.
2. **PA-NL:** construct the approximate maps and uniform residual/quadratic
   bounds, compatible with all collars.
3. **PA-Z2:** prove the same linear bound on both signed reflection blocks.

PA-LIN and PA-NL must cover all three ratios

$$
r/\varepsilon\to0,qquad
r/\varepsilon\to\lambda\in(0,\infty),qquad
r/\varepsilon\to\infty.
\tag{1477.4}
$$

These are the collapsed, balanced, and resolved internal-edge regimes.
Each open lemma has a falsifier: respectively a normalized near-kernel
sequence, a parameter sequence violating every proposed uniform defect or
Lipschitz bound, or a nonzero signed cokernel vector at a reflection-fixed
solution.

Fukaya--Oh/Iacovino give fixed-data correspondences, Ma'u gives gluing after
regular isolated inputs, and Suzuki controls fixed quadrilateral regimes.
None supplies PA-LIN, PA-NL, or their joint corner uniformity.  Consequently
the uniform set-level correspondence is a rigorous conditional result; no
oriented integral six-facet identity is yet authorized.

Evidence:
[`evidence/painted-adiabatic-scale-gate-v1.json`](evidence/painted-adiabatic-scale-gate-v1.json).

> **Freeze evidence, not ontology.**
