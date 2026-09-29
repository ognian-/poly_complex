# Theory318 — independent review of integral response and higher comparison

Reviewer: fresh blind metric/geometry agent, after its own blind packet and
metric/source work. The reviewer did not author these four root lanes.
Baseline `bd5b584933c11071ea4db19db7654c45ce461434`.
Advisory review only; `automatic_promotions=0`. No root-owned file was edited.

## Verdict and executed checks

Accept the stated scoped results for main-agent adjudication. No blocking
mathematical, sign, or API defect was found. All 19 supplied tests pass:
7 integral-metric, 4 higher-transfer, 4 overlap, 4 corner tests. Command:

```sh
env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/tests:/home/ogi-agent/github/poly_complex/apoly:/home/ogi-agent/github/poly_complex /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python -m unittest test_theory318_metric test_theory318_transfer test_theory318_overlap test_theory318_corner -v
```

Additional independent probes passed: an explicit Smith-character bijection
on all 704 classes; five wider brute-force lattice fibres including actual
ties; a separate generic implementation of the displayed unshifted
A-infinity identity through arity four; exact balancing ranks using SymPy
rather than the production rank helper; and recursive evaluation of all five
octonion multiplication trees on all 4096 grade quadruples. These are fresh
checks of new results and necessary dependencies, not unrelated replay.

## 1. Two-boundary lattice: quotient, minimizers, and comparisons

Read `theory318-metric.md`, `apoly/theory318_metric.py`, and its tests.
Completing the square gives precisely the displayed centre and continuous
minimum. D-I is positive definite (47,637 are its leading minors), proving
the full block Gram positive definite. The HNF columns (176,0),(32,4) are
the claimed integer combinations of D's columns and have the same index704.
Smith invariants (4,176) follow from gcd4 and determinant704.

An independent explicit quotient isomorphism is

    b=(p,q) |-> (q modulo4, 5p+4q modulo176).

Both characters vanish on D Z². Conversely, if q=4k and
5p+4q=0 modulo176, then p=32k modulo176, since 5 is a unit modulo176.
Thus the kernel is exactly the displayed HNF lattice. Surjectivity follows
by choosing q for the first character and solving for p modulo176. This
also explains why the service's HNF representative is not itself a pair
with componentwise direct-product addition: reducing q creates a p carry.
The current text does not falsely assert componentwise addition; an optional
API clarification could name the representatives explicitly as HNF normal
forms or expose these Smith characters if group operations become a client.
This is not a requested correction to the current minimum service.

The complete residue-class arguments in both orders are valid. The inner
distance term is constant on y modulo3 in the first order and x modulo5
in the second; the remaining strictly convex quadratic is minimized by
every nearest representative in each class. Each order therefore preserves
all global ties. The joint enumeration radius is proof-derived, using
rounding cost25 and eigenvalue lower bound176/17, and remains valid for
unbounded mathematical boundary inputs. The literal bit cap is only an
implementation resource guard.

Fresh brute-force fibres b=(24,-8),(-8,10),(16,2),(-97,63),(113,-87), over
the larger integer box [-12,12]², matched exact minima and full minimizing
sets. The first three are actual tied fibres, strengthening the supplied
test which separately tests the nearest-integer tie helper. These finite
checks corroborate, rather than establish, the written complete partition.

The correction is nonnegative and vanishes precisely on D Z². Its zero set
therefore identifies its minimal translation-period lattice. On the old
line b=(16n,-10n), the u-dependent energy is unchanged; the boundary term
changes from25n² to356n², exactly accounting for the331n² correction.
The order22 of the line class follows from the reduced denominators of
D^-1(16,-10)=(5/22,-7/22). No scalar-period extrapolation to the whole
noncyclic memory group occurs. Boolean/noninteger inputs, new receiver
claims and extra fields reject, and outputs preserve input isolation.

## 2. Terminating A-infinity projection: full signs and authority

Read the new transfer proof/code/tests and the inherited six-basis operations
in `apoly/theory317_transfer.py`, plus the relevant written SDR proof.
The only nonzero p2 values are indeed (x,x²),(x²,x), each equal to v.
Degree(p2)=-1, strict unitality and split W/F preservation are correct.
The unary map induces the cohomology isomorphism with basis1,x²y.

