# Primary-thickness and derived-factorization theorem

Status: primary-thickness theorem proved; gate synthesis complete.
Date: 2026-09-05.

For

\[
M(p,n)=\mathbb Z[q]/(p,q^n),\qquad
A_{p,k}=\mathbb F_p[\epsilon]/(\epsilon^{k+1}),
\]

base change gives

\[
M(p,n)\otimes_{\mathbb Z[q]}A_{p,k}
\cong A_{p,k}/(\epsilon^n),
\qquad
\ell=\min(n,k+1).
\tag{1}
\]

If $n_1<n_2$, the lengths agree for every $k<n_1$ and differ at $k=n_1$.
Therefore the least separating jet order is exactly

\[
k_{\min}=\min(n_1,n_2).
\tag{2}
\]

For every fixed $k$, the pair $(n_1,n_2)=(k+1,k+2)$ is invisible.  No fixed
finite jet classifies unbounded primary thickness.  This proves the candidate
generated in Work 1333 without using the search rank as authority.

## Arithmetic derived-fold receiver

The Tor/Fitting gate now supplies a typed receiver rather than one scalar
invariant:

1. a perfect presentation retains the differential, trajectory $H^0$, and
   obstruction $H^1$;
2. Smith and Fitting data are arithmetic shadows, with Tor corrections under
   nonflat base change;
3. a marked exact-sequence filtration retains staged history beyond the
   Fitting hierarchy;
4. finite-fibre normalization lives in a separately typed measure ring;
5. every observer declares signature, applicability, cost, loss, and
   authority.

The full Fitting ideal $(p,q^n)$ already retains $n$; the closed-fibre ideal
forgets it.  The jet tower is valuable precisely as a sequence of controlled
lossy probes, not as a mysterious replacement for the presentation.

> **Freeze evidence, not ontology.**
