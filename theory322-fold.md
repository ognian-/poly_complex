# Theory322 — actual relative cone gauges with retained costar flux

Conditioned Work2 construction, after the strict blind geometry packet was
frozen at SHA-256
`ac9352395ffe3285a36f2d6f6dc5fd726d5694fcd900f1bf13bb935649d1d3bc`.
Baseline: `389daa08aa5c30bf68e25a483e85b8fb6d722684` (Theory321).
Authority is proposed receiver-local written mathematics with exact finite
companions until main integration. `automatic_promotions = 0`.

## 1. Result: repair the gauge data, not the nonzero relative class

The old holomorphic gauges have a genuine relative-cone lift on the same
actual disk. Their missing support is recorded by an explicit boundary
function. Tensoring these lifts supplies actual forms on all geometric
corners, a signed Cech total complex, rational integration cochains on the
old product cells, and an actual integration/AW comparison homotopy that
respects every named corner. All eight old bulk disk/link periods survive.

There are two different relative pairs, and conflating them would create
a false theorem. On the off-face `F=[0,1,3]`, the repaired gauge is a cone
primitive of `(T,0)`. On the full costar `U`, its differential is instead
`(T,eta|U)`. The second component has unit link period and cannot be removed
by a boundary function. The genuine relative Thom class `(T,0)` remains
nonzero. We retain it and that flux separately, enlarging the eight-entry
correction cube to an explicit 27-entry differential module when necessary.

The cone has a declared boundary-depth-shifted type filtration. It is not
the old unshifted Hodge filtration: each boundary depth may lower ambient
type by one. Gauge and two-gauge homotopies still lose one and two filtered
degrees. No rational filtered inverse, mixed Hodge complex, DB comparison,
strictly supported gauge, or native categorical-Kahler arrow follows.

## 2. The actual real pairs and their factor cones

Use exactly the five complex points, oriented disk chain `P`, smooth
compact edge-tube form `eta`, and `T=d eta` from Theory321. Let

    F=[0,1,3],  V=P-F,  L=boundary(V).

The real subcomplex `U` consists of all disk simplices not containing
vertex4. It contains the filled triangle F and the edges `[0,2]` and
`[1,2]`; in particular it contains the entire link L. The old form eta
vanishes on a neighborhood of F, **not** on all U. Restriction gives

    alpha_F=eta|F=0,  alpha_U=eta|U,
    T|F=T|U=0,  d alpha_U=0,  integral_L alpha_U=1.       (1)

The restriction of T to lower-dimensional simplices is zero by degree;
its restriction to the two-dimensional face F is zero by support.
These are actual pullbacks of ambient smooth forms to real simplices.
Forms on a subcomplex mean compatible ambient restrictions modulo forms
whose pullback to every simplex is zero. Neither F nor U is asserted to
be a complex subvariety. Their restrictions inherit an ambient type
filtration, but not a direct Hodge decomposition on a complex manifold.

For either `B=F,U`, write `r` for restriction and define

    M_B^n = Omega^n(D) direct-sum Omega^(n-1)(B),
    D(a,b)=(d a, r a-d b).                            (2)

Here D denotes the disk neighborhood in the first argument of Omega;
the capital D on the left is the cone differential. Restriction commutes
with d, so the square of (2) is zero. The identical construction on the
literal rational cellular cochains is `M_B,Q`, with simplicial coboundary
in place of d. These are complexes and an integration comparison, not an
assertion that the smooth cone already has a canonical rational structure.

For the actual holomorphic interpolation polynomial `phi_g` of any
permitted positive rational weighted gauge, with `phi_0=0`, set

    E_g=(eta-d phi_g, -r phi_g),
    Z=(T,0),    R_B=(0,alpha_B),    K_B=Z+R_B.        (3)

Then ordinary differentiation and restriction prove

    D E_g=K_B,   D Z=D R_B=0,
    E_b-E_a = D H_ab,  H_ab=(phi_a-phi_b,0).          (4)

This is a literal geometric formula: the boundary component of E_g is a
known polynomial restricted to the specified real simplices. For the
first axis of the fixture its boundary vertex values, in labels0,1,2,3,
are `(-27/100,9/20,-39/100,21/100)`. The off-face keeps just labels0,1,3.
Deleting these boundary components reintroduces the gauge-dependent
restriction and fails (4), as the exact hostile check verifies.

## 3. Why the full-costar flux cannot be erased

The chain cone dual to (2) has boundary

    partial(c,u)=(partial c+i u,-partial u),
    <(a,b),(c,u)>=integral_c a+integral_u b.

Thus `Gamma=(V,-L)` is a closed degree-two cone chain for `(D,U)`.
By the actual unit disk/link integrals,

    <Z,Gamma>=1,   <R_U,Gamma>=-1,   <K_U,Gamma>=0.   (5)

Consequently Z is not a cone boundary, R_U is not a cone boundary, and
their sum is the exact class `D E_g`. In particular an alternative
boundary scalar b with `D(eta-d phi_g,b)=Z` would require
`d b=alpha_U-d r phi_g`; integration around L would give `0=1`.
This is an exact receiver-local obstruction, not a bounded-search result.

