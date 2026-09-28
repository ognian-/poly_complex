# Theory312 independent geometric and integral-composition review

Fresh skeptical review of the two named proofs and their producer scripts.
Advisory only; automatic_promotions = 0. No atlas, grammar, source proofs or
producer files were changed. Exact input pins and checks are in the JSON
companion. Verdict: **accepted at the displayed scopes**, with the raw
adapter domain and source/receiver boundaries retained.

## Native graph square

I reconstructed the four codimension-one faces of
Q=(x,y,f(x),g(y)) directly, with f=(x−a)/(x−b),
g=(y−c)/(y−d), a≠b and c≠d. A Möbius graph is closed after restriction
to the open cube; the x=∞ or y=∞ point has cube coordinate1 and is absent,
while the simple zero/pole faces remain. The graph square has dimension2
inside dimension4 and codimension2. Its single faces are curves of the
required codimension; its double faces are the four distinct transverse
points with multiplicity1. No same-cube coordinate is simultaneously set
to0 and∞.

With d=∂1^0−∂1^∞−∂2^0+∂2^∞, the first pair is
(V_a−V_b)·W_g and the second is −W_f·(H_c−H_d). The second boundary of
the first term is +(a,c)−(a,d)−(b,c)+(b,d); the second term has its negative.
The graph restricted to H_c similarly proves d(W_f·H_c)=(a,c)−(b,c).
Thus the claimed chain relation is geometric, integral and signed, not
inferred from homological equality. Fibre normal bundles are trivial, so
the cohomological intersection table has zero diagonal and off-diagonal1.
Its use does not pretend that unmoved fibre self-intersection is proper.

## Both-factor shared-boundary obstruction

A nonzero boundary coefficient at p forces a component of each collected
chain to meet a face at p. In affine cube coordinates p corresponds to
lambda∉{0,1}. The product point has two entries lambda and two entries
in{0,1}. Replacing the lambda entries by0 or1 gives comparable Boolean
vertices v_lo≤v_hi. Their affine line contains the point as
v_lo+lambda(v_hi−v_lo); this is valid for arbitrary complex lambda, not
only real lambda between0 and1. The two vertices extend to a maximal
Boolean chain and hence span a genuine face of an affine staircase simplex.

The product component has codimension2, while that face has dimension1,
so any intersection violates admissibility. Over C each integral factor
is geometrically integral; its product is integral. Projection recovers
both factors, proving distinct component pairs remain distinct. Since the
coefficients are nonzero integers, their products are nonzero. An affine
isomorphism for each full staircase simplex preserves distinct components.
This rules out cancellation inside each termwise pullback.

The indispensable scope is the **inherited termwise raw full-staircase
domain**. A hypothetical altered sum-first/regularized comparison is a
different receiver and is not excluded by this proof. Nor does the result
exclude moving the boundary with an actual higher correction. Requiring
disjoint boundary supports merely removes this particular forced edge; it
is not a sufficiency theorem for all faces.

The producer checks lambda=1/2 and16 support-pattern types. Independently I
used a symbolic marker for lambda and enumerated all24 maximal Boolean
chains: every one of the16 endpoint patterns belongs to at least two
maximal chains (eight patterns belong to2 and eight to4). The dimension,
integrality and noncancellation steps are mathematical arguments, not
claims that this finite enumeration proves arbitrary cycle admissibility.

## Nested integral lattice

The general exact sequence N/M→Lambda/M→Lambda/N is the elementary
subgroup/quotient sequence. Orthogonality and rationality give full-rank
intersection lattices and finite quotients. If every dP_i(Lambda) lies in
Lambda, it lies in L_i; summing yields dLambda⊂M. Conversely dLambda⊂M
has its unique orthogonal components in the L_i. Thus the least common
projector denominator equals exp(Lambda/M), with the lattice/carrier
retained.

For an integral overlattice N of M, its image A in M*/M is bilinear
isotropic. Pulling back the annihilator of H/A in A-perp/A is exactly
H-perp, giving the same quotient H-perp/H and the same Q/Z pairing.
This proves the displayed staged discriminant law without adding an even
quadratic refinement. Positive definiteness is stronger than needed for
that group identity but is satisfied by this client.

Independent rational Gaussian elimination on F,N and integer minors of G
give F^tGF=8I, positive leading minors8,16,32, and primitive column axes.
F^-1e3=(1/4,−1/4,1/2), so the order of e3 mod M is4. Since detF=4,
this is all of H. Both successive indices are2. The first projection onto
U+V has denominator2; the U-projection on the intermediate N also has
denominator2. On Lambda the three projector denominators are4,4,2.
Hence the nonsplit extension is genuine, not a misleading count.

I independently enumerated the entire512-element group (Z/8)^3, the
literal subgroups H=< (2,6,4) > and A=< (4,4,0) >, and their annihilators.
The two reductions were compared as complete sets of cosets, not just
minimal representatives or orders. They agree, and all representatives
of every final coset pair give the same mod8 pairing. The sizes are
512→128→32, with annihilator sizes256 and128. Gcds of all minors give
Smith factors D(N)=(4,4,8) and D(Lambda)=(1,4,8), an additional check.

## Execution and remaining boundary

Both current producer certificate functions passed, called by import
without their output-writing main blocks. The independent check used
Fraction Gaussian elimination, explicit group sets and integer-minor
Smith formulas rather than the producers' SymPy inverse and canonical
representative quotient implementation. No dedicated Theory312 test file
was present in the inspected apoly listing at this review point; this is
not a claim about later campaign tests or all service/API guards.

A first attempt under the repository's glibc wrapper completed the
mathematical assertions but failed when hashing relative paths, because
the wrapper starts at /. A rerun with an explicit repository working
directory completed successfully. The default system Python also lacks
SymPy; this is an environment fact, not a mathematical failure.

No correction to the pinned mathematics is required. Preserve the explicit
termwise-domain qualification, rational/complex field guards, integral
embedding data and bilinear-not-quadratic scope. No universal Chow moving
comparison, native metric coupling, lattice saturation or broad benchmark
discharge is certified by this review.

