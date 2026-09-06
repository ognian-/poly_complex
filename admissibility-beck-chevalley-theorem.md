# Admissibility Beck--Chevalley theorem

Status: proved for finite-dimensional rational polyhedral cones. Date:
2026-09-06.

Consider a commuting square

\[
\begin{array}{ccc}
V'&\xrightarrow{p}&V\\
\downarrow A'&&\downarrow A\\
W'&\xrightarrow{q}&W
\end{array}
\qquad(qA'=Ap)
\tag{BC.1}
\]

and a rational polyhedral cone \(C\subseteq V\).  There is always an
inclusion

\[
 A'(p^{-1}C)\subseteq q^{-1}(A(C)).
\tag{BC.2}
\]

The left side consists of fine admissible lifts; the right side consists of
points whose coarse images are admissible.

## Cartesian theorem

If (BC.1) is a pullback square of vector spaces, then

\[
 \boxed{A'(p^{-1}C)=q^{-1}(A(C)).}
\tag{BC.3}
\]

Indeed, a point \(w'\) on the right has \(q(w')=A(v)\) for some \(v\in C\).
The cartesian property gives a unique \(v'\) with \(p(v')=v\) and
\(A'(v')=w'\).  The converse is (BC.2).  Successive cartesian base changes
compose, so the equality is stable under nested folds.

## Comparison defect

Without the cartesian lifting property, only (BC.2) survives.  Put

\[
 K=A'(p^{-1}C),\qquad L=q^{-1}(A(C)).
\]

The admissibility Beck--Chevalley defect is the guarded inclusion
\(K\subseteq L\), not a fabricated quotient cone.  Polarity reverses it:

\[
 L^\vee\subseteq K^\vee.
\tag{BC.4}
\]

An extra fine witness in \(K^\vee\setminus L^\vee\) can reject a point that
becomes admissible after the coarse fold.  Finite polyhedral closedness makes
such a separator exact whenever \(w'\in L\setminus K\).

## Minimal panel

Let

\[
 A(x,y)=x+y,\qquad q(u,v)=u+v,
\]

and \(C=\mathbb R^2_{\ge0}\).  The pullback has coordinates
\((x,y,u)\), with

\[
 p(x,y,u)=(x,y),\qquad A'(x,y,u)=(u,x+y-u).
\]

It realizes every \((u,v)\) with \(u+v\ge0\), proving (BC.3) concretely.
Restricting instead to the diagonal section
\(A''(x,y)=(x,y)\) gives

\[
 K=\mathbb R^2_{\ge0}subsetneq
 L=\{(u,v):u+v\ge0\}.
\]

The point \((-1,2)\) lies in \(L\setminus K\).  Its fine witness
\((1,0)\in K^\vee\) is absent from
\(L^\vee=\mathbb R_{\ge0}(1,1)\).  This is the exact receipt for the
admissibility lost by a noncartesian fold.

The theorem is about cone images and lifts.  It does not make arbitrary
analytic base-change squares proper, Fredholm, or uniformly invertible.

> **Freeze evidence, not ontology.**
