# Finite Gamma sums: Mellin qualification

This is an independent receiver-local correction to integral individual facet
127, `t365-finite-FoxH-pole-multiplicity-question`. The frozen row's expression
“finite Gamma-convolution Mellin product” is incorrect for a sum. It does not
invalidate its source-hypothesis investigation, but its prospective operand
must be repaired. No original-clock Mellin or Fox-H formula is inferred.

Let (X_i\sim\Gamma(a_i,\theta_i)), independently, where the Gamma convention is
shape (a_i>0), scale (\theta_i>0), and the number of summands is finite.
Put (A=\sum_i a_i) and (S=\sum_i X_i). Independence gives a **product Laplace
transform** (\mathbb E e^{-\lambda S}=\prod_i(1+\theta_i\lambda)^{-a_i}).
It does not give a product Mellin transform of the summands.

Write (Y_i=X_i/\theta_i\sim\Gamma(a_i,1)), (T=\sum_iY_i), and (P_i=Y_i/T).
The change of variables (y_i=t p_i) on the positive orthant has Jacobian
(t^{n-1}). Its joint density factors into the shape-(A), scale-one Gamma
density for (T) and the Dirichlet-((a_1,\ldots,a_n)) density for (P).
Thus (T) and (P) are independent and

\[
 S=T C(P),\qquad C(P)=\sum_i\theta_iP_i.
\]

Use the real logarithm of these positive variables to define complex powers.
For (\operatorname{Re}s>1-A), absolute integrability and independence give

\[
 \mathcal M_S(s)=\mathbb E S^{s-1}
 =\frac{\Gamma(A+s-1)}{\Gamma(A)}
   \mathbb E_{P\sim\mathrm{Dir}(a)} C(P)^{s-1}.
\]

Since (0<\min_i\theta_i\le C(P)\le\max_i\theta_i<\infty), the Dirichlet
factor is entire in (s), by locally uniform domination of its derivatives.
Those same bounds show that the displayed expectation converges exactly on
the strip (\operatorname{Re}s>1-A). Its continuation has at most simple
poles at (s=1-A-k), (k\ge0); in fact the Dirichlet factor is strictly
positive at each such real argument, so each Gamma pole remains simple.
These assertions concern this finite positive-atom family only.

If every scale equals (\theta), then (C(P)=\theta) and

\[
 S\sim\Gamma(A,\theta),\qquad
 \mathcal M_S(s)=\theta^{s-1}\frac{\Gamma(A+s-1)}{\Gamma(A)},
 \quad\operatorname{Re}s>1-A.
\]

For a direct hostile control, two independent scale-one exponential variables
have sum mean (2) and sum second moment (6). Multiplication of their
individual Mellin transforms would give (1) and (4), respectively: those
are the moments of their product. The sum-versus-product distinction is
therefore visible already at (s=2).

This supplies a corrected finite-family comparison for the pending Fox-H
facet. It supplies no infinite-atom limit, original-clock continuation strip,
total-variation error, pole-order transfer, or finite Fox-H representation.
