# The quadrilateral unfolding corner

Status: exact finite family; joint uniformity remains open. Date: 2026-09-06.

The Work 1469 rhombus belongs to an explicit family of exact graphs in
$T^*\mathbb R$.  Write $f_i(q)=a_iq^2+b_iq$ and, in brane order
$0,1,2,3$, take

$$
\begin{aligned}
f_0&=\tfrac12q^2+q,&
f_1&=\tfrac{-1+r}{2}q^2+(1+r)q,\\
f_2&=\tfrac{1+r}{2}q^2-q,&
f_3&=-\tfrac12q^2-q,
\end{aligned}
\qquad 0\le r\le\tfrac14.
\tag{1470.1}
$$

In cyclic order $(0,3,2,1)$, the graphs of $\varepsilon df_i$ have vertices,
with the vertical coordinate divided by $\varepsilon$,

$$
(-1,0),\quad(0,-1),\quad
\left(1+\frac r2,\frac{r(3+r)}2\right),\quad
\left(\frac r{2-r},\frac2{2-r}\right).
\tag{1470.2}
$$

All four turns are positive on the closed interval.  The scaled area is

$$
\frac{r^3+4r^2-16}{4(r-2)}>0,
\tag{1470.3}
$$

and Suzuki's collision diagnostic is

$$
(p_3-p_1)(p_4-p_2)
=\frac{r(4+r)}{2(2-r)}.
\tag{1470.4}
$$

Thus $r=0$ is exactly the non-generic rhombus of Theorem 3.2, while every
$0<r\le1/4$ is a generic convex quadrilateral in the positive case of
Theorem 3.1.  At $r=1/4$ the vertices are

$$
(-1,0),\ (0,-1),\ (9/8,13/32),\ (1/7,8/7),
$$

all six affine intersections are finite, and the product is $17/56$.
[Suzuki source](https://arxiv.org/abs/2603.12818).

This yields a genuine two-parameter corner.  The scale $\varepsilon$ collapses
the exact graphs; the parameter $r$ resolves the internal tree edge.  Suzuki's
two fixed-quadrilateral results control $\varepsilon\to0$ at $r=0$ and at each
fixed $r>0$, respectively.  They do **not** give a right inverse or convergence
estimate uniform as $r\to0$.  In the generic proof the internal convergence
region itself moves.  No joint rate connecting $r$, $\varepsilon$, and the
conformal degeneration is inferred.

The result therefore identifies the right missing lemma: a uniform corner
estimate across a vanishing internal edge.  It remains a local affine
$T^*\mathbb R$ laboratory, not a painted torus theorem, an orientation count,
or a determination of integral $q_3/F_2$ coefficients.

Evidence:
[`evidence/quadrilateral-unfolding-corner-v1.json`](evidence/quadrilateral-unfolding-corner-v1.json).

> **Freeze evidence, not ontology.**
