# Independent primary review of the Theory424 C49 and octic receivers

Advisory packet only. `automatic_promotions = 0`; root alone adjudicates and
publishes. Baseline observed on entry:
`1f68754ddeccba9b9e8348c18578009c6bfea265`.
Only `campaign-code/theory424/review-primary/` was written. No atlas, grammar,
global registry, source mirror, or Git history was changed.

No blocking mathematical defect was found in the **bounded requested claims**:
the actual C49 integral basis and order18 action, its invariant lattices and
coinvariants; rational rank900 for the specified octic parameter monodromy;
and cancellation of the specified multiplicity12 cones as signed cycles.
The octic conclusion uses the inherited stable curve/specialization inputs and
the receiver-local comparison argument below. A successful finite checker is
not itself the geometric proof. No original18/84/134/24 marking, full144
action, period matrix, unrestricted Chow inverse, integral fourfold Smith
form, or Hodge conjecture conclusion follows.

## Evidence and genuinely independent reconstruction

`independent_review_v1.py` reconstructs the integral cellular kernel directly
from the full incidence matrix, independently of the root's spanning-tree
kernel. Its receipt passes. `independent_review_v2.py` retains that test and
adds quotient genera, saturated invariant lattices, and actual inertia checks;
its receipt also passes. Their input SHA256 pins are in their receipts.
The v2 calculation takes approximately21 seconds in the available Sage10.9.

The tested invocations used the environment's Sage Python wrapper for the
two Sage checkers and ordinary Python for the public-service check:

```sh
/home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/sage-10.9/bin/python /home/ogi-agent/github/poly_complex/campaign-code/theory424/review-primary/independent_review_v2.py
/home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/sage-10.9/bin/python /home/ogi-agent/github/poly_complex/campaign-code/theory424/review-primary/interval_initialization_review_v1.py
python campaign-code/theory424/review-primary/service_review_v1.py
```

These receipts are now frozen. A later replay should write a new receipt
version rather than overwrite the pinned outputs.

The reconstruction verifies that the saved98 cycles, together with the36
face-boundary rows, generate the entire133-dimensional integral graph-cycle
lattice with index1. The face relation lattice has rank35 and all its nonzero
Smith entries are1. Thus the98 cycles form an integral basis of capped H1;
this is stronger than rank agreement or rational spanning.

For an independent intersection check, fan-triangulate every ribbon face by
adding a face-center vertex. There are228 vertices,972 edges and648 triangles.
The cochain representatives use tree gauge: zero on the191 tree edges, and
the active columns of the inverse unimodular change matrix on the133 remaining
edges. These are integral cocycles dual to the98 supplied homology classes.
For each oriented face word, set the first radial cochain value to0 and update

    r_next = r_current - sign(dart) * x_edge.

The face relation implies closure after the last corner. Order triangle
vertices as base, branch, center. Alexander–Whitney cup evaluation is

    sign(dart) * x_edge * y_radial_at_branch.

There is a necessary orientation point: with counterclockwise vertex rotation
rho, the permutation `phi = rho alpha` follows **clockwise** face boundaries.
Negating the sum of those face words recovers the complex fundamental class.
The resulting dual cohomology pairing is exactly `-J_H^(-1)`, as required for
the saved homology intersection matrix J_H. It is alternating and unimodular.
This checks the intersection sign through a separate construction, rather
than repeating the chord-alternation formula.

The three deck matrices were reconstructed from their action on actual edge
chains and then evaluated on these dual cocycles. The discrepancy from each
saved deck image is verified to lie in the integral face relation lattice.
Their common coinvariants have free rank2 and six nonzero torsion factors3.

For each named subgroup, quotient sheet orbits produce an independent sphere
monodromy representation. Riemann–Hurwitz gives quotient genera

| subgroup | quotient degree over sphere | genus | invariant polarization |
|---|---:|---:|---|
| h |18|25|(1, 2 repeated24 times)|
| s |12|13|(3 repeated13 times)|
| p |12|13|(3 repeated13 times)|
| sp |12|9|(3 repeated9 times)|
| sp² |12|17|(1, 3 repeated16 times)|
| C3² |4|1|(9)|
| full18 |2|1|(9)|

