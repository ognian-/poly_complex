# Sign multiplicity is a sharp shadow, not a factorization oracle

For a sign polynomial and `a=+`, multiplicity is computed relationally:

\[
 \operatorname{mult}_a(p)=
 \begin{cases}
 0,&p\notin (T-a)q\text{ for every }q,\\
 1+\max_q\operatorname{mult}_a(q),&\text{otherwise.}
 \end{cases}
\]

Two finite panels expose both sides of Descartes' rule.

| polynomial | sign variations | sign-hyperfield multiplicity at `+` | positive-real multiplicity |
|---|---:|---:|---:|
| `(x-1)^2(x+2)=x^3-3x+2` | 2 | 2 | 2 |
| `x^2-x+1` | 2 | 2 | 0 |

The first is sharp.  The second has negative discriminant, so the same sign
multiplicity is only an upper bound.  Consequently the hyperfield root layer
usefully transports factorization information while retaining a strict
boundary: it neither selects roots nor proves a source factorization.

The [certificate](evidence/sign-Descartes-multiplicity-v1.json) enumerates
every relational quotient used in the recursion.  The general theorem is
credited to Baker--Lorscheid; the campaign proves only these panels.

> **Freeze evidence, not ontology.**
