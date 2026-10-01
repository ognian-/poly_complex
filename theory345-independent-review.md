# Theory345 bounded independent skeptical review

Status: advisory review, no mathematical blocker found in the reviewed native
receivers. This is not an atlas adjudication or automatic promotion. Root owns
the authoritative integration; `automatic_promotions = 0` is unchanged.

## Scope, independence, and pins

The review read AGENTS.md and the new overlap, normalization, uniform, pole,
cross, and geometric modules, their corresponding mathematical documents, and
their tests. No author files, corpus files, atlas, or grammar were modified.
The reviewer added only this report and `tests/test_theory345_review.py`.
There was no old-campaign replay, corpus download, or commit.

The scientific baseline is `098a568df5635a33613ebea6368ca7bc76ac10b4`;
review-time HEAD is `b4ef124053d89c68382dcad66a1323c54c1daf3f`. The digest
inventory below pins the actual reviewed working files, not merely HEAD.

Prior exposure is disclosed: this reviewer previously read wave43 primary
sources for toric equivariant bordism, signed multisegments, supersingular Tate,
and toric normal bundles. That earlier packet motivated the cyclic parity probe
and the distinction between supplied rational correspondences and a generic
cycle producer. This is therefore a skeptical independent reconstruction, not
a blind benchmark pass. No root synthesis or expected-conclusion report was
used. Root subsequently supplied two final-status clarifications: the
normalization document now correctly records 15 tests, and the storage preflight
had been corrected following a separate reader's finding. The present report
does not claim to have discovered that storage finding.

Success criteria were receiver-local signed checks, coefficient-sensitive
obstructions, hostile examples, and written-proof scrutiny. No general Hodge,
CM, discrete-Lie, heat, or unrestricted geometric gate is discharged here.

## 1. Integral higher incidence and the top fold correction

Reviewed locations: `apoly/theory345_overlap.py:71`, `:96`, `:122`, `:252`,
`:287`, `:293`, `:351`, and `theory345-overlap.md:60`, `:119`, `:219`.

The source is the actual cubical 3-skeleton with chain counts
`(81,324,486,324)` and **no attached C4**. Its native subdivision has counts
`(81,1134,2916,1944)`; these are not the counts of the full ambient
Freudenthal 3-skeleton. The integral tensor contraction proves
`dK+Kd=Id-IP` through degree 2. Independent signed boundary reconstruction
also checks this identity on mixed chains with negative and nonunit integer
coefficients, rather than inferring it from rational ranks.

The Smith checks support primitive source homology `Z,Z^4,Z^6,Z^84`, with
boundary ranks `80,240,240` and nonzero invariant factors all 1. The Euler
characteristic is `-81 = 1-4+6-84`. The 80-dimensional ambient-four-boundary
image remains nonzero in source H3; the four coordinate three-tori are its
complement. Ambient four-cube contraction is an explanatory comparison, not a
source filler. There is no source fundamental four-class.

The cellular quotient has local transfer with 81 lifts in every degree and
`qT=81 Id`. Local lift cardinality must not be confused with homology degree.
On H2, `q_*=9I_6`: it is rationally invertible, has integral cokernel
`(Z/9)^6`, and reduces to zero over F3. On H3, the image is `27Z^4`, kernel
rank 80, and cokernel `(Z/27)^4`. The degree-three minimal projection of
transfer has multiplier 3, but the native top transfer is not just that
projection. Every `T3[I]-3t_I` is a nonzero retained source cycle with zero
minimal projection and quotient image. Independent controls verify its 81
nonzero coefficients: 27 equal to -2 and 54 equal to 1. Filling it requires
the explicitly named ambient four-cells, which remain unadjoined.

The signed Alexander--Whitney cup formula retains shifted right origins and
Koszul signs; author tests include nonclosed Leibniz controls. The H2
intersection matrix is a genuine **ambient** torus pairing, unimodular with
determinant -1. It is not an internal source intersection form or a Hodge
cycle constructor. No correction is needed in the reviewed claims.

