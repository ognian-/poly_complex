# Theory321 — actual smooth filtered correction forms and comparison homotopies

Conditioned geometry lane, after the strict-blind packet
`theory321-blind-geometry.md` was frozen with SHA-256
`4dfecfe084f5398b4e44c1b0282cd1347db981e5a4bf55e79c7a9c38b7ff9fbd`.
Baseline: `fcf101acfacfe528f40b330af5794ca3fd3308a5` (Theory320).
This is a receiver-local written construction with finite exact companions;
root integration alone adjudicates authority. `automatic_promotions = 0`.

## 1. Result and precisely which relative claim is made

On the actual complex disk and product geometry of Theory319, we construct
smooth `(1,0)` primitives and `(1,1)` differentials integrating to the old
disk cochains. Holomorphic polynomial gauges integrate to every one of
Theory320's weighted disk-edge corrections. Their exterior products give
all seven correction forms, all eight mixed disk/link periods, and the full
eight-dimensional coordinate-period pairing on the same overlap torus.
Explicit ambient geometric chain homotopies compare actual de Rham
integration with the old Alexander–Whitney (AW) correction cochains.

This is not a fully relative filtered comparison theorem. The top form is
relative to the actual real costar and to the boundary of the six-chain;
the primitives and gauge corrections retain nonzero boundary periods and
are not all relative. The natural gauge homotopies lower the type filtration
by one, and their composition homotopies by two. We also give filtered
concordances on a holomorphic parameter space, which do not erase that
loss when integrated over real parameter simplices. No rational mixed
Hodge, weight, Deligne–Beilinson, or conjecture-specific Kähler comparison
is inferred.

## 2. A smooth `(1,0)` form integrating to the actual disk primitive

Keep exactly Theory319's vertices

    z0=1+i, z1=-1+i, z2=-i, z3=2i/3, z4=0,

and oriented disk chain

    P=[0,1,3]-[1,3,4]+[0,3,4]+[1,2,4]-[0,2,4].

Its costar `U` is the subcomplex of simplices not containing vertex4; its
only two-dimensional simplex is `F=[0,1,3]`. The link is the actual
four-edge cycle `L=[0,3]-[1,3]+[1,2]-[0,2]` with cyclic order `(0,3,1,2)`.
All forms below are smooth on an open neighborhood in `C`, not merely
formal labels on this cell complex.

Put `v=z2-z1=1-2i`, `z=z1+v(t+is)`, and `epsilon=1/100`. Let

    rho(u)=exp(-1/(1-u^2)) for |u|<1, and zero otherwise,
    N=integral_(-1)^1 rho(u) du,
    b(t)=rho((t-1/2)/epsilon)/(epsilon N),
    c(s)=rho(s/epsilon)/rho(0),
    eta=b(t)c(s) dz/v.

This is an explicit globally smooth compactly supported `(1,0)` form.
Its support lies in the disk of squared radius `1/1000` about `(-1/2,0)`.
The squared distance of that center to every other disk edge is at least
`1/8`; its imaginary displacement is at most `3/100`, whereas every point
of `F` has imaginary part at least `2/3`. These exact rational separations
are checked in the companion. Thus only the edge `[1,2]` meets the support,
and its oriented integral is `integral_0^1 b(t)dt=1` since `c(0)=1`.

Set

    T=d eta=(i b'(t)c(s)-b(t)c'(s)) dt wedge ds.

In one complex dimension this has type `(1,1)`. Stokes on each actual
triangle gives integral1 on `[1,2,4]` and zero on the other four ordered
triangles, exactly the old cochain `T=d eta`. Consequently

    integral_P T = integral_L eta = integral_boundary(P) eta = 1.

The form `T` vanishes near `F`, and its pullback to every lower-dimensional
costar simplex is zero. It therefore belongs to the relative smooth
complex defined by pullback-zero on `U`. This is the same relative class
and the same integral normal-class calibration as the discrete construction.
It is not a current supported at the divisor point: the tube is away from
that point and crosses a real boundary edge. Nor is pointwise positivity
claimed. The ambient integral of this exact compactly supported form is
zero; the positive disk integral is balanced outside the disk, consistently.

