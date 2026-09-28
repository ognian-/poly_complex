# Theory301 independent Hodge review

Advisory skeptical reconstruction at baseline
`c065ac3cb28cd67a4290a3fbb00431c21958ef73`;
`automatic_promotions=0`. Reviewed the complete submitted proof, companion,
tests and JSON, the necessary Theory293/300 Betti and CI premises, and the
read-only pinned source theorem and its singular-cycle extension. No atlas,
grammar, benchmark, source mirror or authority record was changed.

Verdict: **accept the stated restricted theorem and actual producer**.
No mathematical repair is required. The new result is a concrete CI/join
compiler for rational middle Hodge classes on complex Fermat octics in
every even dimension. It is not a general Hodge theorem, a deformation
theorem, integral saturation, arithmetic descent, or a numerically calibrated
period/cycle basis. Main-agent adjudication remains separate.

## 1. The unbounded character reduction is complete

I independently reconstructed the two multiplicity equations and the
remaining-coordinate argument. Removing opposite pairs preserves
d1=-d2=-d3 and leaves at most one4. If d=d1 is positive, the residual
multiset contains exactly d copies of1,5,6; if negative, it contains |d|
copies of2,3,7. The residual even length forces its number of4 entries
to be |d| mod2. Thus six-blocks and, exactly when required, one four-block
exhaust the residual. For d=0 nothing remains. No bounded enumeration or
deletion theorem is needed in this proof.

The actual compiler uses ordered seed slots, not an involutive-permutation
assumption. Its positive surface support is(6,1,5,4), and its unit3 support
is(2,3,7,4). The positive six-block is(1,1,6,5,5,6), with the stated unit3
orientation. Queue consumption matches these supports and exhausts every
target coordinate. Selecting an existing seed component is not an
unjustified Galois action on an algebraic cycle.

I ran a separate census that imports none of the submitted implementation:
enumerate multiplicity multisets, test all four literal unit sums, compare
the two difference equations, and weight by multinomial counts. It gives
exactly the submitted primitive rational ranks for N=2,4,...,16:

    7, 175, 5881, 219871, 8710537, 358198369,
    15120204295, 650725327231.

The corresponding pair-free ranks are

    0, 48, 180, 0, 33600, 69300, 0, 24216192.

These checks are bounded corroboration. The preceding residual argument,
not the census, gives all N. Actual orbit cardinalities1,2,4 are preserved.

The all-dimensional multiplicity-one Fermat Betti/residue decomposition
is a necessary geometric input, not a new numerical claim. In addition
to the retained Theory293 argument, I inspected the pinned2026 source
`s02.tex:220–310`, theorem `thmweightedshioda1`: its all-dimensional
statement and proof use the graded Jacobian monomials and diagonal
pullback eigencharacters. Specializing all weights to8 yields exactly the
input used here. The packet does not import that paper's separate free-orbit
rank shortcut or its explicit period normalizations.

## 2. The seed equations define actual integral saturated cycles

The point ideal is plainly prime and saturated. For the new surface curve,
direct multiplication gives sum fi*gi=sum xj^8, using a^4=2. The two
gradients are independent by the submitted argument: x3 nonzero separates
them; at x3=0 both x1,x2 and then x0 are nonzero, forcing a putative
gradient multiplier to vanish and giving a contradiction.

The submitted normal-cone/odd-valuation proof of primeness is correct.
Here is a second useful reconstruction. On the chart x2=1, eliminate
x1=x0²/a. The remaining equation is

    x3^4=(i/2)*(x0^8+2).

At any simple root of x0^8+2 this polynomial is Eisenstein over the
corresponding discrete valuation ring, hence irreducible over C(x0).
The chart is integral. On x2=0 the equations force x0=0 and
x3^4=i*x1^4, only finitely many projective points; there is no additional
one-dimensional component there. The regular-sequence/unmixed property,
together with the smoothness already proved, therefore gives an integral
curve. This independently supports the submitted prime-ideal conclusion,
not just smoothness of an unspecified component.

For the six-block, the base cone over
x0^4+x3^4+i(x1^4+x4^4)=0 is integral and normal: its projective surface
is smooth and irreducible, and the affine cone is a hypersurface regular
in codimension one. The divisors x0=0 and x1=0 are prime because their
projective sections are smooth irreducible plane quartics. At their
generic points the valuation pairs of ax0x3 and ax1x4 are respectively
(1,0) and(0,1). Every nontrivial product of these two square classes
therefore has an odd valuation somewhere, so the classes are independent.
Adjoining both square roots has degree4, and the free monic quotient
embeds in that field. The displayed ideal is genuinely prime.

