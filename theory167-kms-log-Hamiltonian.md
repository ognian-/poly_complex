# Self-adjoint logarithmic Hamiltonian

Claim 167.104. The diagonal operator L e_n=log(n)e_n on its maximal weighted l2 domain is positive and self-adjoint, with the finite-support vectors as a core.

The executable carrier in `apoly/theory167_kms.py` verifies 16800 exact basis relations, cutoff defect ranks, finite generator identities, and rational tail bounds as diagnostics.  The infinite KMS conclusion does not extrapolate those checks: it uses the separately stated dense-entire-core, diagonal spectral calculus, trace-class, and trace-cyclicity proof.

> **Freeze evidence, not ontology.**
