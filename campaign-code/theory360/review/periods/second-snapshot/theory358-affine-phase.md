# Actual marked affine phase comparison and logarithmic metric bound

Receiver: `X={1+sum z_i^3=0}⊂(C*)^4`, with the original addressed cubical
three-skeleton and `C4=0`. This is a receiver-local argument. The imported
angular homotopy theorem and the independent radial/chain/metric constructions
have separate authority. `automatic_promotions=0`.

## The actual map

Write coordinate angles in turns. Choose a phase chamber with centre
`k/3`, offsets `delta_i∈[-1/6,1/6]`, and `m=max|delta_i|`. Its centre is
absent from `arg(X)`: every cubed coordinate would be positive real. In fact
`m>1/12` on `arg(X)`. Otherwise every `z_i^3` has nonnegative real part,
contradicting `sum z_i^3=-1`.

Define

`F_X(z)_i = k_i/3 + delta_i/(6m) mod1`.

On a chamber wall `m=1/6`, this is the identity on angles. Thus different
chamber representatives agree on their common walls. The map is continuous
and commutes with each coordinate `mu3` action. Its image lies in the
geometric cubical three-skeleton with walls `(2j+1)/6`. Translating all
coordinates by `-1/6` identifies these cells with the actual native origins
`v/3`, increasing-axis orientations and boundary incidences. This is a literal
geometric carrier identification, not an inference from matching Betti numbers.

The rational-angle native constructor verifies actual affine points before
acting: `z_i=r_i^(1/3)exp(2pi*i*theta_i)`, where `r_i>0` are supplied rational
cubed moduli. Exact cyclotomic reduction checks `1+sum z_i^3=0`; pointwise
output includes the actual native cell address and local coordinates. Its
finite conductor bound is an ingress/resource bound, not a restriction on
the written continuous map. Fake positive-phase points and source-card inputs
are rejected. A phase homotopy is a homotopy in the phase torus; it is not
asserted to be a physical affine isotopy of `X`.

## Why this particular map is a homotopy equivalence

The new primary source is Elmaazouz–Helminck,
[Angular pair-of-pants decompositions, 2601.14116v1](https://arxiv.org/html/2601.14116v1).
Official HTML, logical rendering and selected proof spans are frozen under
`campaign-code/theory358/frontier-sources/angular-*-pin.json` and
`angular-selected-proof-freeze.json`. Theorem 6.14, with the angle theorem,
states that the actual angle image and its closed logarithmic angle set are
homotopy equivalent for the affine linear/SNC projective receiver in its
statement. These selected results are imported; their complete paper and
underlying McCord, triangulation and logarithmic-topology machinery are not
independently proved or Lean-verified here.

Apply this to `Y={1+sum w_i=0}`. Its projective closure is the smooth hyperplane
`sum Z_i=0` in `P4`; the five coordinate boundary hyperplanes meet transversely,
with empty fourfold intersections. Thus its literal SNC hypothesis holds.
In the fundamental phase cube `[-pi,pi]^4`, the closed angle set is the
complement of the open zonotope

`P={q(phi)<pi}`, `q(phi)=max(0,phi_i)-min(0,phi_i)`.

The source identifies this set in section 6.4, importing its cited
Nisse–Sottile description. It also has an elementary angle check: when `q<pi`
all the phases, including the fixed positive constant, lie in a strict
semicircle and no positive relation sums to zero. For interior cube points
with `q>pi`, every cyclic gap is less than `pi`, so the directions positively
span the plane; a strictly positive relation, normalized on the constant
coordinate, supplies an actual point of `Y`. Boundary points are limits,
with opposed collinear directions treated separately. Actual image and
closure must remain distinct.

On that closed complement set the formulas

`R(phi)=pi*phi/max|phi_i|`,
`H_t(phi)=[1-t+t*pi/max|phi_i|]phi`

give a strong deformation retraction onto the boundary-cell three-skeleton
`K`. They stay in the cube, increase `q`, and fix every wall, so glue under
torus identifications. Combining this explicit retraction with the imported
actual-angle-to-closure equivalence proves that `F_Y=R∘arg:Y→K` is a
homotopy equivalence. It is homotopic in the torus to coordinate phase, hence
preserves the four positive meridian markings.

The cubing cover `X→Y` has the marked subgroup `3Z4`, as established previously.
The same cubing cover of phase tori pulls `K` back to precisely the above
native grid skeleton `K3`. The displayed `F_X` is its actual lift, not an
arbitrary homotopy-equivalent map. Covering homotopy lifting therefore makes
it a marked homotopy equivalence. In particular it induces an integral
deck-equivariant homology isomorphism on **all 84 top classes**. This does
not split the old integral deck-module extension or canonically select a
retained inverse, cellular approximation, complement or marking refinement.

## Literal native integral chain comparison

Triangulate each native degree-`d` cell into its `d!` increasing-path simplices,
with coefficient equal to the sign of the axis permutation. Their vertices
are the actual phase points `v/3+1/6` plus successive axis increments `1/3`.
Store lifted affine vertices modulo one **common** integer translation.
Wrapping individual endpoints would change winding paths and is rejected.

This defines an explicit integral map `J:C_native→S(K3)` and its boundary
square: interior faces cancel with opposite signs, and external faces agree
with the native oriented cubical boundary, including periodic seams.
Root checks all 1,134 positive-degree boundary columns and the images of
every one of the 84 native top basis cycles. The independent reader also
constructs this map separately. Standard cellular/singular comparison on
this actual finite cubulation makes `J` a quasi-isomorphism. Thus

`C_native --J--> S(K3) <--F_X#-- S(X)`

is a literal integral, deck-marked comparison zigzag. The second arrow is
composition with the supplied continuous map. An explicit numerical inverse
cell-image table on a chosen decomposition of physical `X` is not emitted.
No original fourth cell is inserted, and no period form for the other 80
classes or integral mixed-Hodge extension is inferred from this comparison.

## A global one-way metric bound

On a chamber where coordinate `j` uniquely attains `m`, the derivative of
`delta→(1/6)delta/m` has row `j` zero. On the other coordinates it is
`(1/(6m))[I|-a]`, with `a_i=delta_i/delta_j`, `i≠j`.
Its Euclidean operator norm is

`(1/(6m))sqrt(1+sum_(i≠j)|a_i|^2) ≤ 1/(3m) <4`.

The same Lipschitz bound holds across the finitely many max-coordinate seams
by piecewise integration; wall gluing prevents jumps. Phase derivatives satisfy
`2pi|dtheta|≤sqrt(sum |dz_i/z_i|^2)`. Consequently every rectifiable affine
path has target flat angular length at most **four times** its logarithmic
length. This supplies an actual global one-way geometric metric comparison.
It does not bound an inverse map, identify the retained addressed `G(t)`,
transport a Laplacian or normalized trace, or repair the established unbounded
Euclidean cube-cover distortion. Those receiver obligations remain separate.
