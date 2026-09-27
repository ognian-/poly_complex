# Theory292 independent native-worker review — Hodge and cycle foundry

Reviewer: fresh native algebra/Work2 lane, independently assigned the Hodge
packet after its proofs/code were frozen. Baseline
`396544ed7a16d16c1f3ea611f6314e70f5ce98fa`; advisory only;
`automatic_promotions=0`. No edits were made to the reviewed mathematics.

**Verdict:** the stated receiver-local claims pass this review, including
the maximal real flat (2,2) rank2 bound and the separate very-general rational
e-Hodge corollary. This is not an independent formal proof of the inherited
Griffiths--Dwork connection or the full native cycle input. Those are pinned
necessary dependencies, not reclassified as axioms proved by the new tests.

## Independent reconstruction and source checks

1. Read the complete Hodge, native-cycle and append-only corollary proofs,
   both companion modules and the17-test suite. Reran all17 tests in the
   audited Python runtime: PASS, 10.560 seconds, no optimized assertions.
2. Reconstructed the F2 constraint independently from the actual connection,
   without the author's independent-row pruning or closure helper. For each
   character block, begin with all pole4 coordinate rows J0, then retain ALL
   rows J0,...,Jn using J_(r+1)=J_r'-J_r M through the block dimension n.
   Exact ranks in character order are `0,2,0,3,0,2,3,4`, giving kernels
   `2,0,4,1,2,0,1,0`, total10. This independently reproduces the decisive
   dimension bounds. The author's separate stable-row identities prove the
   stopping/flatness claim, so agreement of finite ranks is not substituted
   for stability.
3. Independently reconstructed the limiting exterior coordinates from each
   inherited canonical lattice: form `z^(4D) Q^-1 P^-1 E_p`, compute EVERY
   maximal minor, take its lowest Laurent order and compare all normalized
   leading coefficients with the exterior coordinates of the claimed limit.
   All39 relevant Pluecker comparisons pass. This calculation does not call
   the author's Grassmann saturation helper to produce its expected answer.
   It uses that helper only indirectly to retrieve the separately reported
   target frames; the reconstruction is by exterior minors.
4. Read the pinned primary residue passage directly from
   `../poly-assist/sources/arxiv/2007.13786/source/gauss.tex` lines163--185.
   Its smooth-hypersurface pole/Hodge identification supports the actual F2
   subbundle used, not a singular-central or residue-eigenvalue replacement.
   Read the CI class and intersection passages directly through read-only
   archive stdout from `1812.03964v5/source.tar`, `intro.tex` lines3--37 and
   `s4.tex` lines1--44. Their actual-ideal containment and smooth-ambient
   hypotheses are retained. The tilted noncontained schemes are correctly
   excluded from the class formula.

## Mathematical points checked separately from test agreement

- The Gram projector is genuinely geometric. Inverse-character orthogonality
  eliminates six blocks; the actual order2 determinant-one automorphism
  splits the remaining blocks into +1 and -1 spaces. The known nondegenerate
  rational plane identifies the -1 image. The coefficient matrix alone is
  not used as a rational Betti descent argument.
- The limiting-frame gauge is correctly handled. Since the strip weights
  have spread at most3, conjugating an O(z^4) correction by z^W leaves an
  O(z) matrix. Therefore it cannot change the limiting Grassmannian point,
  even for singular or dependent displayed columns. Saturation, rather than
  columnwise evaluation, is indispensable and present.
- The real-structure step is valid for each fixed fibre: a complex algebraic
  automorphism still induces an integral map on Betti cohomology. Betti
  conjugation commutes with that real map and inverts its root-of-unity
  eigencharacter. It does not mean conjugating T or rational de Rham matrix
  entries. Pairing the computed kernel ranks with inverse characters leaves
  only the two known lines; actual algebraic L supplies equality. Thus the
  complex rank10 is correctly NOT promoted to ten real Hodge directions.
- The finite-cover obstruction is local on an unramified open set and is
  justified for proper flat cycle families; it makes no claim that every
  special-fibre cycle extends in such a family.
- The tilted remainder proves failure for every scalar lambda, not merely
  tested values: the x0 coefficient forces lambda=0, and the x0^2 coefficient
  then survives under c*t!=0. The monic/free construction does yield actual
  flat schemes, but these are not on the octic. The self-intersection320
  uses a regular embedding into a smooth ambient hypersurface, not an
  unproved smoothness claim about Z.
- The monodromy convention is consistent: multiplication by (i,-i) on the
  horizontal character generators sends A to B and B to -A in the displayed
  column matrix, preserving32I2. Class descent is not scheme-ideal descent.

## Very-general corollary

The separate corollary passes without a hidden Hodge-locus algebraicity
theorem. On each of countably many simply connected disks, rational flat
sections form a countable set. For a non-L section, its holomorphic image
in H/F2 is not identically zero by the reviewed rank2 theorem. A nonzero
holomorphic section on a curve has a discrete zero set (choose a nonzero
local component), so the union over all sections/disks is countable. A
rational Betti vector is real and, in weight4, belongs to F2 exactly when
it is (2,2). Actual A,B give the reverse inclusion. Adding the smooth but
omitted coordinate-chart point T=0 to the exceptional set is harmless.
No effective exceptional list, all-fibre statement, integral saturation,
full-cohomology Hodge conjecture, or Chow-class classification is implied.

No blocking defect was found. Strongest successors are special-fibre Hodge
jumps, integral lattice/period normalization, and genuinely changed families,
not another generic complementary flat-cycle search on this receiver.
Reviewed file digests and machine-check outcomes are in the matching JSON.
