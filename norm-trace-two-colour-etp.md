# A two-colour ETP packet couples additive trace and multiplicative norm

Status: exact quadratic-algebra theorem. Date: 2026-09-07.

In `B=A[t]/(t^2-d)`, retain two differently typed output cells:

\[
 \operatorname{Tr}:B\to A,
 \qquad N:B\to A.                                        \tag{1837.1}
\]

Their primitive laws are complementary:

\[
 \operatorname{Tr}(x+y)=\operatorname{Tr}(x)+\operatorname{Tr}(y),
 \qquad N(xy)=N(x)N(y).                                  \tag{1837.2}
\]

They meet through two exact mixed cells.  With conjugation `bar`:

\[
 N(x+y)=N(x)+N(y)+\operatorname{Tr}(x\bar y),             \tag{1837.3}
\]

and every element satisfies

\[
 x^2-\operatorname{Tr}(x)x+N(x)=0.                       \tag{1837.4}
\]

This extends relational ETP from “one operation may be multivalued” to a
multi-operation signature whose laws have different variance and whose mixed
relations are first-class cells.

Trace and norm do not reconstruct `x`: conjugate elements have equal trace
and norm.  Their residual is at least the conjugation orbit.  Consequently a
grammar must not rewrite a norm cell into a trace cell; it may only use a
typed mixed identity such as (1837.3) or (1837.4).

