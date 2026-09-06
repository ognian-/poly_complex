# Nonlinear section gauge and strictification theorem

Status: proved for linear category extensions with arbitrary kernel ideal.
Date: 2026-09-06.

Retain the setting of the normalized section-curvature theorem.  Let
\(a(f)\in I\) be a normalized vertical one-cochain and put
\(s'(f)=s(f)+a(f)\).  Direct expansion gives

\[
 \boxed{
 \kappa_{s+a}(g,f)=\kappa_s(g,f)
 +s(g)a(f)+a(g)s(f)-a(gf)+a(g)a(f).}
\tag{NG.1}
\]

The last term is intrinsic: a general kernel ideal is closed under products
but is not square-zero.  If

\[
 (\delta_s a)(g,f)=s(g)a(f)+a(g)s(f)-a(gf),
 \qquad (a\smile a)(g,f)=a(g)a(f),
\]

then \(s+a\) is strict precisely when it solves the finite
Maurer--Cartan equation

\[
 \boxed{\kappa_s+\delta_sa+a\smile a=0.}
\tag{NG.2}
\]

This is an equality of typed vertical arrows.  It is not an analogy or a
linearized approximation.

## Sharp quadratic witness

Use

\[
 \mathbb Q[t]/(t^5)\longrightarrow\mathbb Q[t]/(t^2),
\]

the coefficientwise section \(s\), and the vertical linear cochain
\(a(1)=0,\ a(t)=t^2\).  At \((t,t)\),

\[
 \kappa_s(t,t)=t^2,
\qquad
 \kappa_{s+a}(t,t)=t^2+2t^3+t^4.
\]

The four linear terms in (NG.1) produce \(t^2+2t^3\).  The omitted amount is
exactly \(t^4=a(t)^2\), so a linear coboundary law is false.

By contrast, for

\[
 \mathbb Q[t]/(t^3)\longrightarrow\mathbb Q[t]/(t^2),
\]

the kernel is square-zero.  Every product of two vertical cochains vanishes,
and (NG.1) becomes the ordinary additive gauge formula.  The executable
artifact checks the full nonlinear identity on 625 pairs in the degree-five
extension and the square-zero reduction on the same coefficient grid.

## Consequence for the unified lineages

There are now two genuinely different regimes:

\[
 \begin{array}{c|c}
 I^2=0 & \text{linear cocycle/coboundary sector}\cr
 I^2\ne0 & \text{curved gauge sector with }a\smile a.
 \end{array}
\]

Receiver composition can occupy the second regime, while secondary
intertwining defects and some ETP lifts occupy lower or square-zero ranks.
Their similar diagrams therefore do not justify identifying their
coefficients.

An admissibility condition is also not preserved merely because \(a\) is
vertical: the transformed section must separately remain in its admissible
fibre.

> **Freeze evidence, not ontology.**