For precision, forms on the real subcomplex are restrictions of ambient
smooth forms, modulo forms pulling back to zero on every simplex. Relative
forms are the kernel of restriction to the indicated real subcomplex.
The filtration is induced by ambient complex form type and intersected
with that kernel. Pullback and `d` define an actual filtered pair; the real
boundary is not asserted to be a complex subvariety or a mixed Hodge object.

## 3. Holomorphic gauges realize the old weighted correction exactly

For each factor, obtain the five rational vertex values `f_j` from
Theory320's literal weighted gauge, including `f4=0`. The polynomial

    phi(z)=sum_j f_j product_(k != j) (z-z_k)/(z_j-z_k)

has degree at most4, coefficients in `Q(i)`, and takes the required values
at the actual five complex vertices. Let

    eta^f=eta-d phi,               T^f=T.

Holomorphicity makes `d phi` a `(1,0)` form, so no type component is lost.
The fundamental theorem on every actual oriented edge gives

    integral_[u,v] eta^f = eta_old([u,v])-f_v+f_u.

These are exactly Theory320's weighted corrected disk cochains, including
all nine edges, not only the link period. On the link they are the positive
harmonic edge coordinates `r_j/sum r`, with `r_j=1/w_j`. For its first
fixture the values are `(12,6,4,3)/25`, and the vertex potentials in label
order are `(27/100,-9/20,39/100,-21/100,0)`. Exact polynomial evaluation
checks every interpolation and edge integral over `Q(i)`.

The metric statement is only about the retained cochain metric. These
smooth forms are not declared harmonic for an unspecified smooth metric.
Ordinary real piecewise-linear extension of `f` would not prove type
preservation: already `d Re(z)=(dz+d bar(z))/2` has a `(0,1)` part.

There is also an exact relative limitation. The old `eta` vanishes on an
open neighborhood of `F`; the corrected `eta^f` generally does not. If a
holomorphic gauge preserved that vanishing, `d phi=0` on the open triangle
interior, hence everywhere on the connected complex neighborhood. Then
`phi` would be constant, incompatible with the displayed nonconstant vertex
data. Requiring `phi` itself to vanish on such an open set is even stronger.
Thus this holomorphic-interpolation scheme cannot simultaneously implement
nontrivial weighted vertex data and preserve that old costar support.
The differential `T` remains relative; neither all primitives nor their
gauge homotopies are silently relabeled relative.

## 4. Every correction and every period on the old product and nonproduct chain

Pull the three forms back along the actual coordinate projections of the
affine chart in `Y=(P1)^3`. For every `S` contained in `{0,1,2}`, define

    A^f_S = a0 wedge a1 wedge a2,
    a_i=eta_i^f for i in S, and T_i otherwise.

This is an actual form of degree `6-|S|` and pure type `(3,3-|S|)`, hence
in `F^3`. The ordinary exterior differential gives the full cube

    d A^f_S = sum_(i in S) (-1)^position(i,S) A^f_(S minus i).

This supplies one top form and seven corrections, not just the terminal
cohomology class. Fubini on the actual oriented product chains gives

    integral_(product_i [L if i in S else P]) A^f_S = 1

for all eight subsets, since `integral_L d phi_i=0`.
On `L^3`, put `beta_i=eta_i^f|L` and `beta_S=ordered wedge_(i in S) beta_i`.
Pairing with coordinate subtori, based at the old vertex0 on inactive axes,
gives the identity matrix in subset order `empty,0,1,2,01,02,12,012`.
Off-diagonal same-degree entries vanish because a required coordinate
differential pulls back to zero; diagonal entries factor into unit periods.
No seven positive-degree coordinates are collapsed.

