# Fisher–tropical volume and fixed-residual theorem

Status: proved for finite positive valued exponential families. Date:
2026-09-05.

Let \(A\) have affine rank \(r\), with positive weights \(w_a\) and normalized
valuations \(\lambda_a\geq0\). On any coordinate quotient realizing the
affine span, the Fisher determinant satisfies

\[
 \det g_t=
 \frac{1}{Z_t^{r+1}}
 \sum_{\substack{S\subseteq A\\|S|=r+1}}
 \left(\prod_{a\in S}w_a t^{\lambda_a}\right)
 \det\!\begin{bmatrix}1&a\end{bmatrix}_{a\in S}^{\,2}.
 \tag{1}
\]

Only affine bases contribute. Hence

\[
 \nu_t(\det g_t)
 =\min_{S\text{ affine basis}}\sum_{a\in S}\lambda_a
 =\sum_j\lambda_j\,\Delta r_j,
 \tag{2}
\]

where \(\Delta r_j\) is the affine-rank increment at valuation level
\(\lambda_j\). The leading coefficient is a positive sum of squared simplex
volumes, so it cannot cancel. Equation (2) is the scalar volume shadow of the
graded Fisher flag.

Positivity is load-bearing. A signed four-state control has a rank-one
minimum support whose minimum-basis contributions cancel exactly, raising
the determinant order from zero to one. Its support/valuation data alone do
not determine Fisher volume.

For a fixed observation \(X\to Y\), the score projection identity remains
valid at every \(t>0\):

\[
 g_X-g_Y=\mathbb E\,\operatorname{Cov}(S_X\mid Y)\succeq0.
 \tag{3}
\]

If the observer is sufficient on the minimum layer but merges a higher
valuation state, the residual can vanish in the ordinary limit while its
first \(t\)-order remains nonzero. Thus a valued residual records the scale
at which information is first lost. A parameter-dependent observer is not
covered by (3); its transition score remains mandatory.

> **Freeze evidence, not ontology.**
