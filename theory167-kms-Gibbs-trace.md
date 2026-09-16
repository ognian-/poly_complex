# Trace-class Gibbs density

Claim 167.110. For beta greater than one, exp(-beta L) is trace class with partition series sum n^(-beta); this Gibbs construction fails the trace-class test at beta at most one.

The executable carrier in `apoly/theory167_kms.py` verifies 16800 exact basis relations, cutoff defect ranks, finite generator identities, and rational tail bounds as diagnostics.  The infinite KMS conclusion does not extrapolate those checks: it uses the separately stated dense-entire-core, diagonal spectral calculus, trace-class, and trace-cyclicity proof.

> **Freeze evidence, not ontology.**
