# Adjoints and arithmetic range projections

Claim 167.103. The adjoint sends e_k to e_(k/m) when m divides k and to zero otherwise; V_m V_m star is the projection onto multiples of m.

The executable carrier in `apoly/theory167_kms.py` verifies 16800 exact basis relations, cutoff defect ranks, finite generator identities, and rational tail bounds as diagnostics.  The infinite KMS conclusion does not extrapolate those checks: it uses the separately stated dense-entire-core, diagonal spectral calculus, trace-class, and trace-cyclicity proof.

> **Freeze evidence, not ontology.**