Independently applying the full displayed convention gives these signs:
on the left, insertion of m_s after r inputs adds Koszul exponent
`(2-s)*sum_(j<=r)|a_j|` to `r+s*t`. On the right in a binary partition
(i,j), passing p_j across the first block adds
`(1-j)*sum_(first block)|a|` to exponent i-1. A separate checker using
these formulas, the six literal degrees0,...,5 and no production p2/helper
operations verified all basis tuples through arity4. It confirms the
nontrivial arity3 factor `(-1)^|a|` in the displayed equation.

The universal argument is sound independently of that finite check.
For augmentation-ideal inputs, products of nonzero positive p1/p2 images
vanish since v²=0. The only possible nonzero two terms on the arity3 left
side occur at (x,x,x), where they cancel. A unit gives strict cancellation
with the right side, not an omitted exceptional case. At arity4 the only
possible target term is p2*p2 and is zero. Beyond arity4, binary source and
target operations and p-component support {1,2} make every term zero.
The input(y,x²) forces scale1 in arity2; other scales are honest rejected
morphism candidates, recorded by a false `all_arity_equations` flag rather
than automatically promoted. The unary p1 remains a quasi-isomorphism but
is not strictly invertible. Composition p i is strictly identity; the
unconstructed higher homotopy i p~id is explicitly retained as debt.

This is a genuine all-arity A-infinity theorem on the named rational CDGA.
It is not a theorem on the native noncommutative S,T receiver, nor by itself
a mixed-Hodge-diagram comparison or a proved universal termination rule.

## 3. Geometric homotopy: sign and primitive choices check out

The common piecewise-smooth CDGA and its PL/smooth comparison are explicitly
inherited geometric/source premises. This review checks the new construction
conditional on those premises; it does not independently rebuild the global
de Rham comparison theorem or supply its omitted executable cocycles.

In coefficient-first notation, D(alpha(t)) is
`d alpha+(-1)^degree(alpha) alpha' dt`. Therefore the minus sign in
`H(X)=f(X)+t(g(X)-f(X))-kappa_X dt` is correct and makes it closed.
For the degree4 relation R+U dt, closedness gives dU=-R'. Its class is zero
coefficientwise: the interpolated degree2 classes are constant and obey
the relation in H(B)[t]. Thus polynomial primitives beta exist. Altering an
arbitrary beta by `(1-t)(f(b)-beta(0))+t(g(b)-beta(1))` changes only closed
coefficients and sets exactly the required endpoints.