## 2. Reedy variance, noncentral choices, and cyclic coefficients

Reviewed locations: `apoly/theory345_normalization.py:80`, `:100`, `:129`,
`:183`, `:217`, `:279`, and `theory345-normalization.md:10`, `:104`, `:175`.

The finite monotone category and covariant representables are implemented
with postcomposition naturality. The splitting is by right multiplication
by Phi. Over `F2[x]/(x^2)`, all four actual choices satisfying `a+b=1` occur;
the projector is idempotent but noncentral. Left singular annihilation must
not be silently changed into right annihilation. Independent controls check
the surviving off-diagonal natural transformation and noncentrality for every
choice. `Hom(Delta2,Delta1)=R(i1-i2)` while the reverse Hom vanishes; these are
not core-groupoid orthogonal blocks. The parallel section obstruction is
retained: separately unique sections can have an empty joint fiber.

For the cyclic operator `I+T`, the N=1 entry is 2 over Z and 0 over F2.
The additive stencil correctly retains both coincident occurrences. For odd
N, rational inversion needs 1/2 and integer image retains its parity guard;
for even N the alternating obstruction and affine choice fiber are retained.
Over F2 both parity cases instead have the constant kernel and sum-zero image.
Independent enumeration of all F2 inputs through N=5 checks the complete
fibers, including N=1. A rank over a nonfield is not inferred from these
field ranks.

The free shift receiver preserves multiplicity addresses, the lower tail at
`L-1`, and finite-support boundary conditions. It is not a cyclic wraparound
receiver; independent examples distinguish these outcomes. This is a new
source-inspired receiver-local construction, not an imported peeling theorem,
representation-theoretic distinguishedness classifier, or unrestricted
duality transport. The source `VA_q` hypothesis requiring invertibility is
not satisfied by q=2 in the dual-number ring, and the code does not apply that
theorem there. No correction is needed in the reviewed claims.

## 3. Lossless bounded capture and gauge-complete reentry

Reviewed locations: `apoly/theory345_uniform.py:28`, `:34`, `:123`, `:147`,
and `theory345-uniform.md:3`.

The admitted capture is the fixed manifest path, not an arbitrary filesystem
reader. Manifest, packed chunks, decompression output, aggregate bytes, chunk
inventory, and row inventory are separately bounded. The reviewed final
preflight validates declared totals before reading chunks. Chunk offsets and
filenames are exact, compressed and raw digests are checked, and bounded
decompression rejects incomplete streams, trailing data, and oversized output.
These changes do not relax ordinary literal ingress caps.

The 12 chunks contain 8,092,950 canonical raw bytes and 8,127 full signed
columns. Admission verifies native cells and ordered faces, signs, residuals,
input-boundary columns, minima, sheet occurrences, and the **specified** local
contraction gauge. It checks equations against stored dependencies; it does
not replace the retained outputs with a regenerated hidden hierarchy or merely
accept any solution of the same boundary equation.

An independent read-only profile of stored-column calls extracted dependencies
for each active row, excluding self-lookups, and treated final witness lookups
as roots. All 8,127 columns are reachable from the 315 witness roots; there is
no disconnected retained component. This is bounded dependency closure of the
frozen five-dimensional/five-stage witness, not global mesh exhaustion.
Independent executable controls check canonical raw-byte totals and reject
deletion of an internal noninitial dependency column. The author suite also
checks missing/reordered/duplicate rows, signed cell data, gauge changes,
forged totals, and oversized reads. No remaining blocker was found.

## 4. Variable conformal forms and quaternionic determinant bound

Reviewed locations: `theory345-pole.md:5`, `:21`, `:32`, and
`apoly/theory345_pole.py:36`, `:66`.

