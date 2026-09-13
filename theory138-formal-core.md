# Theory 138 warning-free formal core

Claim 138.112. The warning-free Lean file
`env-lean/EnvLean/Theory138Core.lean` checks 143 scoped statements.  Its
positive fragment covers campaign and atlas counts, fold-fibre dimensions,
Hodge Betti arithmetic, sheaf and connection kernel dimensions, nonlinear
Rayleigh values, the exact rational trace-$47$ witness, symmetric-square
arithmetic, and the finite Iwasawa degree ledger.

Its more important negative fragment uses distinct inductive types to prevent
the following casts:

\[
\begin{gathered}
\text{bare quotient}\ne\text{quotient with fibre},\qquad
\text{unsigned incidence}\ne\text{cellular boundary},\\
\text{function}\ne\text{measure},\qquad
\text{spectral visibility}\ne\text{proof},\\
\text{regular concentration}\ne\text{finite cd}\ne
\text{Cohen--Macaulay}\ne\text{solid duality},\\
\text{coding determinant}\ne\text{full trace formula},\qquad
\text{selected carrier}\ne\text{classic Hodge}.
\end{gathered}
\]

Compilation succeeds with warnings treated as errors.  The file does not
formalize the source-imported analytic or solid theorems.

> **Freeze evidence, not ontology.**