The original nonproduct chain is still
`Xi=P^3-epsilon_sigma sigma`, with the removed simplex inside `F^3`.
The top form `T0 T1 T2` vanishes near that removed cell. Therefore

    integral_Xi A_empty = 1,
    integral_boundary(Xi) A^f_{i} = 1,  i=0,1,2.

The second equality is ordinary Stokes for the literal chain and its
ordinary boundary. The old overlap torus remains in its support. In
particular no boundary-vanishing primitive for this relative top class
exists: it would contradict the first equality. The corrected terminal
form need not vanish on all faces of the removed simplex; no such extra
support statement is needed or asserted.

## 5. Actual integration compared with AW, with an explicit homotopy

Let `C_tensor` be the tensor chain complex of the three actual disk
triangulations, and `C_simp` their actual shuffle triangulation. The shuffle
map `S:C_tensor -> C_simp` and normalized AW map in the reverse direction
use the original vertex order. AW projects consecutive vertex blocks,
summing over three degrees in `{0,1,2}`; repeated projected vertices give
zero. Face cancellation proves both are chain maps. In `AW S`, normalization
leaves exactly the shuffle taking the first factor's steps, then the second,
then the third; hence `AW S=id`.

For any actual simplex `sigma`, recursively set

    z_sigma = sigma-S AW(sigma)-K(boundary sigma),
    K(sigma)=cone_(coordinatewise minimum vertex of sigma)(z_sigma).

By induction `boundary z_sigma=0`. Every term lies in the minimal product
face containing `sigma`; its staircase triangulation is conical from the
coordinatewise minimum. The cone stays in that actual triangulation, and
the elementary cone boundary identity proves

    boundary K+K boundary = id-S AW.

The companion verifies `AW S=id` and the shuffle chain identity on all
`19^3=6859` product cells, and the AW and `K` identities on all6541 distinct
simplices in the union of the actual cells `F^3` and `[1,2,4]^3`. The written
carrier induction, not those bounded checks alone, proves the general
identity on this finite triangulation.

Now let `J_S` be actual integration of `A^f_S` on simplices. Smooth Stokes
makes integration a cochain map, and Fubini shows that `S^*J_S` is exactly
the tensor product of the already specified factor cochains. Thus
`C_S=AW^* S^*J_S` is precisely the old ordered AW correction cochain with
the weighted gauge, not merely one with the same period. Put `H_S=K^*J_S`.
Dualizing the displayed chain identity gives the explicit comparison

    J_S-C_S = delta H_S
              +sum_(i in S) (-1)^position(i,S) H_(S minus i).

These are actual geometric integrals over the displayed finite chains;
the nonpolynomial bump integrals on arbitrary simplices are not claimed
to have been numerically evaluated by the checker. On product chains the
values follow exactly from Fubini and the factor integrals.

Integration is not literally multiplicative. On the actual triangle
`[(0,0,0),(1,0,0),(1,1,0)]`, integration of `dz0 wedge dz1` equals2,
whereas the AW cup of the two integrated one-forms equals4. This exact
hostile rules out replacing the comparison homotopy by a strict DGA map.
The geometric `K` is not asserted to preserve complex type. It stays in
ambient product carriers, not necessarily in the nonproduct support after
one top simplex is removed. The comparison can restrict its resulting
cochains to `Xi` because the forms are ambient; it is not an intrinsic
chain deformation retraction of `Xi`.

## 6. Gauge homotopies, their composition, and filtration debt

Take three gauges `phi^0=0, phi^1, phi^2`, and write `e^a=eta-d phi^a`.
In each factor the elementary degree-minus-one comparison sends the odd
primitive to `h_ab=phi^a-phi^b` and the even differential to0. The ordered
tensor homotopy is the actual form

    B^{ab}_S = sum_(i in S) (-1)^position(i,S)
      [new b factors before i] wedge h_ab,i wedge [old a factors after i],

using `T` whenever the axis is not in `S`. The tensor Leibniz rule proves

    A^b_S-A^a_S=d B^{ab}_S+sum_(i in S)(-1)^position(i,S) B^{ab}_(S minus i).