Both seed quotients are homogeneous complete intersections of the asserted
positive dimensions. Cohen–Macaulay depth excludes irrelevant torsion,
so their defining ideals are saturated. This verifies the exact I(Z)
hypothesis needed below; merely writing equations on a component would
not have been enough.

I independently reconstructed the surface cofactors by polynomial division,
formed the interleaved determinant, and reduced a^4=2. The four orbit
coefficients at units1,3,5,7 are respectively

    -256ia, -256ia^3, 256ia, 256ia^3.

They are all nonzero for every permitted a. This confirms the support
claim without treating its residue polynomial as a rational Betti vector.

## 3. Join integrality and the singular-CI theorem match exactly

The sum of seed ideals in disjoint variables has coordinate ring the
tensor product of their finite-type integral C-algebras. Since C is
algebraically closed, each is geometrically integral; the product is
integral. Flat base change preserves the concatenated regular sequences.
There are N/2 equations in N variables, leaving positive dimension N/2,
and again Cohen–Macaulay depth gives saturation. The affine product of
cones and its projectivization are exactly the reduced projective join,
including zero-block endpoints. These facts establish every ideal
hypothesis for the actual cycle, not just its set of generic points.

I checked the primary source directly in the read-only tar archive:
arXiv1812.03964v5 `intro.tex`, theorem `cycleclass`. It requires smooth
even-dimensional X, an ambient complete-intersection Z with its exact
defining ideal, and F=sum fi*gi. It does NOT require Z smooth.
The paragraph after the next theorem and `s3.tex`, Proposition `cont`
and the ensuing proof explicitly reduce to smooth Z by continuity in
(fi,gi). The packet is therefore entitled to apply the stated CI formula
to its generally singular joins. The tested point/curve cone, whose
Jacobian has rank1 instead of3 at its vertex, is a genuine hostile to
the stronger and false smooth-join premise.

The all-plus Fermat ambient remains smooth. Block-diagonal Jacobians give
the product of seed determinants, with the addressed permutation sign.
Since coordinates are disjoint, the targeted monomial has a unique
factorwise contribution; none of its exponents reaches the Jacobian
ideal threshold7. Its nonzero coefficient survives and the source theorem
therefore supplies an actual nonzero cycle component. This is a direct
CI proof of forward composition; no generic join normalization is needed.

The exclusion of the2026 deletion converse is mathematically substantive.
A pure character alpha not equal to -alpha has zero self-pairing by
diagonal invariance. The source division by the self-intersection of that
pure-character class is therefore unsupported. Nothing in the reviewed
argument uses it or turns that source defect into a theorem of impossibility.

## 4. Rational orbit generation, not numerical period calibration

Each constructed CI has an actual rational Betti fundamental class even
though its equations use algebraic complex constants. The projector p_O
is a rational sum of diagonal graphs, because coefficient Galois action
permutes the distinct orbit characters. It is thus an actual signed
rational correspondence, not a formal projection of a de Rham polynomial.

After projection, one nonzero character component forces all components
in its coefficient-Galois orbit to be nonzero. A multiplicity-one rational
orbit representation is simple; equivalently, the diagonal character
matrix has independent rows after scalar extension. Consequently the
Q[G]-span of this actual projected cycle is the entire orbit block.
This is sufficient to represent every rational class there by a finite
rational combination of actual translated cycles. No division by4 for
short orbits, effectivity claim, integral lattice claim, or arithmetic
Q-descent is hidden in this argument.

The recipe need not know the numerical coordinates of an arbitrary
specified Betti class in that spanning family to prove rational generation.
The public compiler correctly distinguishes construction of the family
from solving that calibrated comparison. Adding the ambient linear
section finishes positive-dimensional middle cohomology; at N=2 the
eight points supply the result directly.

## 5. Validation and unchanged debt

The submitted nine tests were rerun successfully in5.174s with the audited
absolute Python/launcher and PYTHONDONTWRITEBYTECODE=1. The separate
determinant/census reconstruction imported no submitted implementation and
passed. The JSON freezes exact results and reviewed file/source digests.
No finite computation here proves the inherited Betti comparison or the
primary CI theorem; those remain explicit source/theorem inputs.

No mandatory repair or new unpaid premise was found. Unchanged are the
generic-family Hodge obligations, integral half-cosets and saturation,
absolute period calibration, general Hodge, arithmetic descent, effective
cycle representatives, and unrelated benchmark hard gates. The productive
successor is deformation of these literal CI producers on specified Hodge
loci, with receiver-local persistence checks, not automatic transport off
the Fermat fibre.
