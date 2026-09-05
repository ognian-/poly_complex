# Smith–Tor base-change theorem for fold complexes

Status: proved for two-term complexes of finite free abelian groups.
Date: 2026-09-05.

Let

\[
C=[\mathbb Z^a\xrightarrow A\mathbb Z^b]
\]

and let the nonzero Smith factors of (A) be

\[
s_1\mid s_2\mid\cdots\mid s_r.
\]

## Theorem

Integral homology is

\[
H^0(C)\cong\mathbb Z^{a-r},
\qquad
H^1(C)\cong\mathbb Z^{b-r}\oplus
\bigoplus_{i=1}^r\mathbb Z/s_i.
\tag{1}
\]

For a prime (p), put

\[
t_p=\#\{i:p\mid s_i\}.
\]

Then

\[
\begin{aligned}
\dim_{\mathbb F_p}H^0(C\otimes^{\mathbf L}\mathbb F_p)
 &=a-r+t_p,\\
\dim_{\mathbb F_p}H^1(C\otimes^{\mathbf L}\mathbb F_p)
 &=b-r+t_p.
\end{aligned}
\tag{2}
\]

The additional (t_p) in degree zero is
(\operatorname{Tor}_1^{\mathbb Z}(H^1(C),\mathbb F_p)); the degree-one
copy is the tensor of the (p)-torsion. Thus nonflat specialization creates
a paired homological jump.

The determinantal divisors

\[
\Delta_k=\gcd\{k\times k\text{ minors of }A\}
=s_1\cdots s_k
\tag{3}
\]

are the Fitting hierarchy. Rational rank and the top nonzero determinant do
not determine the lower (Delta_k):

\[
\operatorname{diag}(1,4),\quad\operatorname{diag}(2,2)
\]

have rank two and determinant four but Smith profiles ((1,4)) and ((2,2)).
Likewise, residue ranks at any fixed finite set of primes cannot classify
integral torsion; a Smith factor supported at a new prime remains invisible.

## Consequence for derived folds

A free presentation of a fold mismatch complex may be safely transported
through flat base change. Under nonflat base change, its homology must be
computed derivedly and its Smith/Fitting receipt retained. Field dimensions,
one determinant, and a finite residue panel are lossy observers.

The theorem classifies finite free abelian two-term complexes up to their
homology modules, not chain homotopy types with additional forms,
polarizations, or parent histories.

> **Freeze evidence, not ontology.**
