# Theory302 independent Hodge review

Advisory skeptical review at campaign baseline
`94f9a7e84d457e9683410ca150048c79d39b0bdc`;
`automatic_promotions=0`. Reviewed the complete proof, literal constructor,
receipt and tests, with the necessary Theory301 native-CI premises and the
Theory295 historical boundary. Main-agent adjudication remains separate.

Verdict: **accept the stated native fixed-Fermat construction after the
implemented scalar-domain guard repair**. It supplies an actual affine open
Hilbert chart and rationally equivalent moving cycle representatives. It
does not add Hodge cohomology classes, prove non-Fermat persistence, or
identify the complete Hilbert component.

## 1. Regularity and the whole tangent space

The proof correctly uses smoothness of the ambient F=0 to show that all
2c forms (f,g) have no common projective zero. In the polynomial ring on
2c variables this gives a homogeneous system of parameters and hence a
regular sequence in any order. The individual f define the actual CI, and
g are a regular sequence on its quotient R. Singularity of the cycle does
not invalidate these facts.

For c>=2, depth R=c kills the first two irrelevant local-cohomology groups,
so the sections used in the normal map are the actual graded pieces R_d.
The N=2 point endpoint is separately handled; no unjustified depth-two
claim is made there. On Z the g do not vanish simultaneously, so the
conormal sequence is locally split at its hypersurface term and identifies
the Hilbert tangent with the indicated kernel. Global surjectivity of the
normal map is neither needed nor falsely assumed.

The degree-eight Koszul calculation is exact. Second Koszul terms have
coefficient degree d_i+d_j-8, which is zero only for a pair of quartics
and negative otherwise. Third terms have coefficient degree at most -4.
Thus each quartic pair supplies one independent direction and no others
are missed. This is a full normal-space calculation, not merely a tangent
lower bound or a Hodge-locus computation.

I independently reconstructed Hilbert coefficients by subset
inclusion-exclusion, importing none of the submitted implementation. For
seven multidegrees, the (domain,target,Artinian,rank,kernel) tuples are:

    (1):                  (1,1,0,1,0)
    (2,4):                (33,56,23,33,0)
    (2,2,4):              (122,404,282,122,0)
    (2,4,2,4):            (582,2816,2235,581,1)
    (1,2,4,2,2,4):        (1808,21060,19253,1807,1)
    (2,2,4,2,2,4,2,2,4): (15903,547344,531444,15900,3)
    (4,4,4,4,4,4,4,4):   (30944,459334,428418,30916,28).

The fourth row is the genuinely new joined example; the third is the
Theory295 rigid fixed-X boundary, not a new discovery.

## 2. Every parameter is native, and the chart is genuinely open

The block triangular change (f,g) -> (f+A g,g) is invertible and preserves
the full ideal. Skewness preserves F exactly. Therefore every parameter,
not merely generic or sufficiently small ones, still gives a regular
sequence with the original multidegree. Saturation follows from the stated
depth argument. Flatness follows degreewise from the finite relative
Koszul complexes: exact fibers and constant Hilbert functions give
constant-rank matrices and locally free degree pieces over the reduced
affine parameter space. The proof does not equate constant dimension
alone with flatness without this structural argument.

The geometric-point injectivity argument is valid over algebraically
closed extensions: equality of saturated ideals would give a constant
linear relation among the quartic g in R, forbidden by degree-four Koszul
exactness. The family is finite type and quasi-finite. Its image has the
parameter dimension at each point, whereas the full Hilbert tangent has
that same dimension, so the Hilbert local rings there are regular. Over
C this is smoothness; the derivative isomorphism gives an étale morphism.
An étale geometrically injective morphism is an open immersion. Thus the
claim is not merely a formal or infinitesimal chart.

I independently wrote the two surface-block equations from the native
seed formulas, changed the quartic factors by +t*g_2 and -t*g_1, and
reduced only a^4=2. The containment residual is exactly zero. Subtracting
the retained cofactor combinations recovers the original generators.
The differentiated family gives the advertised Koszul pair, while replacing
the negative sign by a positive sign gives exactly 2t*g_1*g_2. This
reconstruction imported no submitted constructor.

## 3. Chow equality retains actual cycles and multiplicities

The affine line between two parameter points pulls back a projective flat
CI family inside X times the line. Its fundamental cycle has no vertical
components over finite parameters. Taking the cycle closure over P1 and
the divisor of t/(t-1) gives precisely the two fundamental fibers, with
their scheme multiplicities; there is no contribution at infinity.
Proper pushforward therefore gives rational equivalence on X. This
works even when some fibers are reducible or nonreduced. It proves an
actual change of representative, stronger than matching a cohomological
observer, but explicitly not creation of new classes.

The supplied singular-join control is important: smoothness of the Hilbert
chart is not smoothness of its represented cycles. The inherited Hodge
and ambient-deformation benchmark debts are unchanged. The proposed
orthogonal-Grassmannian completion is a new research frontier, not an
already established compactification in this packet.

## 4. Implemented review repair and validation

The initial scalar checker accepted SymPy nonfinite atoms or expressions
such as 1/t, although its output made an all-parameter claim. I requested
a correction. The final code rejects nonfinite constants and nonpolynomial
symbolic scalar entries; it permits polynomials with finite exact complex
coefficients. Tests now reject oo, -oo, zoo, nan, 1/t, exp(t), and oo*t,
and retain the positive polynomial t^2+1. Public rational-parameter uses
are unaffected. This was a constructor-domain repair, not a mathematical
counterexample to the all-A theorem. No remaining mandatory repair was
identified.

All nine final submitted tests passed independently in0.226s using the
audited Python/launcher and PYTHONDONTWRITEBYTECODE=1. The separate
inclusion-exclusion and equation checks above also passed. The companion
JSON pins the final reviewed files. These checks support, but do not
replace, the written Hilbert-scheme and Chow arguments; no Lean geometric
formalization or automatic atlas promotion is claimed.