The stored invariant bases are separately checked saturated, invariant,
of exactly twice these genera, and to have the displayed restricted Smith
forms. The actual inertia over E0 has no h-component and spans both C3
directions. This supports the root's integral pullback argument: the
unramified Eprime→E0 isogeny has index2 on cohomological pullback; the ramified
C49→Eprime map is surjective on H1 pushforward because inertia can correct
the monodromy of a lifted base loop without changing its base homology class.
Duality gives primitive H1/cohomology pullback in that degree9 step. Therefore
the index2 of E0 pullback in the saturated rank2 invariant lattice is coherent
with degree18 and restricted pairing9. This uses actual inertia, not dimensions.

## Interval continuation and hostile controls

The reviewed implementation is exactly sphere v4; failed v1/v2/v3 drafts earn
no authority. The code's algebraic straight-stem distances and certified
angular order identify an embedded geometric star. At a branch point,
`v-b = u^e` sends a positive base circuit to the next counterclockwise lifted
ray, fixing the rotation convention.

For every accepted step, the true radicand ratio lies in the certified open
right half-plane. Its logarithm has a unique continuous branch starting at1.
Multiplying the initial root enclosure by exp(log(ratio)/n) therefore encloses
the actual root continuation. Direct endpoint root boxes enumerate all roots;
a unique overlap with the predicted enclosure isolates the correct endpoint.
Outward interval arithmetic loses correlations only by enlarging enclosures,
which can cause rejection/bisection, not false uniqueness under these guards.

The independent probes reject four nonfinite interval shapes in each of f0,
f_arc and f1 (12 probes), and reject cut-crossing/zero-containing ratio boxes.
`interval_initialization_review_v1.py` independently checks all36 initial point
boxes finite, nonzero, pairwise disjoint, and enclosing their four radical
equations. Three nonfinite initial root states also reject. The full3583-step
continuation was source/code reviewed, not replayed as a trust ritual.

Two hostile results are stronger warnings than simple expected failures:

* Reversing every branch cycle while retaining base rotation still produces
  V/E/F =192/324/36 and genus49. Thus the geometric positive-continuation
  argument is essential; Euler and local cycle profiles do not certify it.
* Omitting the origin produces V/E/F =180/288/12 and still genus49. Its product
  fails the unramified-infinity requirement. The product/infinity guard and
  actual origin valuation are essential; the final genus alone cannot detect
  this omission.

## Octic proof bridges independently reconstructed

Start from the actual equation in the y=1 chart:

    (x^4+s/2)^2 = z^8 + rho^8,    rho^8=(s²-4)/4.

Set `z=rho Z`, `H=(x^4+s/2)/rho^4`, and near tail infinity set
`u=1/Z`, `A=H/Z^4`. Then `A²=1+u^8`, `x^4+s/2=z^4 A`, and `zu=rho`.
At the8 attaching points, A=±1 and x=eta with eta^4=-1. The derivatives
2A and4eta³ are nonzero. Hence these equations really give thickness1
plumbing coordinates; no arithmetic thickness2 example is being imported.

The graph K2,4 has6 vertices,8 edges and first Betti number3. Its cycle
lattice is the kernel of the oriented incidence matrix. Choosing the3
differences against a fourth tail gives Gram `2(I+J)`, determinant32 and
Smith2,2,8. Eight positive node twists have compact monodromy image rank3.
The scalar homogeneous action on the compact curve is z→zeta^(-1)z. In the
tail chart it acts by Z→zeta^(-1)Z, H→H, u→zeta u, A→-A. It fixes every
tail vertex and swaps the two main vertices and the two edges at every tail.
Thus the graph-cycle representation, and its dual monodromy-image
representation, has character-1. This checks the character geometrically.

Removing the eight punctures does not add rank. They are the distinct
sections Z=0, H=±1, away from the collars. Every affine Picard–Lefschetz
functional factors through compact H1, and those functionals span a space
of dimension3. Thus the affine PL sum has rank at most3 even if individual
affine collar classes have peripheral offsets. Its compact projection has
rank3, giving equality and an isomorphism of images. Equivariance then gives
character4 for the affine image. The argument does not silently quotient
away peripheral terms.

I read Massey's main theorem, Lemma1.2 and proof§1.5, rather than treating its
abstract as proof of a family comparison. Its stated monodromy compatibility
concerns the function-value monodromy. Parameter transport needs an extra
argument. That argument is available here: the homogeneous join map is a
map of families over the punctured s-disk, and the moving-wall construction
in Lemma1.2 can be carried out relative to s on a compact parameter loop.
All transverse binary singularities on that loop are isolated with constant
Milnor number49; choose uniform Milnor data locally along the loop and lifts
of the wall deformation tangent to parameter fibers. The resulting local
comparisons patch by naturality. Equivalently, include the parameter in the
first factor of the vanishing-cycle construction and restrict its resulting
local system to the origin section. This supplies the parameter-natural
ST comparison; an arbitrary fiberwise vector-space isomorphism would not.

