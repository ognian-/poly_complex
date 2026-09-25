# Theory262 — complete formal-series Roos transport

## Native complete receiver

Let R=Q[[t]]. At every nonnegative stage take the same finite graded free
R-module C, with rational matrices d,i,p,s giving a normalized contraction
onto a finite free graded H with zero differential. Give ∏C_n and ∏H_n
the complete separated **uniform t-adic** filtration t^a∏C_n. Supply a
polynomial R-linear degree-zero chain map f(t). Define F(x)_n=f(t)x_(n+1).

All maps preserve the filtration. Products of finite free formal-series
modules are complete for this filtration: a compatible family modulo t^a
has a unique coordinatewise coefficient expansion, which gives its inverse
limit element. No analytic norm or convergence estimate is being inferred.

The explicit Theory261 matrices

\[
I=\begin{pmatrix}i&0\\-sFi&i\end{pmatrix},\quad
P=\begin{pmatrix}p&0\\pFs&p\end{pmatrix},\quad
K=\begin{pmatrix}s&0\\-sFs&-s\end{pmatrix}
\]

therefore define **continuous maps on actual complete modules**, and give a
normalized SDR of the two-column Roos complex to the Roos complex of H with
bonding pfi. The proof is the algebraic block identities plus filtration
preservation and completeness; nothing is promoted from a finite prefix.

The implementation verifies the input grading, all stage contraction and
side equations, coefficientwise chain compatibility of f, and all eight
total identities in Q[t,z], with z the forward stage shift. Substituting
the actual countable shift is a ring action, so these polynomial identities
hold at every stage. The returned I,P,K retain every coefficient and shift.
Reduction modulo t^a commutes with this construction for every a, since the
formulas use only sums and products, and ∏R^n/t^a∏R^n=∏(R/t^a)^n.

## Nontrivial client and hostile

The three-term fixture has C⁰=<a>, C¹=<b,c,h>, C²=<e>, da=b, dc=e,
s(b)=a, s(e)=c, and H¹=<h>. A coefficient of the bond sends c to
7b+3c+13h. Thus sFs(e)=7tz·a is nonzero; omitting the correction produces
a nonzero polynomial homotopy defect. This is a full stationary countable
tower, not a finite list extrapolated without a schema.

Completeness alone is insufficient for other topologies. On Banach ℓ∞
products, the stage complexes R --(1/n)--> R, n≥1, are individually
contractible via s_n=n. These contractions do **not** assemble to a bounded
operator: s(1,1,...)=(1,2,...) leaves ℓ∞. This refutes transfer of that
displayed SDR to that receiver, not every possible comparison. Uniform
operator bounds (or another topology and an actual continuity proof) are
needed. No claim of continuity is based merely on finite-prefix tests.

## Integration boundary

This closes a genuine **complete algebraic/topological** realization port.
It does not identify ordinary inverse limits with derived ones, establish
solid tensor exactness, or give perfectoid comparison. Applying a condensed
realization would require its own functor, product, and exactness contracts.
The recurrence and coefficient bounds of the finite input are explicit;
arbitrary nonstationary formal-series bonds are a theorem-level extension,
not accepted by this bounded executor. Authority: main proof and exact
polynomial checks, not Lean verification.
