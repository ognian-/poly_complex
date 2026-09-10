# Occurrence base-change gates

Status: proved with typed gates. Date: 2026-09-10.

For an adjacent block-sum (q_N:N^n\to N^b), the coordinate-difference
proof gives a natural isomorphism (ker q_N\cong N^{n-b}). Consequently,
for every ring map (R\to S), including a nonflat one,

\[
 (\ker q_N)\otimes_RS\cong (N\otimes_RS)^{n-b}
 \cong\ker q_{N\otimes_RS}.                         \tag{BC.1}
\]

Flatness is not needed here: this is special to the explicitly split
occurrence map, not a claim that kernels generally commute with tensor.
If (N) is finitely presented, (\operatorname{Fitt}_0) commutes with
arbitrary base change. Rees transport requires the induced filtration (or
an explicitly strict filtered base-change square). Derived closed fibres
are transported by derived tensor; replacing them with underived Tor
numbers requires the relevant base-change spectral sequence to degenerate.

Thus the four observers have different hypotheses even though their
occurrence multiplicity is the same. This is the sharp base-change gate,
not a universal identification of receivers.

> **Freeze evidence, not ontology.**
