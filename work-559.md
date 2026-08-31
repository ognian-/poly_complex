# Work 559 — The infinitesimal adapter and the prime-switched family

Status: complete. Date: 2026-08-31.

The \((2,3)\) discovery is not isolated.  For any distinct primes \(r,s\),
define

\[
H_{r,s}=\begin{pmatrix}r&q&0\\0&s&q\end{pmatrix}.
\]

The same cancellation and signed-minor argument gives

\[
\ker H_{r,s}=R(q^2,-rq,rs),
\qquad
I_{r,s}=\operatorname{Fitt}_0(\operatorname{coker}H_{r,s})
=(rs,rq,q^2).
\]

For \(H_{r,s}\) and \(H_{s,r}\), ordinary homology, reduced support, and the
dimension of every residue-field fiber agree.  Their Fitting ideals do not:
the dual-number quotient in characteristic \(r\) annihilates \(I_{r,s}\)
and detects \(sq\) in \(I_{s,r}\), while characteristic \(s\) reverses the
certificate.  Thus the family gives infinitely many pairs of nonisomorphic
Laurent \(\pi_2\)-modules invisible to every field point.

The adapter explains the missing information.  Put

\[
D_p=\mathbb F_p[\varepsilon]/(\varepsilon^2),
\qquad z=1+\varepsilon.
\]

Then

\[
\operatorname{coker}(H_{r,s})\otimes_R D_r\cong D_r,
\qquad
\operatorname{coker}(H_{s,r})\otimes_R D_r\cong D_r/(\varepsilon),
\]

and the roles reverse over \(D_s\).  In action language these have nilpotent
monodromy Jordan types \([2]\) and \([1]\).  In factorization language they
are local Fitting lengths two and one.  In differential language they are
first jets.  In systems language they measure the first-order sensitivity of
a linear constraint presentation.

The same object therefore supplies six nonidentical adapters:

- EML/action receives a finite algebraic jet and its local Jacobian-style
  propagation target;
- factorization receives prime-labelled scheme thickness;
- fold receives the compatible rule
  \(z^{-1}=1-\varepsilon\), so \(q\mapsto-\varepsilon\);
- ETP receives an obstruction showing why parallel coarse-observer paths do
  not lift to equality;
- poly/systems receives a matrix-valued deformation rather than a scalar
  factor product;
- object-per-dimension receives two orthogonal gradings: cell dimension and
  coefficient-infinitesimal order.

These are views with explicit loss contracts, not one common ontology.  In
particular, the jet is not a new topological cell dimension, and nothing here
computes or compares the Whitehead \(\Gamma\)-modules.

> **Freeze evidence, not ontology.**