For the fixed four-real-dimensional receiver, smooth compactly interior
supported phi, `g_e=exp(2 epsilon phi)g`, and fixed relative or absolute Hodge
boundary conditions, the middle-degree Hilbert space and star on 2-forms are
unchanged. The codifferential on degree 2 is multiplied by `exp(-2f)` and the
closed form is the stated positive weighted integral. Smooth bounded positive
weights give equality of **form domains**, not operator domains. The bounded
Taylor remainder and mass-one positivity are justified at this written
analytic level; variable coefficients do not preserve the old Fourier clock.

The fixed-functionals Riesz square has a real differential commutator:
`B_e=exp(-2f)B-2 epsilon exp(-2f)dphi wedge F_R`. A local independent control
with `phi=y1`, `F_R=dy2`, and epsilon=1/8 gives coefficient -1/4 at phi=0,
even though the original local B vanishes. Dropping this Leibniz term would
change the square.

Authority clarification: the executable pole port receives epsilon, M, and
fixed theorem-scope declarations. It does **not** receive/evaluate an arbitrary
phi, currents, an unbounded operator, or their domains. Its analytic fields are
a theorem-parameter receipt under the written assumptions, not runtime
certification of a user's phi bound or numerical operator construction. This
is a publication boundary, not a defect in the written analytic proof. Root
confirmed that final specifications will preserve this distinction.

The universal oriented quaternion determinant identity is supported both by
the algebraic reduction in the written proof and the author's exact symbolic
companion. Independent scalar/vector quaternion multiplication and rational
Gaussian elimination agree on 24 separately constructed rational inputs.
The explicit trigonometric estimate uses horizontal sign adjustment and gives
`|A cross B| >= 1/64`; radial factors are at least 3/8, hence mixed determinant
`<= -9/262144`. Independent rational bounds `sqrt(2)<3/2`, `pi<22/7` give
the needed constant `<8` without relying on samples. The floating grid is
only an observer. The actual mixed map exists, but free seed maps are not
supplied, so the full free product remains conditional. No octonion,
fractional-cell, heat, or von Neumann construction follows.

## 5. Marked complete toric inverse and optional geometric guards

Reviewed locations: `apoly/theory345_cross.py:16`, `:27`,
`theory345-cross.md:3`; `apoly/theory345_geometric.py:126`, `:277`, `:395`,
`:427`, `:462`, and its corresponding mathematical document.

The toric example is the complete smooth Hirzebruch fan, not an orthant or a
generic quasitoric quotient. Independent covector pairing recovers each marked
ray pair for every parameter in the public range -8..8. Inverting the dual
weight matrix is the correct marked-fan inverse; unordered pairs preserve the
marking up to permutation. Betti numbers alone cannot recover the parameter.
Source classification scope must still retain compactness, completeness,
complex smooth toric realization, and equivariant marking. The categorical
duality defect is an actual finite formal fixture, not construction of the
source's full sheaf category.

The optional geometric clients preserve the necessary different guards:
the characteristic-two conic is unramified with normal line O(4), while its
Frobenius precomposition has zero differential and is rejected. Actual minors
and Bezout reconstruction determine the affine determinantal scheme; generic
rank and expected-codimension qualifications remain explicit.

The specialization client supplies actual rational cycle correspondences on a
constant smooth proper P1xP1 DVR family. It does not fabricate cycles from a
formal projector or import an arbitrary lifting. The degree-two square map is
actual finite flat and satisfies push--pull by 2, including inseparable
characteristic 2. Its rational Chow coefficients permit 1/2 even when the
base field has characteristic 2; this is not field inversion in F2 and does
not imply unramifiedness. Independent controls separate these two uses of
characteristic 2. The Kähler client retains the positive product-cone guard,
not just a positive-square test. No general Hodge or supersingular Tate claim
is promoted by these bounded examples.

## Execution evidence and remaining debt

All 65 reviewed author tests passed: 43 stdlib tests for normalization/cross/
geometric in 1.249s, and 22 Sage tests for overlap/pole/uniform in 32.660s.
All 11 new independent controls passed in 4.208s. Commands used
`PYTHONDONTWRITEBYTECODE=1` and
`PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly:/home/ogi-agent/github/poly_complex/tests`:

