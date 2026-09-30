# Theory330 — lift the actual cap map before forgetting Fitting support

Baseline `02211a841a79365b8f6006e0e10470072aaa1857`, Theory329. This is a
receiver-local continuation of its actual marked transverse cap and torus map,
not a new knot-theoretic receiver. `automatic_promotions=0`. Literature review
from the preceding assessment is reused and disclosed; it is not a fresh blind
sentinel. Root owns campaign manifests and mathematical promotion.

## 1. Actual map, coefficients and cover

Keep the positive gamma-oriented transverse two-torus cap, its two affine
triangles, and its map to the actual marked imaginary-period four-torus. Its
integral map on deck groups is the inherited

```text
B_gamma=[[1,0],[0,1],[1,2],[2,1]].
```

The lower-right minor -3 is one class observation, not the whole map. The
first two rows are an identity, so the two columns extend to the integral
basis obtained by adjoining e3,e4. The resulting four-by-four determinant is
1. Thus the image is primitive and the quotient deck group is Z^2. This
operation uses the marked lattice, not a substituted flat geometric metric.

Pull back the universal cover R^4 of the target torus along this actual map.
The resulting cover of the cap domain is generally disconnected: its sheets
are indexed by the quotient Z^4/B_gamma Z^2, and each component is R^2. Keep
the entire deck action and the integer coefficient ring

```text
R=Z[t1^+-1,t2^+-1,t3^+-1,t4^+-1],
u1=t1*t3*t4^2,   u2=t2*t3^2*t4.
```

The lifted domain's cellular complex is

```text
0 -> R --d2--> R^2 --d1--> R -> 0,
d1=[u1-1,u2-1],  d2=[-(u2-1),u1-1]^T.
```

This comes from the standard oriented one-vertex two-torus cell structure:
lifting the two loops gives boundary u_i-1, and the oriented square gives
the displayed Koszul syzygy. It is a cellular cover model of the same torus
map, not an assertion that cellular chains equal the inherited singular
triangles literally. The earlier actual singular cap/subdivision evidence is
preserved unchanged. No new AW/transverse cap identification is made.

## 2. Full exactness and the invisible-order module

The monomial change of variables is integral and invertible:

```text
t1=u1*t3^-1*t4^-2,  t2=u2*t3^-2*t4^-1.
```

Hence R=Z[u1^+-1,u2^+-1,t3^+-1,t4^+-1]. The element u1-1 is a nonzero
divisor; quotienting by it gives another integral Laurent ring in which
u2-1 is a nonzero divisor. This proves regularity in every Laurent degree,
not a test over a finite exponent prefix. Alternatively, coprimality in the
integral UFD shows that every relation a*(u1-1)+b*(u2-1)=0 has
(a,b)=c*(-(u2-1),u1-1); d2 is injective since R is a domain. Therefore

```text
H2=H1=0,
H0=M=R/(u1-1,u2-1)=Z[t3^+-1,t4^+-1].
```

M is nonzero. Augmentation t_i=1 kills both relations but sends 1 to 1 in
Z, certifying that their ideal is proper. Its one-generator presentation
gives E0(M)=(u1-1,u2-1) and E_k(M)=R for every k>=1. Yet gcd(u1-1,u2-1)=1,
so every gcd order is 1. The module has rank zero over R, not zero module.
Its full ideal retains codimension-two support erased by the scalar order.
This is an actual support-bearing object on the native deck map.

## 3. Specialization hostile and derived warning

Apply the specified coefficient map R -> S=Z[z^+-1],

```text
t1,t2 -> z;  t3,t4 -> 1.
```

Both ideal generators become z-1. Full Fitting base change gives
E0(M tensor_R S)=(z-1), and its order is z-1. Substituting the old order 1
would give 1, an incorrect answer. Fitting ideals commute with base change;
their gcd orders need not.

The base-changed chain complex has d1=[z-1,z-1] and
d2=[-(z-1),z-1]^T. Its kernel in degree1 is S*(1,-1); its boundaries are
(z-1)*S*(1,-1). Consequently H1=S/(z-1), H0=S/(z-1), H2=0. The cycle
(1,-1) is not a boundary, as evaluation z=1 shows. This is the nonflat
base-change Tor debt; it is not a contradiction to the original H1=0.
We claim an explicit coefficient branch, not a geometric specialization map
of Kummer receivers or link exteriors.

## 4. Literature mechanism and nonclaims

Read-only source: Azarpendar--McCulloch, *Higher Alexander Polynomials of
Satellite Links*, `2609.36040v1`, TeX `template.tex`, SHA256
`dfba51aeda7cf3f26dcd7a8dfd5a3b5e7e35aa72e087d30d27cafa49cffffa6d`.
Useful anchors: 704--778 (full ideals and base change), 2004--2134 (lifted
pieces/Mayer--Vietoris), 2294--2358 (flat extension of scalars), 2423--2475
(possibly nonzero residual with all orders1), 2732--3132 (relative sequence
and opposite divisibility). The source's exact higher satellite formula
requires nonzero winding and linking vectors; other branches give bounds.

The transferred operation is retaining the cover/module/coefficient maps
before passing to scalar orders. We independently reconstruct the native
two-torus complex; no satellite theorem is imported onto this receiver.
Full ideals are invariants of presented modules, not generic kernels.
Finite presentation, integral coefficients, orientation and deck maps remain
guards. An arbitrary countable completion object does not inherit these
finite Fitting certificates.

The proper-section five-chain and its orientation/multiplicity evidence are
unchanged. Its compatible finite triangulation still exists only through the
written geometric argument, not an emitted enumeration. No universal moving
lemma, generic cap naturality, new geometric trace triangulation, or new
categorical comparison follows.

## 5. Execution and authority

`apoly/theory330_work2.py` exposes `fixture`, `receive_packet`, `certificate`,
`cover_support`, and `specialization_hostile`. Exact companions check the
integral basis, inverse monomial changes, complete displayed boundaries,
augmentation and specialization. Tests independently reconstruct the matrix
and Laurent differential, stress negative exponents, and reject changed
orientation, coefficient, cover, observer, cap map and boolean entries.
The written full regular-sequence argument, not finite sampling, supplies
all-degree exactness. Generated receipts preserve this authority boundary.
