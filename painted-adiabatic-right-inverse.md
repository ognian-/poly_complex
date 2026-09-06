# Painted adiabatic right-inverse theorem and residual

Status: fixed-norm no-go and scalar rescaling proved; full spliced estimate
open. Date: 2026-09-06.

The explicit pairwise Hessians have $|\det H|\ge7/4$ and
$\|H\|_\infty\le27/2$.  Hence their smallest singular value is at least
$7/54$.  If each graph potential is perturbed by less than $7/216$ in
$C^2$ operator norm, a pairwise difference changes by at most $7/108$ and
retains the gap

$$
\lambda_0=7/108.
\tag{1476.1}
$$

## A fixed-norm uniform inverse is impossible

The slow asymptotic block already contains the scalar model

$$
A_{\varepsilon,\lambda}=\partial_\tau+\varepsilon\lambda.
\tag{1476.2}
$$

On $L^2(\mathbb R)$ its Fourier multiplier gives

$$
\|A_{\varepsilon,\lambda}^{-1}\|\ge
\frac1{\varepsilon|\lambda|}.
\tag{1476.3}
$$

Thus no right inverse can be uniformly bounded in fixed Sobolev norms as
$\varepsilon\to0$.  This is a theorem, not an unresolved estimate.

## The correct rescaling

Put $\sigma=\varepsilon\tau$ and choose
$\delta_\varepsilon=\varepsilon\delta_0$ with
$\delta_0=7/216$.  The transported norms are

$$
\begin{aligned}
\|\xi\|_{X_\varepsilon}
&=\varepsilon^{1/p}\|\xi\|_{L^p_\tau}
 +\varepsilon^{1/p-1}\|\partial_\tau\xi\|_{L^p_\tau},\\
\|\eta\|_{Y_\varepsilon}
&=\varepsilon^{1/p-1}\|\eta\|_{L^p_\tau},
\end{aligned}
\tag{1476.4}
$$

with weight $e^{\delta_0|\sigma|}$.  Dividing (1476.2) by $\varepsilon$
then gives $\partial_\sigma+\lambda$, whose scalar inverse bound at
$\lambda_0$ is at most

$$
(\lambda_0-\delta_0)^{-1}=216/7.
\tag{1476.5}
$$

## The exact remaining lemma

Away from nodal collars and with $\varepsilon\ge\varepsilon_{\min}>0$,
regularity plus compactness gives a uniform inverse.  At fixed positive
scale, Ma'u's gluing parametrix applies conditionally to regular isolated
factors with product-like data.  Neither statement reaches the adiabatic
face.

The full missing estimate is now

$$
\|\xi\|_{X_{\varepsilon,r}}
\le C\left(
\|D_{\varepsilon,r,\rho,u}\xi\|_{Y_{\varepsilon,r}}
+\|\Pi_{\rm match}\xi\|
\right),
\tag{1476.6}
$$

uniformly in $\varepsilon$, all $J_3$ collars, reflection blocks, and the
Work 1470 short-edge parameter $r$.  Here $\Pi_{\rm match}$ records the
finite-dimensional kernel and vertex-matching modes.  On its complement,
(1476.6) must produce $Q$ with $DQ=1$ and $\|Q\|\le C$.

The limiting input is surjectivity of every painted Morse-tree operator and
compatibility of its edge and vertex matching maps.  Failure has a concrete
witness: $\varepsilon_n\to0$ and unit vectors
$\xi_n\perp\Pi_{\rm match}$ with $\|D_n\xi_n\|\to0$.  A proof must rule out
the short-edge, balanced, and long-edge ratio regimes, rather than invoke a
fixed-quadrilateral theorem.

Evidence:
[`evidence/painted-adiabatic-right-inverse-v1.json`](evidence/painted-adiabatic-right-inverse-v1.json).

> **Freeze evidence, not ontology.**
