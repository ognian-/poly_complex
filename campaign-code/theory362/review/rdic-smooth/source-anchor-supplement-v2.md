# Source-anchor correction and sharp tensorization supplement

This append-only supplement corrects the line references reported by the
corpus reader after `review-proof-v1.md` was sealed. The mathematical
commuting-expectation derivation and independent exact receipt are unchanged.
The reviewer has now directly read the actual mirrored source lines 763–847,
read-only, with the version and digest frozen in `advisory-packet-v2.json`.

In `HC_EC_AT.tex`, source lines 763–805 set up the finite-dimensional
expectations and average channel, with an input-dependent intersection
marginal. Lines 806–813 define average entropy contraction; they are not the
forward implication. The forward AT-to-average-EC formula is exactly lines
819–825, equation `eq:4-7`. The reverse theorem `thm:4-average` is lines
828–842. Thus replace the v1 statement that lines 806–813 derive the forward
implication with lines 819–825. The earlier attribution was a reader-reported
anchor, and this supplement preserves it as historical evidence while fixing
the active source reference.

The actual tracial receiver uses the same maps on observables and densities:
normal trace-preserving conditional expectations are self-adjoint in L2 of
the normalized trace. This resolves the source's E_i versus E_i* variance
convention. At every finite ancillary level the trace is normalized and the
input-dependent marginal is sigma=(Id tensor E_infinity)(rho). The source
is finite dimensional; the receiver-local commuting-square, chain-rule and
finite-von-Neumann DPI proof in v1 supplies the diffuse statement separately.

The actual approximate tensorization constant one is sharp in its bounded
faithful finite ancillary scope. For the smooth branch hostile b in v1,
E_geo b=b, E_deck b=1=E_infinity b, and D(b||1)>0. Consequently
D(b||E_geo b)+D(b||E_deck b)=D(b||E_infinity b), so any tensorization
constant must be at least one. The independently proved bound has constant
one. Tensoring this b with an ancillary identity gives the same obstruction
at every finite ancillary size. This proves c_AT=1 in the stated scope,
without determining the sharp contraction factor of the average channel.

The average-channel factor at most 1/2 remains a discrete contraction bound,
not a heat or original-clock MLSI/Fisher rate. Root alone admits these
advisory deductions; automatic_promotions=0 remains unchanged.
