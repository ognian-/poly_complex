# The normalized Frobenius trace is a rank-skipping exponent fold

Status: finite Laurent-polynomial theorem. Date: 2026-09-07.

Let `R[q,q^-1]` denote finite Laurent polynomials over a commutative
coefficient ring and let

\[
 \varphi_p(q^i)=q^{pi},\qquad
 \tau_p(q^i)=\begin{cases}q^{i/p}&p\mid i,\\0&p\nmid i.\end{cases}
\]

Then, coefficientwise,

\[
 \tau_p\varphi_p=\operatorname{id},\qquad
 \varphi_p\tau_p=\operatorname{proj}_{p\mid i},             \tag{1825.1}
\]

and

\[
 \tau_p(\varphi_p(f)g)=f\tau_p(g).                         \tag{1825.2}
\]

Thus `tau` is a split linear fold whose live incidence consists exactly of
the exponent sublattice `p Z`; it is not a ring map.  For example at `p=3`,

\[
 \tau((1+q)(1+q^2))=1+q\ne1
 =\tau(1+q)\tau(1+q^2).                                   \tag{1825.3}
\]

Iterating gives

\[
 \tau_p^n(q^i)=0\quad(p^n\nmid i),\qquad
 \tau_p^n(q^i)=q^{i/p^n}\quad(p^n\mid i).                 \tag{1825.4}
\]

On finite-support Laurent polynomials, every `tau`-fixed polynomial is
constant: equality forces the coefficient at `i` to equal those at
`pi,p^2i,...`, which eventually leave finite support unless `i=0`.

This is a native algebraic shadow of the normalized Frobenius trace in the
source paper.  It does not compute its inverse limit of cyclotomic synthetic
spectra.

