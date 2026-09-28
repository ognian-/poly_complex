# Theory298 — a torus ring and a continuous piecewise-smooth receiver

Advisory construction at campaign baseline `27a479523`. Preserve the ordered
local maps, shifted signs, and transferred rational operations of
Theories296--297. `automatic_promotions=0`. This supplies a named continuous
real differential-form receiver after an explicit scalar extension; it does
not identify a native ideal, a p-adic topology, or a solid category with it.

## 1. Another finite ordered complex with a nontrivial ring

Let K be the 3-by-3 periodic square-grid torus, dividing each square along
its southwest-to-northeast diagonal. Vertices are `(i,j)` modulo 3, numbered
`i+3j` and ordered by that number. The two geometric triangles in each cell
are `(i,j),(i+1,j),(i+1,j+1)` and `(i,j),(i+1,j+1),(i,j+1)`; reorder them
increasingly and record the permutation sign in the fundamental cycle z.
This is an honest simplicial complex with 9 vertices, 27 edges, 18 triangles.
Its differential ranks are 8 and 17, giving Betti numbers (1,2,1).

On an increasing edge v->w define alpha and beta to be one third of the
periodic displacements in the first and second grid coordinates, choosing
the representative in {-1,0,1}. Their coboundaries vanish on every actual
triangle. Exact global calculations give

    <alpha cup_AW beta,z>=1, <beta cup_AW alpha,z>=-1,
    <alpha cup_AW alpha,z>=0,
    <I(W alpha wedge W beta),z>=1.                      (1)

Thus the new receiver tests a nonzero product of two degree-one classes,
not just the top class of another sphere. The equality in (1) retains the
shifted convention: the unshifted product of degree-one inputs is minus
the stored b2.

For the literal global simplex indicators on triangle 014, the inherited
higher gauge has

    f3(e01,e01,e014)=(25/72)e014.                        (2)

The geometric L3 on `(e0,e01,e14)` is a nonzero compatible polynomial-form
tuple. All directed higher-map, inverse and polynomial-form lift residuals
are checked facetwise on the displayed packet. Common-face restrictions
are literally glued, not ignored. An h-jet containing the arity-three word
in (2) has exact inverse and truncation compatibility at precision five.
The inherited all-arity theorem and face-natural argument supply the
unbounded identities; these finite calculations do not supply that quantifier.

## 2. The specified continuous receiver and its contraction

Extend coefficients from Q to R BEFORE completing. Define
`Omega_pw^infinity(K;R)` to be tuples of real differential forms smooth up
to the corners of each closed standard triangle, whose pullbacks agree on
every common face. Equip the finite product of facet form spaces with the
usual C-infinity seminorms (suprema of every derivative on each compact
simplex), and the compatible tuples with the closed subspace topology.
This is a concrete Frechet differential graded algebra. Wedge and d are
continuous. It is not the algebra of globally smooth forms for a chosen
smooth atlas across the edges; face-compatible piecewise smooth is the
precise receiver meant here.

The polynomial inclusion

    i:A_PL(K;R) -> Omega_pw^infinity(K;R)                 (3)

is a strict DGA map. Give its source the induced smooth topology. The
operators W, I, and H extend to this receiver by their SAME formulas:
Whitney forms, integration on oriented faces, and the finite sum of radial
vertex homotopies. The radial map is affine on a compact parameter interval;
integration after its pullback is continuous for every derivative seminorm.
Multiplication by a fixed Whitney polynomial and the finite normalizing
compositions used in higher simplex dimensions are continuous too. Face
restriction and integration are continuous. Hence all these operators are
continuous on each facet.

Here is a direct justification that their identities still hold; no theorem
about solid or analytic completion is imported. Polynomial coefficients are
dense in the C-infinity topology on a closed simplex. To see this, extend a
smooth-up-to-corners coefficient to a neighborhood and then a surrounding
box. Tensor Bernstein approximants converge with every fixed finite number
of derivatives; the derivative formulas are finite differences converging
uniformly to the corresponding derivatives. A diagonal subsequence converges
in every derivative seminorm, and restricts to polynomial approximants on
the simplex. Apply this coefficientwise to forms. The polynomial identities
are equalities of continuous operators, hence extend to every smooth form.
This density is used LOCALLY, so it does not require a separate approximation
theorem preserving global face compatibility.