Under this comparison, the fourfold Milnor H5 is the tensor of the binary
H1 factors and the two reduced one-variable H0 factors. Only the first binary
factor has parameter monodromy. The character convolution was independently
recomputed recursively: the fixed four-variable tensor has multiplicities
301 at character0 and300 at every other character; the six-variable tensor
has14707 invariant dimensions.

The free homogeneous mu8 quotient is the projective complement. Rational
transfer and the natural Gysin sequence identify its H5 with primitive H4
of the smooth fourfold, twisted by(-1). Taking finite-group invariants is
exact over Q. Consequently the rank of the descended nilpotent is
`3*300=900`. A mistaken trivial image character would give903. This comparison
uses the finite homogeneous action h, while T denotes parameter monodromy.
Since rho has degree8 over the native parameter, T_rho=T^8. The varying
target branch remains inside a smooth simply connected disk about14 and
contributes no extra local parameter monodromy.

Together with the inherited nonunit semisimplicity and generalized unit
dimension6304, this gives900 size2 unit blocks,4504 size1 unit blocks,5404
native unit invariants, and13808 invariants of T^8 on full H4. Graph Smith
2,2,8 is **not** a fourfold Smith form. Rational transfer divides by8, and
no integral or Hodge-marked comparison is supplied. The executable hostile
matrix probes likewise show that a bare vector-space isomorphism need not
intertwine transport, and equal matrix ranks do not determine Hodge markings.

For the cone cancellation, each line action scales both source coordinates
by the same eighth root and fixes `[eta:1:0]` projectively. Scaling both target
binary coordinates preserves C14, since each target monomial has total
degree8. Therefore each actual cone T_eta is individually fixed. For every
fixed a, the eight coefficients cos(pi(a+b-j)/2)/32 sum to0. All four
multiplicity12 cone coefficients cancel as rational cycles, prior to the
further diagonal projector. Proper specialization commutes with these
constant family automorphisms. Both horizontal components must remain;
their interchange under odd line actions does not affect the cone argument.
The degree/support bounds are for this signed singular presentation and
inherit the earlier inverse coefficients. They identify neither the original
complete-intersection cycles nor an unrestricted Chow inverse.

## Callable service and evidence boundaries

`service_review_v1.py` exercises the public CLI with a new pair of integral
cycles whose independently known intersection is6 and with a zero cycle.
Both pass under deck exponents(1,2,2); lattice contents are2/3 and0/3.
Eight hostile requests reject: negative index, boolean coefficient,
noncanonical deck exponent, original134 receiver, fractional coefficient,
duplicate coordinate, duplicate JSON field and nonfinite JSON constant.
The code pins the exact basis digest and reports `native_composable=false`.
This is a separately callable checked-instance service, not native atlas
composition or a period/Hodge service.

Source reads: Frauendiener–Klein1510.09063§7 (actual text pp16–17), Neurohr
thesis§4.6.1–4.6.2 (printed pp82–85), and Massey math/9908101v1 main theorem,
Lemma1.2 and§1.5. Their local PDF/text digests are pinned in the v2 receipt.
Dimca's pinned text was inspected for context but is not needed as a hidden
authority for any new conclusion; the transfer and Gysin argument is written
above. No mirrored corpus was modified and no paper was downloaded.

Estimated substantive effort:9 agent-minutes source-mechanism implementation
and execution (integral CW reconstruction, independent cup checker, quotient
and inertia adapters, changed service tests);10 agent-minutes mathematical
research and primary-proof review;3 agent-minutes reporting and provenance.
The first category is actual implementation, not reading. These categories
are disjoint estimates, not wall-clock precision. All new checkers are
separately callable review tools; no native composable constructor was claimed.

Residuals remain the original markings, full action, full certified periods,
integral fourfold monodromy, horizontal support coincidences, and strict/total
transform/Chow comparisons. Reopen this review after changes to the sphere
paths or branch conventions, basis data, inertia, node thickness, parameter
branch, homogeneous character, target smoothness, coefficient field, or
specialization maps. No unchanged legacy benchmark was promoted by this review.
