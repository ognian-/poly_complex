# Theory 130 folded-EML response and cotrace

Status: complete guarded response theorem. Date: 2026-09-12. Claim 130.67.

Consider the smallest genuinely shared EML DAG

\[
u=E(x,y),\qquad z=E(u,u),qquad E(x,y)=e^x-\log y.
\]

Write (D E|_{(x,y)}=(a,b)), (D E|_{(u,u)}=(c,d)), and write the
outer Hessian as (left(\begin{smallmatrix}p&q\\q&r\end{smallmatrix}\right)).
Tree unfolding and shared-DAG differentiation agree exactly:

\[
Dz=(c+d)Du,
\qquad
H_z=(c+d)H_u+(p+2q+r),Du\otimes Du.                    \tag{130.67}
\]

In reverse mode the two output occurrences first accumulate by the additive
codiagonal,

\[
\bar u=c\bar z+d\bar z,
\qquad
(\bar x,\bar y)=Du^t\bar u.                              \tag{130.68}
\]

Thus fold over an EML tree is compatible not just with value and occurrence,
but with forward first/second response and reverse cotrace.  The exact
laboratory checks 59,674 coefficient assignments with no discrepancy.

The theorem is guarded by a finite acyclic DAG, nonzero logarithm inputs, a
fixed log sheet, and matched basepoints.  It does not construct analytic
feedback or erase occurrence addresses.  No unrestricted Hodge statement is
involved.

Evidence: [receipt](evidence/Theory130-folded-EML-response-cotrace-v1.json).

> **Freeze evidence, not ontology.**