In particular face naturality extends by the same argument. Thus W,I,H
preserve compatible tuples and satisfy, globally and continuously,

    IW=1, dH+Hd=1-WI, IH=HW=H^2=0, H(1)=0.              (4)

The chain homotopy inverse of (3) is the explicit map `r=W I` from smooth
forms to polynomial forms. Both `ir` and `ri` are homotopic to the identity
by the indicated H on their respective spaces. The image of r is the
finite-dimensional Whitney space, so r is continuous into the polynomial
subspace topology. Therefore (3) is a CONTINUOUS chain homotopy equivalence,
not merely an abstract equality of cohomology dimensions. It is not a DGA
isomorphism, and r is not multiplicative.

The receiver is genuinely larger: on one facet the function
`exp(-1/(lambda0 lambda1 lambda2))` in its interior, extended by zero on
its boundary and on the other facets, is smooth and compatible but not
polynomial. A global ordinary smooth-manifold de Rham comparison is not
needed for (3)--(4) and is not asserted.

The SAME transfer recursion using this continuous contraction produces
continuous finite-arity multilinear maps into smooth forms. On cochain
inputs they equal the old polynomial L_n, since W, wedge and H preserve
polynomials. Thus the old real-scalar-extended A-infinity receiver is the
restriction of this named continuous construction, with unchanged higher
coefficients and no new gauge. Its linear term is a chain homotopy
equivalence by (4).

## 3. Restricted h-completion, with the two topologies stated explicitly

For a cochain or form space V write `B_alg(V)=direct_sum_n (sV)^tensor n`.
Every coefficient is still a finite sum of finite tensors. In the smooth
case give each ALGEBRAIC tensor power its projective locally convex tensor
topology and the bar module the locally convex direct-sum topology; no
analytic tensor completion or infinite word product is inserted.

The restricted coefficient completion is, as a set and module,

    B_alg(V)[[h]]=product_(j>=0) h^j B_alg(V)
                =lim_N B_alg(V)[h]/h^N.                 (5)

For real cochains and smooth forms give each finite jet its product locally
convex topology and (5) its inverse-limit/product topology. This is the
MIXED smooth/coefficient topology: it records ordinary smooth convergence
inside each coefficient as well as convergence of finite jets. It is not
the stricter pure h-adic topology with DISCRETE coefficient quotients.
The original rational source of Theory297 has those discrete coefficients;
its inclusion into (5), via Q->R and polynomial forms, is continuous because
each coefficient map from a discrete space is continuous. Scalar extension
after completion is not identified with completion after scalar extension.

For each input word the bar maps F,G,L,J and bar differentials have only
finitely many output lengths and finitely many continuous multilinear
operations. They are therefore continuous on every direct-sum bar module,
and coefficientwise continuous on (5). The maps preserve h^N; the same
coefficientwise argument proves all identities, including

    G_hat F_hat=F_hat G_hat=1, J_hat F_hat=L_hat.          (6)

Deconcatenation lands in the h-completed tensor target, with finite sums in
each coefficient; it is not a word-product coproduct. At arity one, the
operators (3)--(4) extend coefficientwise, giving an actual continuous
chain homotopy equivalence between the real polynomial and piecewise-smooth
coefficient series. No assertion about a quasi-isomorphism of unrestricted
infinite-word bar products is needed or made.

Evaluation at h=1 remains impossible as a continuous extension into any
Hausdorff receiver keeping a fixed nonzero form nonzero: h^N times that
form tends to zero in (5), while its proposed evaluation is constant.
Likewise no analytic summability of arbitrary coefficients is asserted.

## 4. Scope, authority, and residuals

The torus complex, its oriented fundamental cycle, ring periods, literal
higher data and finite jets have exact companions. The smooth extension
has the separate written continuity/density/contraction proof above; no
finite polynomial test is mislabeled an analytic proof. The construction
works for any finite ordered complex under the inherited local contraction
premises, while the torus is the fully supplied new instance.

The native coefficient fields L,T,H have NOT been continuously embedded
in this real receiver. Its central h is unrelated to the native ideal I.
No solid tensor-limit interchange, perfectoid descent, integral Work2
product comparison, permutation-natural gauge, or h=1 specialization follows.
Reopen for changed vertex order, coefficient ring, local contraction,
transfer conventions, tensor support, or either of the explicitly separated
completion topologies.