```text
python3 -m unittest -v test_theory345_normalization test_theory345_cross test_theory345_geometric
/home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/sage-10.9/bin/python -m unittest -v test_theory345_overlap test_theory345_pole test_theory345_uniform
python3 -m unittest -v test_theory345_review
```

The independent suite covers signed integral contraction; top transfer
corrections; integral-versus-F3 fold loss; off-diagonal Reedy naturality;
noncentral choices; all small F2 cyclic fibers; free-tail versus cyclic wrap;
marked toric inverse; quaternion determinant and explicit bound constants;
nonzero Leibniz correction; characteristic-two geometry versus transfer; and
lossless capture reconstruction/dependency deletion.

These are computational and independently reconstructed controls alongside
written proofs, not Lean kernel verification of the deeper geometry or
analysis. Remaining debt includes all unprovided C4 source attachments,
general geometric cycle/motive producers, arbitrary lifting and supersingular
guards, operator execution/domain transport, free seeds, and full native
categorical reconstruction. None is erased by the passing tests. Useful cheap
successors are new receiver-local producers with the same guards, not broader
claims based on existing finite ranks or source adjacency.

## Reviewed SHA256 inventory

```text
657d2521c62caa62d38f0683dc31e6fc68e99caf6be0822ade190298971d98a8  apoly/theory345_overlap.py
278313082ec1e43336b402711c6474089d9b3940721b94efa73218be27cb3cef  theory345-overlap.md
a2b036a019f66c8a57da77e5f8e12743f5cc231408a6c52c144dc68e73d524a2  tests/test_theory345_overlap.py
61c91ee279e3bee860d5b6a4ae1d9bedffdd9a193db801281ac76102b518e062  apoly/theory345_normalization.py
858948fbde5cbdffb3c047b6b2470c58c6830ff4c265f0ad04ffb27cf651602b  theory345-normalization.md
f30a60ac8b1291ac7d6e645d7ad4b866e9d9c47ddf8c2e2169ebb8583bd38cf8  tests/test_theory345_normalization.py
f8b76bb3fa75a95d64afa17749a7c0f2460e22f98e7af444c2fe4795ee908dcd  apoly/theory345_uniform.py
12e0a5afd4af1c9cbb985e39ebe53c3952405ee2d605adda22227c8395512b99  theory345-uniform.md
16499aec0350df74db1f11707f40b7130bdf651420a1171543c3b2cb11638116  tests/test_theory345_uniform.py
5f451bbc9391238aafb5525a9a7ee76d20dadc4a770a10e8e72330f032b46719  apoly/theory345_pole.py
53089ea607c822667973bae2c466ec42aff64057ae33982b2ce4386057442a97  theory345-pole.md
ab6e4211ada431118dc06f186072433045ba9358e2e78f86a2b4199111bf3d71  tests/test_theory345_pole.py
f7ce97ed66c19763550d565f62c894356b93c3aeddb5e0324254ce57eae03691  apoly/theory345_cross.py
fef7998f6e13214adca9004d27e90bd0f094a2e33f50d40394809c036f19953d  theory345-cross.md
44ab773b71e88a63378122695f21364f14f3546b69909e145943b1fdd0f32eb6  tests/test_theory345_cross.py
ac97eada52e93eb63836502e7e79e54ea737ff27c294a44070a9400c0811fefc  apoly/theory345_geometric.py
27f01409ccbf8a295c652ffc79beeaee85fdfec745da5f4471a1de640485387b  theory345-geometric.md
a79c4036bac0a0d174fcad2ed6de9142a3ebece95e04a579a3b964a98bde4b83  tests/test_theory345_geometric.py
ccc6b1e3df81ccdfa537614f0f844471d62c61d1fb14b8e4a6b5006ca1e4607c  hierarchy-captures/theory345/manifest.json
5597e0cfc84314cf6b18b8313cfb250123671d52db9d49145301214239fb0a17  tests/test_theory345_review.py
```
