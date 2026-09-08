# Schubert initial/subword Stanley--Reisner theorem

Status: complete at Work 2040.

Under the same six-cell staircase renaming used by the pipe/subword
complement map, every leading antidiagonal monomial of every bounded `S4`
matrix-Schubert generator lies in the staircase subring.  Removing duplicate
and divisible generators turns the 97 raw initials into 76 minimal monomials.
Class by class, these are exactly the 76 minimal nonfaces of the corresponding
subword complexes.

Consequently, in the bounded pinned term order,

\[
\operatorname{in}(I_w)
 \cong I_{\Delta(Q,w_0ww_0)}\,k[x_{11},\ldots,x_{44}],
\]

where the ten matrix variables outside the staircase are free.  This closes
SC07 in `S4` and explains why 107 determinant generators across `S3/S4` did
not numerically match the subword minimal-nonface count.

The direct associahedral port does not close.  The triangular carrier has six
positions, whereas the type-`A3` cluster complex has nine diagonal vertices
and fourteen maximal clusters.  Similar edge counts are therefore retained
as a hostile coincidence; a cluster-word extension is the next required map.

Evidence: [exact identification](evidence/Schubert-initial-subword-SR-identification-v1.json).
