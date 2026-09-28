# Information-preserving split-chain fold envelope

For a finite based free integral chain complex with positive rational
metrics, choose invertible rational split bases S_q, with the first r_q
coordinates called visible. Store

    D'_q=S_(q-1)^(-1) D_q S_q,
    G'_q=S_q^t G_q S_q,
    Lambda'_q=S_q^(-1) Z^(n_q),

together with the full addressed native attaching histories and their
authority. Store every block, not only visible-visible incidence. A hidden
summand is not automatically a subcomplex: the off-diagonal boundary blocks
are indispensable. The lattice is stored by its displayed basis, so S_q
can be recovered. Thus the packet reconstructs the original integral chain
complex, metrics, and retained history metadata exactly. The proof is
invertible basis change in every degree, not a spectral uniqueness claim.

After metric orthogonalization, a selfadjoint operator has blocks
L=[[A,B*],[B,C]]. Its visible resolvent is

    (A-z-B*(C-z)^(-1)B)^(-1).

Retain C including its uncoupled subspace, not merely B*exp(-tC)B. The
characteristic identity det(L-z)=det(C-z)det(A-z-B*(C-z)^(-1)B)
holds off spec(C) and extends as a polynomial identity; the two separate
rational factors need not be defined at spec(C). Two three-dimensional
examples with hidden eigenvalue5 versus7 have identical visible memory but
different full spectra. The hidden determinant repairs this lost observer,
but still does not recover integral torsion or native histories by itself.

The square examples with degree-one and degree-two attaching maps, and
2-cell metrics1 and4, have identical real Hodge operators. The envelopes
distinguish them: the primitive boundary is in the integral image exactly
for degree one. Column Hermite normal forms decide membership in the finite
integral image; rational feasibility alone accepts both. This gives a
usable relative-chain obstruction after folding without erasing torsion.

Even an integral filler need not be a positive directed pasting. The
Theory294 relative-cell condition remains necessary: one compatible lifted
1-skeleton and native fillers for those exact addressed face boundaries.
Retaining the histories permits checking those conditions locally on a
specified finite pasting; it does not supply missing fillers or global Kan
descent. The packet is lossless, not claimed smaller in worst-case storage.

This repairs the precise information losses found previously: coupled
memory, uncoupled spectral modes, integer lattice, and native occurrence
data are four distinct parts of the residual, not interchangeable invariants.
