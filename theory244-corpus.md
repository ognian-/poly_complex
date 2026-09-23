# Theory 244 read-only literature intake

The blind benchmark packet was frozen before this source intake.
Corpus mirrors under `../poly-assist` were read without alteration.
Only the exact hypotheses usable on the present receivers are listed.

| Primary source | Pinned archive SHA-256 | Usable statement and guard |
|---|---|---|
| M. Saito, arXiv:2605.05782v1, `TS0n.tex`, Theorem 5.3 | `7951b2c27ab37bbb78d93329a07e89bcf065bd638910ba38e01a2ffde6b216b6` | Mixed-Hodge-module Thom–Sebastiani for the isolated (x^2+\sum y_i^8\) critical value, including filtered/monodromy structure. It does not supply a rational Borel–Moore-to-Chow or global octic map. |
| Böhning–von Bothmer–van Garrel, arXiv:1911.08930v3, specialization theorem | `bd27d94f818fa5b0fa31bf1d2e587481d8b54e37eb86206ec73398573574e1b2` | Prelog compatibility for regular reduced-SNC degenerations over a trait; it is a necessary compatibility test, not a converse cycle-lifting theorem. |
| Villaflor Loyola, arXiv:2001.01019v3, introductory theorems | `542a7ab97d68de9af090a38e83e8080e4c958bab7c0be279b7a3546d96957d29` | Fermat degree-eight line tangent codimension and nonline class control in the full smooth-surface moduli. Do not apply the codimensions unchanged to our restricted octic slice. |
| Azouri–Jacobsen, arXiv:2510.12762v1 (preliminary) | source read in mirror, no promoted analytic claim | Its unipotent nearby receiver may omit nontrivial finite-monodromy sign eigenspaces; some marked proofs remain preliminary. It cannot replace the explicit odd-sector localization here. |

An orthogonal primary source outside the read-only mirror proved decisive:
J. Ran, *Cycles on Fermat hypersurfaces*, Compositio Mathematica 42(1)
(archive metadata 1980; printed header 1981), §4, Theorem 4.8,
[Numdam scan](https://www.numdam.org/item/CM_1980__42_1_121_0.pdf).
The theorem makes the projective join injective on primitive homology
for equal-degree smooth hypersurfaces, including a zero-dimensional
factor; its incidence construction preserves algebraic cycles. We
applied this **locally** through the degree-four weighted quotient in
`theory244-cone-correspondence.md`. The weighted quotient, pairing
normalization, and localization are our receiver-local deductions, not
statements quoted from Ran. The scan is not yet mirror-pinned; no file
was downloaded or written into the assistant's corpus.
