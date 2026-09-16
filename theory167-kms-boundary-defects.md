# Cutoff boundary defect and strong convergence

Claim 167.109. The cutoff shift has initial defect rank N-floor(N/m); its zero-extended compressions converge strongly, but never in norm, to V_m.

The executable carrier in `apoly/theory167_kms.py` verifies 16800 exact basis relations, cutoff defect ranks, finite generator identities, and rational tail bounds as diagnostics.  The infinite KMS conclusion does not extrapolate those checks: it uses the separately stated dense-entire-core, diagonal spectral calculus, trace-class, and trace-cyclicity proof.

> **Freeze evidence, not ontology.**
