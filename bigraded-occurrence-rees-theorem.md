# Strict Filtered Occurrence-Kernel Theorem

Status: proved. Date: 2026-09-10.

Let (N) be a module with an additive multi-filtration (F), and give every
finite power (N^m) the componentwise filtration. For an ordered partition
of (n) occurrences into (b) blocks, let

\[
 q:N^n\longrightarrow N^b
\]

sum the entries in each block.

For one block of size (m), the map

\[
 (u_1,\ldots,u_{m-1})\longmapsto
 (u_1,\ldots,u_{m-1},-\sum_{i<m}u_i)                 \tag{BR.1}
\]

is an isomorphism (N^{m-1}\to\ker q), with inverse given by projection
onto the first (m-1) coordinates. Both maps preserve each filtration level,
and the inverse does too. Taking products over the blocks proves a strict
filtered isomorphism

\[
 \ker q\cong_F N^{n-b}.                              \tag{BR.2}
\]

Consequently

\[
 \mathcal R_F(\ker q)\cong\mathcal R_F(N)^{n-b},
 \qquad
 \operatorname{gr}_F(\ker q)\cong
 \operatorname{gr}_F(N)^{n-b}.                       \tag{BR.3}
\]

No finite-presentation, regularity, or field hypothesis is needed for this
filtered statement. Those hypotheses enter only when a numerical Hilbert
series or determinantal invariant is requested.

For (N=k[x,y]/(x^a,y^b)) with its monomial bifiltration,

\[
 H_{\ker q}(u,v)
 =(n-b)(1+\cdots+u^{a-1})(1+\cdots+v^{b-1}).         \tag{BR.4}
\]

The 2,032 bounded panels merely check (BR.4). The theorem follows from the
explicit strict isomorphism. This Work does not yet assert that one scalar
Fitting valuation retains the multigraded packet.

> **Freeze evidence, not ontology.**