For `(D,F)`, alpha_F vanishes and `D E_g=Z` is an honest primitive. There
is no contradiction: `(V,-L)` is not a cone chain for F because L is not
contained in F. The finite factor cone dimensions and exact ranks are

| Pair | Dimensions in degrees0,1,2,3 | Ranks of D0,D1,D2 | Cohomology |
|---|---|---|---|
| `(D,F)` | `5,12,8,1` | `5,7,1` | zero |
| `(D,U)` | `5,13,10,1` | `5,8,1` | Q in degree2 only |

These are exact rational matrix calculations. They are also consistent
with the elementary topology: F is contractible and U retracts to a
circle. Only the finite cochain conclusion is used below. Over Q the
triple tensor of the full-costar cones has one cohomology generator in
degree6, represented by `Z tensor Z tensor Z`, with pairing1 against
`Gamma tensor Gamma tensor Gamma`. The off-face tensor is acyclic. This
follows by splitting finite rational complexes into their cohomology
and contractible two-term summands, not by an analytic Hodge assertion.

## 4. Actual corner components and the retained eight-period cube

For `I` a subset of `{0,1,2}`, let `B_I` be the actual product with B in
coordinates in I and D in the other coordinates. Restriction is an
actual map between these geometric strata. The tensor of three cones has
a signed exterior-product chain map into the total corner complex

    Tot^n = direct-sum_I Omega^(n-|I|)(B_I),
    (D beta)_I = (-1)^|I| d beta_I
               + sum_(i in I) (-1)^position(i,I) r_i beta_(I-i). (6)

All positions are zero-based, with increasing coordinate order. The
sign convention (6) is not implicit. For homogeneous cone factors of
total degrees `n0,n1,n2`, their component selected on corner I is the
ordinary ordered exterior product of the chosen bulk/boundary forms
multiplied by

    (-1)^[ sum_(i in I) sum_(j<i) n_j + |I|(|I|-1)/2 ].       (7)

The last term accounts for interchanging suspension symbols. Expanding
one differential proves that (7) intertwines the tensor Koszul
differential with (6). On the finite product-cell cochains this is an
identification with the corner tensor-cell total complex; unrestricted
smooth forms on a product are not asserted to be finite sums of separated
products. The checker verifies the finite identification on all `26^3=17576`
off-face and `29^3=24389` full-costar basis tensors. Omitting the pairwise
suspension term gives a recorded nonzero defect.

Define the actual correction entries by ordered tensor product

    Ahat_S = tensor_i [E_g,i if i in S, Z_i otherwise].       (8)

Their bulk components are precisely the old smooth forms `A^g_S`.
Their boundary component on I is zero unless `I` is a subset of S;
otherwise it is (7) times the product with `-phi_g,i|B` on I,
`eta_i-d phi_g,i` on `S-I`, and T_i outside S. This explicitly supplies
every boundary scalar/form, not just an abstract relative-cone label.
For the terminal entry the fixture has27 off-face and64 costar scalar
vertex products at depth3, with their signs fixed by (7).

The differential is the honest flux-corrected cube identity

    D Ahat_S = sum_(i in S) (-1)^position(i,S) Ahat_(S-i)
             + sum_(i in S) (-1)^position(i,S)
                 tensor[ R_i at i; E_g,j on S-i; Z_j off S ]. (9)

The second sum vanishes for F and is nonzero for every nonempty S for
the costar fixture. It is not a new vanishing-support claim. One may
replace each Z by K to obtain an ordinary differential cube, but then
its top is exact and no longer the genuine relative Thom class. Both
objects are distinguished by (5); the service does not substitute one
for the other.

Projection to the bulk is a chain map and kills every R term. Stokes
and Fubini therefore recover the unchanged eight values

    integral_(product_i[L if i in S else P]) bulk(Ahat_S)=1.  (10)

On the actual link torus, the restricted one-forms retain unit period,
so their ordered products paired with the old coordinate subtori give
the full eight-by-eight identity. These are **bulk** periods, not claims
that all these product chains are relative cycles for either pair.
The top bulk form still vanishes near the removed off-face six-simplex,
so its old nonproduct-chain integral and boundary fluxes remain1.
The cone construction does not give an intrinsic contraction of that
nonproduct support or erase its Stokes obstruction.

## 5. The full gauge and higher comparison, with flux as an input

Use a three-generator differential module `G` in one coordinate:

    degree(e)=1, degree(z)=degree(r)=2,
    d e=z+r, d z=d r=0.

The map `f_g:G -> M_B` sends `(e,z,r)` to `(E_g,Z,R_B)`. Equation(4)
is its actual chain-map proof. The degree-minus-one map `h_ab` sends e
to H_ab and z,r to0; then `f_b-f_a=D h_ab+h_ab d`.

On `G tensor G tensor G`, insert `h_ab` in position i, use `f_b` before
i and `f_a` after i, and multiply by `(-1)^(sum of input degrees before i)`.
Summing over the e positions gives B_ab. Telescoping gives

    f_b^tensor3-f_a^tensor3 = D B_ab+B_ab d.

