# Prefix topology on the pro-window

Status: constructed profinite laboratory. Date: 2026-09-07.

The split `tau` tower has the residual-coordinate presentation

\[
 X\cong\mathbb Z_3\times
 \prod_{s\ge1}\mathbb Z_3^{,2\cdot3^{s-1}}.           \tag{1898.1}
\]

Let `pi_n` observe coefficient precision `n` and exponent depth `n`.  The
first diagonal prefix that distinguishes two points defines

\[
 d(x,y)=3^{-\min\{n:\pi_nx\ne\pi_ny\}}.               \tag{1898.2}
\]

Nested prefix equivalence makes this an ultrametric.  The residual/lift
coordinates give the explicit inverse-system bijection.  A Cauchy family
stabilizes every finite prefix; completeness of each `Z3` coordinate then
produces a unique limiting point.  Finite prefix cylinders make the space
totally bounded, hence compact.

This supplies the ingredient deliberately absent from Work 1897: an actual
topology and completion proof.  The proof uses completeness of `Z3`; it does
not infer realization from compatibility alone.  The resulting `X` remains
our pro-window laboratory, not the paper's Iwasawa or `A_inf` object.

Evidence: [certificate](evidence/pro-window-prefix-topology-v1.json).

> **Freeze evidence, not ontology.**

