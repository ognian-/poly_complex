# Theory303 geometry — projective native cycle components and their Chow relation

Advisory receiver-local proof for main-agent integration. Baseline
`c2a62969e80ec531fc2897dcd5c573d96896f46e`; automatic_promotions=0.

**Outcome.** The Theory302 skew chart compactifies natively. For a Theory301
joined octic CI with k quartic equations, the maximal-isotropic Grassmannian
OG(k,2k) maps isomorphically onto an open-and-closed subscheme of the fixed
Fermat hypersurface's Hilbert scheme. For k>=1 its two connected components
are two entire smooth projective Hilbert components. Their dimensions are
binom(k,2); k=2 gives two P1 components and k=3 two P3 components. For k=0
the construction is a single isolated Hilbert point.

Every represented scheme is a saturated ambient CI of the original
multidegree; the universal family is flat. This does **not** say that every
cycle is smooth, irreducible, or reduced. The components classify this
open-and-closed Hilbert locus, not every component for the same Hilbert
polynomial. Within either component all fundamental cycles are rationally
equivalent, including their scheme multiplicities. Across the two components,

    [Z_plus] + [Z_minus] = (deg Z / 4) h^m  in CH^m(X),        (1)

where dim X=2m, m=c-1. In particular their primitive cohomology classes are
opposite. This is an actual Chow relation, not a numeric Gram observation.
All these assertions concern the same smooth fixed Fermat octic, not an
arbitrary ambient deformation or general Hodge conjecture.

## 1. The parameter space retains the actual polynomial ideal

Use the native Theory301/302 data over C:

    S=C[x0,...,x_(2c-1)], I=(f1,...,fc), d_i in {1,2,4},
    F=sum_i f_i*g_i, deg(g_i)=8-d_i, X={F=0} smooth.

The full tuple (f,g) is a homogeneous system of parameters, hence a regular
sequence in every ordering: a common projective zero would annihilate both
F and dF, contradicting smoothness of X. Let J_low be the ideal generated
by the f_i with d_i<4. In (S/J_low)_4 the k quartic f_i and the k quartic g_i
are linearly independent. Otherwise their constant linear relation could
replace one parameter by a combination of the others, contradicting the
height of the full parameter ideal. Let V be their actual 2k-dimensional
span, with split nondegenerate form having paired bases (f_i,g_i).

For a maximal isotropic subspace W of V, define

    I_W = J_low + (W).                                       (2)

This is intrinsic: changing lifts of W modulo J_low does not change I_W.
Choose representatives of W and a paired isotropic complement. The induced
orthogonal linear change of the quartic factor/cofactor tuple preserves
sum_(quartic) f_i*g_i exactly. Lower factors/cofactors stay fixed. Hence we
obtain a new full tuple (f_W,g_W) with

    F=sum f_W*g_W,   (f_W,g_W)=(f,g) as full ideals.          (3)

The changed tuple is still a full regular sequence. Its c initial factors
form a CI of the original multidegree. For c>=2 its quotient is CM of depth
c>=2, so its homogeneous ideal is saturated. The c=1 native seed is the
separately handled reduced point with k=0. No nonexistent quartic point
endpoint is imported from the higher-dimensional argument.

Over OG the tautological rank-k subbundle supplies W. Paired complementary
frames exist on the usual skew affine charts. Formula (2) agrees on
overlaps, so it defines a global projective family inside X times OG. Every
fiber has the same exact Koszul resolution/Hilbert function. In each graded
degree the relative Koszul complex has constant fiber ranks; its kernels,
images and quotient are locally free. Thus the family is flat. We have a
genuine morphism Phi:OG(k,2k)->Hilb(X), not merely a map of parameter points.

## 2. Why no additional Hilbert directions or hidden boundary schemes occur

At every W, the Theory302 full tangent computation applies to the changed
tuple. It identifies the tangent with the degree-eight Koszul relations of
the regular sequence g_W modulo f_W. Since all d_i<=4, precisely the
constant quartic-pair syzygies survive:

    T_[Z_W] Hilb(X) = Lambda^2 W^*,  dimension binom(k,2).   (4)

The tangent of OG is the same skew space; the family differential is the
explicit factor replacement f_W -> f_W+A*g_W. It is an isomorphism.

If two geometric points give the same projective scheme, their saturated
ideals agree. Degree four modulo J_low recovers W itself: the only degree
four generators beyond J_low are the constant linear combinations of W.
Thus Phi is geometrically injective, over all algebraically closed
extensions. In particular it is quasi-finite. Its source is smooth of
dimension binom(k,2), so the local dimension of its image at a point is that
number. The Hilbert local ring has at least that dimension and, by (4),
embedding dimension exactly that number. It is therefore regular. Over C,
the target is smooth locally at each image point and the differential
isomorphism makes Phi etale there.

An etale geometrically injective morphism is universally injective and an
open immersion. The source OG is projective and Hilb(X) is separated, so Phi
is also proper; its image is closed. Consequently Phi is an isomorphism
onto an open-and-closed subscheme. The two OG components are connected, so
each is an entire Hilbert connected component (hence also an irreducible
component). This argument includes all embedded deformations at the boundary,
not just deformations preserving the chosen equations by fiat.

