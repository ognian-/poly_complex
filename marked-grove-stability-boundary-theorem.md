# Exact marked-grove stability boundary

Status: proved on the frozen prospective corpus. Date: 2026-09-06.

For a homogeneous multiaffine support polynomial $f$ and two variables
$x_i,x_j$, write

\[
 f=A+x_iB+x_jC+x_ix_jD.
\]

Its Rayleigh difference is independent of $x_i,x_j$:

\[
 \Delta_{ij}f=(\partial_i f)(\partial_j f)-f\partial_{ij}f=BC-AD.
\tag{1500.1}
\]

At a positive external field, $\Delta_{ij}f<0$ gives positive covariance

\[
 \operatorname{Cov}(X_i,X_j)
 =-\frac{x_ix_j\Delta_{ij}f}{f^2}>0,
\tag{1500.2}
\]

and therefore refutes the strongly Rayleigh and real-stable conclusions.

The outcome-blind Work 1498 corpus has 262 distinct supports representing
436 marked-grove ensembles. Work 1499 proves that 215 supports, representing
378 ensembles, are stable by checked unimodular determinant certificates.
For each of the remaining 47 supports, Work 1500 records both a failed
basis-exchange instance and an exact pair with $\Delta_{ij}f<0$ already at
the all-one external field. Thus every frozen support has a symbolic
positive or negative certificate. The smallest negative support has five
edges and four monomials.

This is deliberately a classification of the prospectively frozen finite
corpus, not the assertion that basis exchange characterizes every possible
marked-grove stable polynomial. Positive certificates come from a proved
determinantal family theorem; negative certificates are individual exact
identities. No numerical covariance sample has proof authority.

> **Freeze evidence, not ontology.**
