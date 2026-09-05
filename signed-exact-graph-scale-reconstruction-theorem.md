# Signed exact-graph scale reconstruction theorem

Status: native exact theorem, with a guarded Floer-energy branch. Date:
2026-09-05.

Let \(f\) be Morse on a closed \(n\)-manifold and

\[
 L_t=\operatorname{graph}(t\,df),\qquad t\ne0.
\]

The restriction of the Liouville form to \(L_t\) is \(d(tf)\). With the
campaign's action convention,

\[
 \mathcal A_t(p)=t f(p)
\tag{1}
\]

at the intersection labeled by \(p\in\operatorname{Crit}(f)\). Therefore any
labeled critical point with \(f(p)\ne0\) reconstructs the signed scale:

\[
 \boxed{t=\mathcal A_t(p)/f(p).}
\tag{2}
\]

There is a second, genuinely different reconstruction. Multiplication of the
Hessian by \(t\) gives

\[
 \operatorname{ind}_{tf}(p)=
 \begin{cases}
 \operatorname{ind}_f(p),&t>0,\\
 n-\operatorname{ind}_f(p),&t<0.
 \end{cases}
\tag{3}
\]

At a labeled maximum, (3) distinguishes the sign. If a certified nonconstant
gradient trajectory from \(p\) to \(q\) has fixed positive drop
\(\delta=|f(p)-f(q)|\), its corresponding guarded exact-graph strip has

\[
 E_t(p,q)=|t|\delta.
\tag{4}
\]

Thus

\[
 \boxed{|t|=E_t/\delta,\quad
 \operatorname{sign}(t)\text{ from the extremal Maslov index}.}
\tag{5}
\]

Equations (1)--(3) are native exact-graph calculations. Equation (4) uses the
action-energy identity and, when existence of the corresponding strip is
needed, the declared exact small-graph comparison. It is not asserted outside
that guard.

The theorem explains the two equal-cost routes surfaced by heuristic search:
direct labeled action, or Maslov grading plus energy. The finite grammar found
four syntactic formulas realizing these routes on training and heldout scales;
their authority comes from (1)--(5), not those tests. Unfiltered ranks and
homology do not reconstruct \(t\).

> **Freeze evidence, not ontology.**