For orientation of the standard linear-algebra input, the two components
are distinguished by parity of codimension of intersections of maximal
isotropics. The low-dimensional identifications OG+(2,4)=P1 and
OG+(3,6)=P3 are classical. These facts and the parity convention are stated
in Penkov--Tsanov, *Linear embeddings of Grassmannians and
ind-Grassmannians*, section1.1, pp2--3
([primary author PDF](https://math.constructor.university/penkov/papers/Embed-in-spinor.pdf)).
Only these ordinary orthogonal-Grassmannian facts are imported; the Hilbert
and Chow conclusions above are the explicit receiver-local arguments here.

## 3. Rational equivalence within one component

Every W has a skew affine chart U_W isomorphic to A^binom(k,2). It has the
native polynomial families of Theory302, so any two points in U_W give
rationally equivalent cycles: use the affine line and close the actual flat
cycle family in X times P1. The rational parameter function has its zero and
pole at the prescribed fibers and no contribution at infinity.

Each component of OG is irreducible. Any two such nonempty open charts in
the same component intersect. Given W and W', choose a point in their chart
intersection and apply the preceding line argument twice. This proves
componentwise rational equivalence without supposing the cycles smooth or
forgetting multiplicities. It also avoids inferring rational equivalence
merely from connectedness of a Hilbert scheme, which would only give
algebraic equivalence in general.

## 4. The opposite-component relation is a native factorization divisor

Assume k>=1 and choose a quartic address r. Swapping f_r with g_r and keeping
the remaining factors gives a maximal isotropic plane W_minus whose
intersection with W_plus has codimension one. It belongs to the other OG
component. Put Y=V(f_i:i!=r) inside projective space. Its coordinate ring is
a CM complete intersection; both f_r and g_r, and hence their product, are
nonzerodivisors there by the full regular sequence. On Y,

    F|_Y = f_r*g_r.

The fundamental Cartier-divisor cycle of a product is the sum of the
divisor cycles of its factors. Thus, with scheme multiplicities retained,

    [X intersect Y] = [V(f_1,...,f_c)]
                     + [V(f_i:i!=r; g_r)]                 (5)

as cycles on X. The left side is the complete-intersection class obtained
by the c-1 remaining hypersurface sections of X. Their product of degrees
is prod_i(d_i)/4. It equals (deg Z/4) h^(c-1) in CH^(c-1)(X).
Combining this with the componentwise equivalence proves (1) for arbitrary
members of the two components, not just the chosen swapped pair. The
degree check is exact: 8*(deg Z/4)=2 deg Z, matching both cycles on the left.

In rational Chow, [Z_plus]-(deg Z/8)h^m and
[Z_minus]-(deg Z/8)h^m are opposite. The integral relation (1) is stronger
than that rational primitive statement, but does not establish any integral
Hodge-surjectivity or integral saturation result. For a fixed nontrivial
diagonal character-orbit projector, the ambient hyperplane term vanishes;
the corresponding projected cycle classes are opposite as well, provided
the graph-projector operation is itself supplied and correctly normalized.

## 5. A literal P1 boundary, with both factor and cofactor charts

Join two native surface4 or six6 blocks. Let their quartic pairs be
(p1,h1),(p2,h2); leave all lower-degree factors and cofactors fixed. On
[s:t] in P1 use the rank-two subspace

    span(s*p1+t*h2, s*p2-t*h1).                             (6)

The two rows remain independent at every projective parameter. In the
finite chart s!=0, u=t/s, exact factors and cofactors are

    f=(p1+u*h2, p2-u*h1),          g=(h1,h2).               (7)

In the reciprocal chart t!=0, v=s/t, use

    f=(v*p1+h2, v*p2-h1),          g=(p2,-p1).              (8)

Both satisfy f1*g1+f2*g2=p1*h1+p2*h2. At infinity v=0 the
actual quartic ideal is (h2,-h1), not zero equations and not a formal extra
cell. On overlap the f rows of (8) are v times those of (7), so the ideals
agree; the cofactors change too. Retaining the old cofactors in (8) is an
exact hostile control and fails containment.

For the other P1 component, first swap p1 and h1 and apply the same formulas.
This is not a path within the first component. The within-component infinity
swap exchanges both quartic addresses, while the between-component move
exchanges exactly one. The parity difference is explicit.

`two_block_projective_cycle(kinds, chart, parameter, component)` in
`apoly/theory303_geometry.py` returns these actual homogeneous equations.
The bounded constructor accepts exactly two named surface4/six6 blocks and
an exact rational chart coordinate; `reciprocal,0` is infinity. Coefficients
are retained in Q(i,a) embedded in C with a^4=2 and i^2=-1. It does not
pretend that the cycles or equations descend to Q. No eta is needed for
these two block types; a later constructor with point2 blocks must restore
its eta^8=-1 coefficient guard.

## 6. Exact checks, limits and new frontier

Eight tests check all block pairs, both components and charts, several exact
parameter values, symbolic isotropy, full-tuple invertibility, chart overlap,
literal boundary factors, Chow degree compatibility and strict malformed
input/coefficient guards. The frozen JSON contains 24 fully written equation
packets, six at infinity. An initial development test compared factored and
expanded SymPy expressions syntactically and failed; it was corrected to
check exact polynomial differences. No geometric claim depended on that
representation mismatch, and the final checks all use algebraic equality.

This is new native geometry for the framework: the affine response directions
of Theory302 are now integrated through their projective boundary; the
factor/cofactor involution distinguishes global Hilbert components while
supplying an exact ambient-cycle correction. Fold, Work2 and relative ranks
can retain both the same-class motion and the opposite-class residual rather
than identifying their different meanings of equivalence.

The strongest successors are to determine singular/reducible fiber strata
inside these already proved smooth Hilbert components, make the graph
projectors act on the universal family, and compare intersections of
components arising from different lower-degree data. The last is not
automatically possible: each present image is open and closed, so equal
Hilbert components must coincide rather than meet along a boundary.
Any proposed further gluing must respect that native separation. Arbitrary
non-Fermat persistence, normal functions, integral saturation, general Hodge,
and all other Hilbert components remain outside this result.
