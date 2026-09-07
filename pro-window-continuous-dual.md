# Continuous characters of the pro-window

Status: exact topological duality theorem. Date: 2026-09-07.

Let `X` be the compact pro-window of Work 1898.  Every finite label
`a in W_(r,d)` defines a continuous circle character

\[
 \chi_a(x)=\frac{\langle a,\pi_{r,d}x\rangle}{3^r}
 \pmod{\mathbb Z}.                                     \tag{1901.1}
\]

Increasing coefficient precision sends `a` to `3a`; increasing exponent
depth sends it to `phi(a)`.  Both changes leave the character unchanged.

Conversely, a continuous character of the compact pro-3 group has finite
3-power image and open kernel.  Its kernel therefore contains a diagonal
prefix kernel, so the character factors through some finite `W_(n,n)`.
Hence

\[
 \boxed{X^\vee\cong\varinjlim_{r,d}W_{r,d}^\vee}.       \tag{1901.2}
\]

This is a genuine continuous-duality result for the constructed profinite
group and its circle characters.  It is not the sourced module dual
`Hom_cont(A_inf,Z3[[q-1]])`; those objects still require a typed comparison.

Evidence: [certificate](evidence/pro-window-continuous-dual-v1.json).

> **Freeze evidence, not ontology.**

