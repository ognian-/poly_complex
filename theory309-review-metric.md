# Theory309 — independent integral/spectral metric review

Reviewer: the native integral/carry lane, distinct from the metric producer.
Baseline `fd7af636cec781b0cde058b4a7b7681dde48c351`. Read the complete current
`theory309-metric.md`, `apoly/theory309_metric.py`, and its test file, plus
the relevant literal-input, native spring, and observed-space dependencies.
No corpus, atlas, grammar, prior mathematical record, or metric-lane source
was changed by this review. `automatic_promotions=0`.

## Adjudication

The integral projector criterion is correct as stated. For the fixed
rational G-orthogonal splitting, an adapted integral unimodular basis
implies an integral projector by conjugation. Conversely, an integral
idempotent splits every integer vector into its two integral images;
the image and complementary image are free direct summands whose rational
spans are exactly the declared subspaces. Concatenating their lattice
bases gives the required unimodular matrix. Positivity makes the
orthogonal projector well-defined; the proof does not require integral G,
an integral square root, or Euclidean symmetry. This does not obstruct an
unrelated nonorthogonal integral chain reduction.

The graph normal-form proof is likewise sound. The root-deleted oriented
tree incidence minor is unimodular, and the displayed row-block inverse
is exact. In the spring extension, all off-diagonal row operations have
targets outside their source rows, so the stated inverse by negation is
valid. The twenty cancellation identities retain the last two cycle
coordinates and the full101-dimensional lower complement; lower-map
independence makes the claimed integral kernel exact, not merely a
rational-rank inference. The general core degree is `m sum(ell)` with its
orientation sign retained.

Metric covariance, the two G factors in the upper Hodge energy, and the
Schur direct-response/effective-load terms have the correct variance.
The degree20 eliminated determinant is properly distinguished from the
degree10 invariant hidden factor. The scalar rational Schur core is not
misrepresented as an ordinary one-state realization. CW realization,
regularity, and geometric collapse remain separately guarded.

No mathematical correction was required in these reviewed claims.

## Fresh exact reconstruction

An independent audited-Python check read the raw signed incidence entries
from `theory173-k7-incidence-carrier.json`, formed

    K=diag(A^t A,2)+(e0-e20)(e0-e20)^t,
    E=diag(1_20,1),

and constructed the native observed subspace by exact rational
Gram–Schmidt: start from the two load vectors, repeatedly orthogonalize
against accepted rational vectors and append the energy-image of each
new accepted vector. This path used neither `minimal_observed` nor the
test suite's orthogonal-nullspace projector reconstruction. Summing
`q q^t/(q^t q)` over the accepted vectors gave:

    observed rank = 11,
    Pi[1,1] = 19/48,
    lcm(projector entry denominators) = 48.

The check verified `Pi²=Pi`, `Pi K=K Pi`, and `Pi E=E` before comparing the
entire result to the producer's projector. This independently certifies
the specific fractional obstruction in the actual receiver.

Two fresh integral normal-form probes used the port with nonzero entries
`ell[0]=3`, `ell[4]=-5`, `ell[8]=1`, whose sum is -1:

- Root7, degree -3: residual core degree3.
- Root19, degree2: residual core degree -2.

For both, exact arithmetic checked `Q Dbar P^-1=D`, `Q^-1 Q=I123`,
integrality of P, Q, and Q^-1, the twenty unit pivots, the signed residual
degree, and independence of the101 retained lower columns. Both passed.
These are fresh probes supplementing the producer's test suite, not a
replay of old work as a trust ritual: they address the new unimodular
constructor and new projector criterion directly.

## Boundaries retained

This review supports receiver-local mathematical proof and exact finite
reconstruction. It is not Lean verification, an independent CW attaching
map construction, a regular-polyhedral realization, or a homotopy
classification. The separate Theory308 relative-Hurewicz argument remains
the authority for the balanced spherical top attachment. Main-agent
adjudication and publication remain the only promotion boundary.