Composition has its own explicitly retained higher comparison. Sum over
`i<j` in `S` the tensor with endpoint2 before `i`, insertion `h12,i`,
endpoint1 between `i,j`, insertion `h01,j`, and endpoint0 afterward; keep
`T` outside `S`. Its sign is
`(-1)^(number of S before i + number of S before j)`. Call the resulting
actual form `C_S`. The identity is

    B^{02}_S-B^{01}_S-B^{12}_S
       = d C_S-sum_(i in S)(-1)^position(i,S) C_(S minus i).

It follows by the graded tensor commutator
`[d,h12 tensor h01]=(f2-f1) tensor h01-h12 tensor(f1-f0)` and telescoping
across three factors. In particular it is generally nonzero, not strict
path-independent gauge transport. The finite companion checks all24 cube
identities, all24 single-gauge identities, and all8 composition identities;
the terminal two-homotopy has ten retained universal terms. The wrong sign
in front of `C d` is an explicit hostile.

Each `B_S` has pure type `(2,3-|S|)`, while `C_S` has type `(1,3-|S|)`.
They lie in `F^2` and `F^1`, respectively, not uniformly in `F^3`.
This is an actual type calculation, not a claim that every conceivable
filtered homotopy is impossible. Already in one factor, an `F^1` homotopy
required to fix the even generator (`h(T)=0`) cannot produce a nonzero
change of the odd primitive: `h(eta)` would have to belong to
`F^1 Omega^0=0`. Allowing `h(T)` to vary changes that problem and may lose
its relative/support condition; it is not the displayed gauge comparison.

There is a genuine holomorphic-parameter concordance: on the actual complex
product with parameter `lambda`, use

    E_i=eta_i-d_total(lambda phi_i),        d_total E_i=T_i.

Both `d_X phi_i` and `phi_i d lambda` have type `(1,0)`, so the total
exterior cube remains in `F^3`, and restriction at `lambda=0,1` gives the
two endpoints. Several holomorphic parameters give higher concordances.
But integration along a real parameter path contracts the `d lambda`
component and loses one type degree. Assigning the real interval symbol
`dt` filtration0 does not make this an `F^3` chain homotopy. Its parameters
also do not restore lost costar support. These concordances and the ordered
tensor homotopies are compatible kinds of comparison, not interchangeable
claims of a rational filtered inverse.

## 7. Executable, authority, and remaining receiver input

`apoly/theory321_fold.py` exposes `fixture()`, `receive_packet()`, and
`evidence()`. It accepts only the named complex-coefficient receiver and
two sets of addressed positive rational vertex/edge weights. It returns
exact `Q(i)` gauge polynomials, edge checks, the finite differential and
comparison certificates, and explicit negative scope fields. Unknown
fields, noncanonical rationals, nonpositive weights, or a `Q`-only receiver
are rejected. Rational periods do not make the smooth form complex into a
rational filtered model. Cached receipts are copy-isolated.

`tests/test_theory321_fold.py` tests geometry, interpolation, every universal
comparison, filtration/support guards, actual chain counts, the wedge/AW
hostile, all periods, changed weights, strict schema, and isolation.
`theory321-fold.json` pins the proof, code, tests, blind packet, and necessary
Theory319/320 inputs. No new external source or corpus import was required;
the construction uses explicit forms, Stokes, Fubini, interpolation, and
the displayed finite carrier induction. Analytic existence of the smooth
bump, geometric integration identities, and type statements are written
mathematics, not Lean claims or numerical-quadrature certificates.

The scoped advance is a native smooth type-filtered realization and actual
period-preserving cochain comparison of the old full cube, with honest
gauge/higher-comparison debt. A fully relative gauge preserving the old
costar support is obstructed for these nontrivial holomorphic interpolants;
the Stokes boundary obstruction remains. A rational/complex comparison
with weight and Hodge filtrations and the appropriate Deligne realization,
or a different receiver admitting filtered relative gauge data, is still
missing. All broad Hodge and categorical-Kähler hard gates remain open.
