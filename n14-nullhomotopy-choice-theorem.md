# Equivariant \(n=14\) Nullhomotopy-Choice Theorem

Status: low Postnikov and cyclic descent proved. Date: 2026-09-10.

Let

\[
 X=\operatorname{SM}(C_{14})\simeq S^6\vee S^7\vee S^7.
\]

Each root link is \(S^5\), and its attaching map \(f:S^5\to X\) is null.
After choosing one reference nullhomotopy, the based space of all choices is
noncanonically

\[
 \mathcal N_f\simeq \Omega\operatorname{Map}_*(S^5,X)
 \simeq\Omega^6X.                                     \tag{NC14.1}
\]

Therefore

\[
 \pi_0\mathcal N_f\cong\pi_6X\cong\mathbb Z,\qquad
 \pi_1\mathcal N_f\cong\pi_7X\cong\mathbb Z^2\oplus\mathbb Z/2. \tag{NC14.2}
\]

The second equality uses Hurewicz for \(\pi_6\). In degree seven, the two
seven-sphere summands contribute \(\mathbb Z^2\), the six-sphere contributes
the stable Hopf \(\mathbb Z/2\), and Whitehead products begin above this
degree.

The fourteen attachments are separately labelled, so their joint choice
space is

\[
 \mathcal N=\prod_{a\in C_{14}}\mathcal N_a,\quad
 \pi_0\mathcal N\cong\mathbb Z[C_{14}],\quad
 \pi_1\mathcal N\cong
   (\mathbb Z^2\oplus\mathbb Z/2)[C_{14}].             \tag{NC14.3}
\]

## Exact cyclic action

The native 226,800-face model has Lefschetz number zero for every nonidentity
rotation. A direct invariant-chain computation over \(\mathbb F_3\) gives

\[
\dim H_6(X;\mathbb F_3)^{C_{14}}=1.                   \tag{NC14.4}
\]

Since \(H_6(X;\mathbb Z)\) has rank one, the generator acts by \(+1\), not
\(-1\). Lefschetz then forces trace two on \(H_7\); a finite-order rational
two-dimensional representation of \(C_{14}\) with trace two is the identity.
Thus rotation is trivial on the coefficient groups and permutes only the
fourteen root labels. Transporting one orientation around the cycle gives the
regular modules in (NC14.3).

## Homological sieve

For the regular module \(M=\mathbb Z[C_{14}]\), the periodic cyclic resolution
alternates \(r-1\) and \(N=1+r+\cdots+r^{13}\). Explicitly,

\[
\ker(r-1)=\operatorname{im}N,\qquad
\ker N=\operatorname{im}(r-1).                       \tag{NC14.5}
\]

Hence \(H_q(C_{14};M)=0\) for \(q>0\) and \(H_0(C_{14};M)=\mathbb Z\).
The same induced-module argument applies to the low \(\pi_1\) coefficient.
The cyclic homological sieve therefore leaves one diagonal integer choice and
no higher group-homology obstruction in these two rows.

This proves that the choice fibre is far from contractible while making its
first equivariant layers completely explicit. It does not compute the full
homotopy type of \(\Omega^6X\) or replace labelled choices by a canonical
nullhomotopy.

> **Freeze evidence, not ontology.**