Now d(U+beta')=0. H³(B)=0 supplies eta of degree2 and

    D(beta+eta dt)=R+(-beta'+d eta)dt=R+U dt.

The a-generator construction is identical with relation degree6 and H⁵(B)=0.
No endpoint restriction on eta is necessary because dt restricts to zero at
an endpoint. Freeness of K, together with odd squares vanishing in a CDGA
over C, extends these assignments to a genuine CDGA homotopy. This proves a
choice-parametric unfiltered comparison, not equality of ranks alone.

I reread the mirror's `DB-Massey.tex`, Definition `mhc-defi` and `MHD-sec`:
W-filtered comparison quasi-isomorphisms, strictness and pure associated-
graded cohomology are separate conditions. The current proof correctly
does not infer them from this unfiltered homotopy. Its strict-real endpoint
obstruction is narrower than a prohibition of arbitrary filtered zigzags.
No geometric execution flag is set by the finite all-arity service.

## 4. Logarithm overlap and four-corner side checks

The two logarithm branches differ by0 on the upper component and2pi i on
the lower component. Constants on connected charts produce the diagonal
coboundary (-1,1) in each addressed overlap row. Its harmonic complement
is the anti-diagonal, with harmonic squared norm `||r_- - r_+||²/2` and
nonzero Laplacian eigenvalue4. The module dimensions and normalized
projection energy tau(p)/2 follow. Spatial differentiation is not made
L-infinity-linear over its own base variable. The finite-cover output is
the induced obstruction-class multiplication; it does not claim to have
constructed every chart component of the pulled-back cover. The statement
is about constant-correction cohomology, not arbitrary sheaf cohomology.

For the corner lane, the literal matrix-unit balancing relations have
individual ranks12 for each q-corner and joint rank15. Thus either quotient
order gives dimensions16 ->4 ->1. Their common surviving functional is
delta_ij delta_kl. Right extension along pMp to pM multiplies finite complex
dimensions by tau(p)=1/4, giving1024,2,1022 as written, without multiplying
intermediate trace ranks.

An independent recursive octonion multiplication evaluated all five trees
on all4096 grade quadruples and matched the production signs exactly. The
ratio cocycle is the coboundary of the actual inherited alpha table, hence
satisfies the pentagon; its ordinary ungraded composites need not agree.
The balanced matrix coefficient is the same scalar for every tree, so the
graded coherence descends. Zero coefficient paths correctly have all five
zero outputs. No ordinary associativity or new II1 completion is inferred.

## Findings and remaining debt

No correction is required in the reviewed scope. Optional future polish:
make HNF-versus-Smith group-coordinate semantics explicit if an addition
interface is introduced, and promote one of the actual tied lattice fibres
to a regression fixture. The current mathematical proofs already cover both.

Remaining debt is correctly stated: no general integer-programming service;
no higher homotopy i p~id, native S,T comparison or arbitrary terminating SDR;
no W/F/DB endpoint upgrade or executable global primitive producer; no
arbitrary holomorphic-sheaf claim; no ordinary associative octonion law.
These are unchanged obligations, not negative conclusions from bounded tests.

## Pinned inspected bytes

```text
28f9fcd77d79ecce58e1e8f27f50eacdc894aa05a052f0b27154e5521d5bace3 theory318-metric.md
bcac02ee0c5e395da4a764aeea8994ad9caaf41b87336336d845fcb51de54406 apoly/theory318_metric.py
b7a5e66b153553c5a22e8c36901709ae91e3e088e404a275404bedb3fe4e9765 tests/test_theory318_metric.py
c568624ecd29a285c18d7dd5e04f493dfd1ae38da1a9102053dbda99f30b0c69 theory318-transfer.md
1ae77e89b91758e02c91e4b09cce27f1f0364f6622626154a985d3a8e3d7b314 apoly/theory318_transfer.py
9afc27cecafb4ff0fccb1966222b99cad2c54277a42f6911afdc7a5b17f5d7b9 tests/test_theory318_transfer.py
317e946ae2e1add9f29c1a683be17b05e30791c0b2e388107813a1062d8db04f theory318-overlap.md
c01ea226a90ed3ce81c1c1813222acbb92992a7d6e611fe7b83944ec5d3728ea apoly/theory318_overlap.py
3b2b069dcb387a046b75875612cb6dee08837eea6f60e9324dca5b956b887113 tests/test_theory318_overlap.py
6d1939f386523b3c2a178596dfb0df0915b5a480f1674b45edba5ce7b372ca9f theory318-corner.md
53856f42c939f1357cfb5f38f0971fb90f0c471fed324435e1cbe333829db792 apoly/theory318_corner.py
c86547a2ec221a7816b2f572e23cec2598e407e620e5acfcdf78f6be2ab48b5d tests/test_theory318_corner.py
f0606a31f07ac88796a4e256b234cacfbbd3fe86b1cc9539743e285e7d523518 theory317-transfer.md
cb730429b45d02d70a3917ff5736842b2b3e513d3c152e47d0bbab822ff13fc0 apoly/theory317_transfer.py
b62fafc603d6a92855339b183b402631b2f89e8cfdecf5df31278e4cd521b7ab theory317-corpus-hodge.md
967e6158a4f556a3e5e233d0b2a4607da46ae8ef0f1fb32cc3653ab187fa5505 theory315-rdic-v5.json
a368975a6001ae521380c9bb2813280d2116621dfe54e86220a1f04a6ec3103c ../poly-assist/sources/arxiv/2609.21034/source/DB-Massey.tex
```
