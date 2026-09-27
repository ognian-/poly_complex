# Finite-observation spectral recovery: order, address budget, and frame

Authority: mathematical argument below; exact finite companion is
[theory287-spectral.json](theory287-spectral.json). This extends the specified
Theory286 free-group operator, not all RDIC spectral receivers.

## 1. Higher response with an honest noise budget

Let \(\Delta\geq0\) be bounded, \(\|\Delta\|\leq M\) with \(M>0\), and set
\(t_j=t/2^j\), for \(0\leq j<k\), \(t>0\). Put
\[
w_j=\prod_{l\ne j}\frac{t_l}{t_l-t_j},\qquad
R_k(x)=\sum_jw_j\frac{x}{1+t_jx}.
\]
Lagrange interpolation at zero gives \(\sum w_j=1\) and
\(\sum w_jt_j^a=0\) for \(1\leq a<k\). More strongly, clearing the
denominators (or the divided difference of \((1+tx)^{-1}\)) gives
\[
R_k(x)-x=-\frac{x^{k+1}\prod_jt_j}{\prod_j(1+t_jx)}. \tag{1}
\]
The sign is negative at **every** order, not alternating. Functional calculus
therefore bounds the bias by
\(b_kt^kM^{k+1}\), where \(b_k=2^{-k(k-1)/2}\).

For an off-diagonal matrix coefficient, the identity operator contributes zero,
so \(x/(1+tx)\) is observed through \(-(1+t\Delta)^{-1}/t\).
If each raw scalar resolvent measurement has absolute error at most \(\eta\),
the recovered coefficient has error at most
\[
E_k(t)=b_kt^kM^{k+1}+\gamma_k\eta/t,
\qquad \gamma_k=\sum_j|w_j|2^j. \tag{2}
\]
For \(\eta>0\) the optimum in this bound is
\(t_*=(\gamma_k\eta/(k b_kM^{k+1}))^{1/(k+1)}\).
For \(\eta=0\) only the limiting infimum at zero is asserted. Increasing order
costs more measurements and amplifies noise; (2), not order alone, decides value.
No computational model is assumed to provide equal \(\eta\) for free at all times.

## 2. A smaller address set, with a limited lower bound

Use the fixed free group \(F_2=\langle x,y\rangle\),
\(L=4-x-x^{-1}-y-y^{-1}\), \(B=\left(\begin{smallmatrix}L&c\alpha w\\0&L\end{smallmatrix}\right)\),
\(\Delta=B^*B\), \(c>0\), \(|\alpha|=1\), \(|w|\leq R\), integer \(R\geq0\).
One may take \(M=(8+c)^2\). The coefficient
\(b(v)=\tau(v^{-1}\Delta_{12})\) is \(4c\alpha\) at \(v=w\),
\(-c\alpha\) at the four left neighbors, and zero elsewhere.

Only \(v\in B_R\) need be queried: the center is present, while any other
coefficient has modulus at most \(c\). If the uniform error is strictly below
\(3c/2\), the largest modulus identifies \(w\). This needs
\(k(2\cdot3^R-1)\) scalar observations, versus the previous sufficient
ball \(B_{R+1}\). The center coefficient estimates \(\alpha\) with error
at most \(E_k/(4c)\), before optional normalization.

For the **exact first-response oracle** with \(\alpha=1\), any query address
has nonzero value for at most five candidate centers. Along the all-zero
transcript, \(q\) queries eliminate at most \(5q\) centers. Until at most one
remains, two centers give identical transcripts. Thus worst-case exact
identification requires at least \(\lceil(|B_R|-1)/5\rceil\) queries.
This is not a lower bound for positive-time resolvents or heat measurements:
their nonlocal tails may encode more information.

## 3. Frame is part of the observer

If a known scalar unitary \(2\times2\) frame change is applied to \(\Delta\),
measure **all four** entries of every inserted resolvent coefficient. Entrywise
error \(\eta\) gives matrix operator-norm error at most \(2\eta\); conjugating
back preserves that bound. Formula (2) then holds with noise \(2\gamma_k\eta/t\)
and cost \(4k|B_R|\). A one-entry measurement in an arbitrary mixed frame is
not this receiver.

An unknown diagonal unitary changes \(\alpha\) while preserving the unitary
equivalence class. Consequently an unframed observer cannot identify its phase.
The word support survives diagonal phase changes, but not every arbitrary
one-entry mixed-frame projection. This is a fold residual, not a numerical bug.

Remaining debt: finite-time oracle lower bounds, nonuniform/noise-cost design,
and intrinsic unframed recovery. No general inverse spectral theorem is claimed.
