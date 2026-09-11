# Collision Milnor algebra

Status: native exact calculation. Date: 2026-09-11.

## Proposition 122.3

For `h=x^2+sum_j F_j`, because `partial_x h=2x` and the variable pairs are
disjoint,

\[
 \operatorname{Jac}(h)\cong
 \bigotimes_{j=1}^m
 k[y_j,z_j]/(\partial_yF_j,\partial_zF_j).             \tag{122.2}
\]

Each factor is a complete intersection of two forms of degree `d-1`.
Consequently

\[
 H_h(q)=(1+q+\cdots+q^{d-2})^{2m},\qquad
 \mu(h)=(d-1)^{2m}.                                   \tag{122.3}
\]

For `d=7`, the exact controls give `mu=36` for `m=1` and `mu=1296`
for `m=2`. This finite algebra proves isolation independently of a numerical
critical-point search. Its use as vanishing cohomology is the standard
source-backed weighted-homogeneous identification; the quotient calculation
itself is native.

> **Freeze evidence, not ontology.**
