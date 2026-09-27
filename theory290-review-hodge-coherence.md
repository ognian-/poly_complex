# Theory290 independent Hodge, native-cycle and coherence review

Reviewer role: skeptical receiver-local review, not coauthor.
Baseline `f54ddfebdbcc52645b670939c9494a1799220f86`.
**Verdict: the scoped claims pass; no blocking mathematical finding.**
Main adjudication remains required; automatic_promotions=0.

## What was independently checked

The 14 Hodge/native-cycle tests passed under the audited SymPy launcher;
the 13 coherence tests passed under system Python. The reviewer-owned
`apoly/theory290_review_hodge_coherence.py` adds independent checks:

- A six-variable Fermat-fibre e-sector census gives pole counts
  (0,6,12,6,0), without using the author's generic lex-basis enumerator.
- All six binary S-polynomial identities, both full 24-component cyclic
  differential equations, the minors -4/(T²(T²-4)³) and 192/T³, the64
  nonzero entries, denominator locations and residue characteristic
  polynomial are reconstructed from the frozen matrix.
- The explicitly suspended coderivation square vanishes on58 pairs and370
  triples. Another740 shuffle sums are expanded without calling the
  author's differential or shuffle helpers.
- For108 independent integral triangular matrices/targets, the lattice
  quotient order agrees with denominators of their exact inverse solutions.

The full byte pins, commands and exact receipt are in
`theory290-review-hodge-coherence.json`. The review harness initially
rejected its own float from negative Python exponentiation of -1; replacing
that harness expression by integer parity made the exact run pass. No author
mathematics or implementation was changed to accommodate it.

## Hodge connection and period boundary

The minus sign from differentiating F^-k and the positive
divergence/(k-1) in pole reduction are correct. The second binary block
retains its negative T coefficient. The source's smooth-projective residue
theorem applies on T²≠4; T=0 is only an excluded basis chart. The24
directions and symmetry blocks are accounted for, not inferred from the
two visible periods.

Ranks4 and3 are minimal cyclic ranks of the actual residue classes.
They do not assert minimal scalar order for one chosen period. Conditional
on the pinned actual compact marking and its two inherited nonzero periods,
the two character images each have rank1, so the analytic kernel inside
the rank7 module has rank5. No rational kernel basis or Hodge-subvariation
claim follows.

The full frame is logarithmic at T=2. Pullback multiplies residue
eigenvalues by8. Diagonalizable integral residue does not eliminate resonant
logarithms: the given (log x,1/x) solution is an exact hostile. The manuscript
correctly withholds canonical-extension, monodromy-triviality and limiting
filtration conclusions.

## Actual cycles and Work2

The regular-sequence constructor retains scheme containment, multiplicities
and complementary-factor syzygies. Changing generators without changing the
ideal is correctly classified as a new presentation. Split-root examples
are genuine sums of planes. The square84 plane-difference witness shows
that degree zero is not homological zero.

The projector obstruction is exact: eta fixes each constructed support and
eta*tau^-1 belongs to G; averaging commutes with eta. Thus these separated
cycles vanish in the e-sector, including in rational Chow. This is not an
assertion about all algebraic cycles or an algebraization of excluded W.

For the Work2 edges, the all-odd-q support argument gives stability, including
both endpoints. Spanning-tree gauge charts leave precisely the displayed
affine-line coordinate; their inversion gluing gives a degree-one embedded
P1. The primitive U/V character has one simple zero and one simple pole.
Its graph over P1 minus{1} meets the cubical faces properly and has the
claimed integral boundary. The finite native comparisons cover q=3,5,7;
the general edge result has the written geometric argument. A single graph
is not a closed higher-Chow class. No two-cube filling is proved.

The E11 audit stays on the septic. The O(-10) transition -10 dz/z cannot
be the difference of regular chart one-forms because of its Laurent
z^-1 coefficient. This proves the edge-line obstruction, not the total
object's Atiyah trace or impossibility of cancellation. Capacity564 and
residual0..21 remain distinct from an executed global map.

## Coherence signs and saturation

The unshifted m3 formula and associator identity are consistent. For
|sa|=|a|-1, the compatible dictionary is b1=-sd,
b2(sa,sb)=(-1)^|a|sm2(a,b), b3(sa,sb,sc)=(-1)^|b|sm3(a,b,c).
The author accepted this nonblocking convention clarification and added it
to the reviewed manuscript. Exhaustive basis tests and multilinearity cover
all rational cochains of the interval and triangle through arity3.
They do not certify m4 onward or a global simplicial comparison.

The source has a broader characteristic-zero transfer theorem, but the
local executable correctly retains its smaller scope.
[Cheng–Getzler, v2](https://arxiv.org/html/math/0610912v2)
was checked at Theorem12, Theorems15–17 and Proposition19; its shifted and
contraction conventions are not silently substituted for the local ones.

For the conic, q/X2² is a projective rational function and has divisor Q-2L:
q is reduced and has no denominator-line component. Hence the actual
restricted producer matrix is [2]. Its index2 is removed by adding the
actual line producer, not by asserting integral Hodge failure. The general
determinantal-divisor formula measures the intrinsic target coset order;
a denominator in one Gaussian solution alone remains insufficient.

## Authority and remaining debt

This review is independent exact reconstruction and written mathematical
inspection, not a Lean proof or new source authority. Inherited actual period
initial values were accepted as pinned inputs, not rerun as a trust ritual.
Full canonical normalization, omitted periods, native two-cell fillers,
the global E11 Atiyah model, higher commutative arities and an actual
Theory284 cycle matrix remain open. No standing hard gate is discharged.
