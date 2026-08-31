# Work 578 — Independent higher-jet reconstruction

Status: complete. Date: 2026-08-31.

The campaign has been reconstructed by a standard-library-only checker that
imports no campaign module, executes no builder, and makes no network or
subprocess call.  From twelve sealed inputs it independently rebuilds:

- all 100 Koszul block/characteristic/order formulas and 80 directional
  transition formulas;
- the 25 ordered and nine quotient block objects;
- all 36 candidate pairs and the unique delayed-collision winner;
- its \(q^3\), annihilator, and first-Fitting separation;
- all 271 partition reconstructions of totals at most twelve;
- the arbitrary-delay formula through eight independently generated depths;
- the odd-primary symmetric-square \(\Gamma\) profile;
- the full mixed \((\mathbb Z/4)^6\oplus(\mathbb Z/2)^{15}\) quotients through
  \(q^2\);
- the complete mod-two divided-square profile;
- the r3 reflection, stability, certificate, and trusted-root boundary;
- all twelve theorem scopes and 74 passing attacks.

The cleanroom reproduces the key quadratic contrast without using a symbolic
algebra package: the full two-primary quotient separates at \(q^2\), while the
mod-two profile remains identical.  Its finite lifting calculation directly
counts kernels in the mixed exponent-four/exponent-two group.

All 37 independent checks pass.  The frozen report digest is
`eda283feb5ba729f90ada56e328bafea6fe53d044a952c72b8a144efee9035a5`;
the archive SHA-256 is
`397a70e010e8f1d18a113be4f119db2cdc19a4358a1c7a3b71aac327ddd01ca0`.
This is mathematical reconstruction from sealed data, not an environment
replay and not a second authority that can promote claims by itself.

> **Freeze evidence, not ontology.**
