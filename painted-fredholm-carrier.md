# Painted positive-scale Fredholm carrier

Status: typed analytic carrier; section not yet regularized. Date: 2026-09-06.

For positive scale, the parameter base is

$$
B^+=[0,1/2]_s\times S^1_t\times(0,\varepsilon_{\rm cap}]_\varepsilon
\times J_3.
\tag{1472.1}
$$

Over a smooth $J_3$ parameter $\rho$, let $\Sigma_\rho$ be the quilted
four-point disk with boundary arcs labelled cyclically by

$$
L_i^{s,t,\varepsilon}=\operatorname{graph}
(\varepsilon,dh_i^{s,t}),\qquad i=0,1,2,3.
$$

Fix three incoming intersection generators $x_{01},x_{12},x_{23}$ and one
outgoing generator $x_{03}$.  For $p>2$, the configuration fibre consists of
weighted $W^{1,p}_{\delta(b)}$ maps with these boundary and asymptotic
conditions; its obstruction fibre is

$$
L^p_{\delta(b)}
\Omega^{0,1}_{j_\rho,J_b}(\Sigma_\rho,u^*T(T^*T^2)).
\tag{1472.2}
$$

A coherent Hamiltonian one-form $K_b$ and compatible almost-complex
structure $J_b$ would define

$$
\mathcal F(b,u)=(du-X_{K_b})^{0,1}_{j_\rho,J_b}.
\tag{1472.3}
$$

Its universal linearization is

$$
D_{(b,u)}(\eta,\xi)=D_u\xi+(\partial_b\mathcal F)\eta,
\tag{1472.4}
$$

including stabilized domain variations.  On a $J_3$ edge or vertex this is
a product of two or three component problems with the matching asymptotics
specified by the Work 1471 facet dictionary.  Floer data must be product-like
on every collar for these strata to be the boundary of the interior problem.

## Why $\varepsilon=0$ is a different fibre

For each fixed $\varepsilon>0$, the pairwise intersections are transverse,
so weights can be chosen below the nonzero spectrum of their asymptotic
operators.  But every tangent graph converges to the tangent zero section as
$\varepsilon\to0$.  Therefore the principal angles and smallest nonzero
asymptotic gaps tend to zero.  No fixed positive exponential weight remains
admissible over the closed scale interval.

Consequently the positive-scale problem is a stratified Fredholm carrier,
uniform on each $\varepsilon\ge\varepsilon_{\min}>0$.  The
$\varepsilon=0$ face is a Morse/gradient-tree object, not an ordinary fibre
of the same weighted bundle.  A genuine adiabatic closure must use
$\varepsilon$-dependent norms, rescaled strip coordinates, or an explicit
two-level Morse/Floer chart.

This Work specifies the Banach spaces, operator, parameters, ends, and
strata.  It does not construct coherent Floer data, solutions, surjectivity,
compactness, orientations, gluing, or a uniform right inverse.

Evidence:
[`evidence/painted-Fredholm-carrier-v1.json`](evidence/painted-Fredholm-carrier-v1.json).

> **Freeze evidence, not ontology.**
