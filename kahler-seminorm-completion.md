# Universal seminorm and completion descent

Status: developing. Date: 2026-09-06.

## 1. Representation equivalence is exactly the norm bridge

For an admitted representation fibre \(\operatorname{Rep}^+(B)\), define

\[
 \|b\|_{u,B}=\sup_{\rho\in\operatorname{Rep}^+(B)}\|\rho(b)\|,
\tag{KSC.1}
\]

when this supremum is finite, and let \(N_B=\{b:\|b\|_{u,B}=0\}\).

### Theorem 9 (universal-seminorm transport)

Under the hypotheses of Theorem 7, a guard-preserving star-isomorphism
\(\beta:B\to C\) satisfies

\[
 \boxed{\|\beta(b)\|_{u,C}=\|b\|_{u,B}},
 \qquad \beta(N_B)=N_C.
\tag{KSC.2}
\]

Finiteness of the universal seminorm is therefore reflected as well as
preserved.

*Proof.* The pullback \(\rho\mapsto\rho\beta\) is a bijection between the
two representation fibres, so the two suprema have identical indexed
values. Applying the same equality to \(\beta^{-1}\) transports the null
ideal. \(\square\)

For a one-way guard-preserving star-homomorphism \(\phi:B\to C\), pullback
only proves

\[
 \|\phi(b)\|_{u,C}\leq\|b\|_{u,B}.
\tag{KSC.3}
\]

Strict inequality is possible: projection
\(\mathbb C\oplus\mathbb C\to\mathbb C\) sends \((0,1)\) from norm one to
zero. Thus contractivity is not completion-level presentation independence.

Applied to the strict presentation groupoid, Theorems 7 and 9 close the
universal-seminorm obligation for every generated move string. They do not
connect distinct components of the presentation nerve.

> **Freeze evidence, not ontology.**