For composition, insert `h12` at i and `h01` at j with `i<j`, use
endpoint2 before i, endpoint1 between i and j, and endpoint0 after j.
The sign is `(-1)^(sum degrees before i + sum degrees before j)`.
Calling this degree-minus-two map C gives

    B02-B01-B12 = D C-C d.                           (11)

The tensor commutator identity proves (11). The companions verify all27
input words, yielding81 chain-map,81 single-homotopy, and27 composition
identities for each relative pair at the literal two weighted gauges.
Keeping r is essential: applying the old eight-word differential while
discarding it would remove exactly the second term in (9).

## 6. Geometric integration and the cornerwise AW comparison

Integrate bulk forms on actual disk simplices and boundary forms on the
actual B simplices. Smooth Stokes, restriction, and the minus in (2)
give a chain map into the complex scalar extension of the finite cone.
For (3), H_ab, and their displayed tensor products, all product-cell
integrals are rational: phi is evaluated at the rational-potential
vertices, d phi integrates by endpoint difference, and eta,T have the
already computed rational edge/triangle integrals. The checker constructs
these rational integration vectors; it does not infer that arbitrary
smooth forms or arbitrary simplicial integrals are rational.

The same old shuffle S, Alexander-Whitney AW, and explicit carrier
homotopy K can be used **on every named corner**. On an actual simplex,
K remains inside its minimal product face. If that simplex is in B_I,
its projected coordinate face for every i in I is already a simplex of
B, so every term of K and S AW stays in B_I. This proves compatibility
with every inclusion of corners. It supplies the missing relative
compatibility without falsely declaring the gauges to vanish on B.

Let J be integration on the actual shuffle triangulation, including all
corner components; let C be AW pullback of product-cell integration.
The lifted homotopy on corner I is

    K_Cech|I = (-1)^|I| K,
    H_Cech|I = (-1)^|I| K^* J_I.                    (12)

The internal sign in (6) cancels the sign in (12), while the restriction
terms cancel in adjacent corner degrees. Thus the actual comparisons are

    partial K_Cech+K_Cech partial = id-S AW,
    J-C = D H_Cech+H_Cech D.                       (13)

This derives an actual corner-preserving geometric comparison, not just
a formal mapping-cone template. New finite checks use all878 faces of
the two specified mixed-stratum product cells
`F x [1,2] x [0,3]` and `[1,2,4] x F x [1,2]`. Their compatible corner
decorations give2512 off-face and4912 full-costar checks, including
boundary square-zero, (13), and preservation of all corner restrictions.
The absent sign `(-1)^|I|` has a concrete four-term hostile. The written
minimal-carrier argument proves the general statement on the fixed
finite triangulation; the checker does not claim enumeration of all its
simplices. No numerical bump integration or strict multiplicative
integration is claimed: the old wedge/AW value2-versus4 control remains.

## 7. Filtration, rationality, and scope guards

Give the geometric corner complex the explicitly declared filtration

    Ftilde^p Tot^n = direct-sum_I F^(p-|I|) Omega^(n-|I|)(B_I). (14)

Both parts of (6) preserve it. Each E and Z belongs to Ftilde1; R_U
even belongs to Ftilde2. Consequently (8) belongs to Ftilde3, while
its depth-q components have ambient type filtration at least `F^(3-q)`.
The actual bulk still lies in F3. The scalar boundary components are
the price of the support repair: the terminal corner need not lie in
the old unshifted F3 cone. This is a changed declared filtration, not an
improvement of the old one under its old name.

H_ab is a scalar in Ftilde0. Hence B_ab and C have only the guaranteed
Ftilde2 and Ftilde1 bounds. The actual real geometric K in (12) is not
claimed type-preserving. Thus (13) is an unfiltered chain comparison
with a separately recorded endpoint filtration, not a filtered inverse.
Rational integration vectors in the finite selected subcomplex supply
a coefficient-correct Q-to-C comparison for these vectors; they do not
make (14) a rational Hodge filtration, supply a weight filtration, or
prove a mixed Hodge or Deligne realization.

`apoly/theory322_fold.py` exposes `fixture()`, `receive_packet()`, and
`evidence()`. It only accepts the two fixed actual pairs, complex smooth
forms with their rational integration cochains, the declared filtration,
and two literal collections of positive rational weights. Each rational
numerator/denominator is limited to128 bits and its canonical textual
representation to64 characters; these are service budgets, not bounds
on (3)-(14). Unknown fields, rational-only receiver labels, unshifted
Hodge-filtration labels, malformed matrices, noncanonical numbers,
nonpositive weights, and over-budget integers are rejected. Output
copies do not expose cached internal receipts.

No new external source is needed: the construction follows from the
pinned actual forms, Stokes/Fubini, explicit cone signs, and the retained
carrier proof. The companion checks rational finite data, not smooth
analysis in Lean. Both standing geometry clients retain all hard gates.
The new scoped output is the actual relative boundary-data lift and
cornerwise comparison, together with a precise obstruction to repairing
the full costar by zero-flux support. The next missing input is a
receiver-valid rational/complex filtered comparison with the required
weight/DB data, or a genuinely different relative receiver with its
adapter stated explicitly.
