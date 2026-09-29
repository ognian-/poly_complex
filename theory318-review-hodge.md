# Theory318 — independent signed native branch-descent review

Advisory review by the metric/geometry agent, not the Hodge-lane author.
Baseline `bd5b584933c11071ea4db19db7654c45ce461434`.
`automatic_promotions=0`; root performs authoritative adjudication.
Read the new proof, implementation and tests; followed the necessary literal
maps, channel relations, normalization, resolution and full source-image
inputs in Theory297/298/313/315/317. No external source theorem was newly
imported for this branch result.

## Verdict and resolved finding

Accept the corrected v2 receiver in its stated scope. One field-of-definition
clarification was required and has been resolved by the author, not silently
ignored by the reviewer.

The first proof asserted that the actual Theta_N cycle was B-defined while
the inherited construction sandwiched it by pointed elliptic pi1 projectors
with an unspecified origin. A non-B-rational origin would not by itself
give the asserted B-defined Chow representative. The corrected section4
now fixes the Q-rational quartic point O=(q,R)=(0,1), writes

    pi1=Delta_E-[O x E]-[E x O],

and reconstructs Theta_N with this choice. These actual projectors are
B-defined. Its H1 x H1 projected cycle class is unchanged because the
cohomological H1 projector is independent of the chosen origin; equality
of the old and new Chow representatives is expressly not asserted.
This resolves the gap without altering the Gram or the class action.
The original `theory318-hodge.json` is retained; the amended active receipt
is `theory318-hodge-v2.json`, with revision and origin metadata.

The first inspected proof digest was
`4418000cdff06e272092f48cc86f81646bce96a760db9a78da5b46771157166e`.
The accepted proof digest is
`bf99e2363e1486cf26720281561b2fa28c5648e2bd158b9027b8428316594104`.
No other correction was needed.

## 1. Literal return signs and passage to H1

The native curve is symmetric in x,y. Its swap tau fixes v and negates W.
Writing P=v+c/v and M=i(v-c/v), the changed channels have q-coordinates
`-i M` and `i P` respectively. Negating W and c then gives X-coordinates
`-X_minus` and `-X_plus`; multiplying by twice their q-coordinate gives
Y-coordinates `+iY_minus` and `-iY_plus`. Thus both displayed identities
are correct, and using +i in the second identity is genuinely wrong.

For the degree-one composite let D=X+(8/3)c. Under the branch transport,
D changes to -D and gamma to i gamma. Substitution gives

    e_sigma,+ tau = alpha2 e_minus,
    e_sigma,- tau = e_plus,       alpha2(q,R)=(-q,R).

This also explains the stated fixed-adapter generalization: X/c and the
raw rational functions do not change under simultaneous X,c negation.
The asserted generalization does not include c -> i c, which changes u.
The service correctly remains restricted to the literal degree-one pilot.

A separate formal polynomial/fraction calculation, not using the production
channel function, checked both signs universally modulo i²+1 and retained
the false-return-sign hostile. Production additionally checks the actual
curve and quartic equations in the fixed quadratic function algebra.

The polynomial of H_s has no repeated root: derivative vanishing forces
v=0 or v^4=s; substituting gives s²-4 or -4, both nonzero. Its degree8
smooth compactification is genus3, with holomorphic forms dv/W, v dv/W,
v² dv/W. The hyperelliptic involution negates each, hence acts as -1 on
complex and rational H1. Every relevant curve-map image factors through
this H_s. Alpha2 likewise negates dq/R on the elliptic target.

Pullback of the two map identities therefore gives exactly
`e_sigma,+^*=e_minus^*`, `e_sigma,-^*=-e_plus^*`. In column convention the
matrix is J=[[0,-1],[1,0]], not its transpose. Tau is a swap within a
curve's coordinates, not a swap of the two curve factors, so there is no
additional inter-factor Koszul sign to insert.

## 2. Actual correspondence transport and the degree64 guard

The amended Theta_N uses only the Fermat coefficient a²=h, not an
independently chosen a. Its fixed curve maps and rational pointed
projectors are therefore over B. The surface diagonal actions and g need
zeta8, already in B; their complete rational projectors are actual
correspondences over that field. The native source curves use s in B.

The base ideal (Aw,Bz,zw), the unlabelled first and second resolution
centres, and the final chart ideals (A,b,z) with their symmetric charts are
B-defined. Individual root labels need not descend separately. The review
checked the explicit Theory297 chart resolution and exceptional-character
exclusion used here. Smooth-variety intersection/graph pullback, not flat
pullback along the blowup, is the correct operation.

The one-sided identity Gamma_*Gamma^*=64 proves only injection on the
native nonzero-pair receiver. The inherited Theory298 equality of rank10836
with the **entire** invariant nonzero-pair source receiver is the necessary
additional surjectivity statement. The current proof explicitly retains it,
so returning the particular Z_ij to native cohomology is justified. No rank
of an unrelated channel subspace is substituted for this source-image gate.

The degree16 curve maps, the Fermat map degree and the native degree64
correspondence are not conflated. The preserved channel relations give
C_-+=C_+-=g*C_++ and C_--=-C_++ at class level. Therefore J acting in both
elliptic slots sends C_++ to -C_++, and g being B-defined supplies the same
sign on g*C_++. Independently reducing the two tensor columns confirms
the whole matrix `(-1)^a I2` for all four branch powers, not merely its
first column. The inherited Gram4096 I2 is used only after this native
transport is established.

## 3. Field degrees, class traces, and necessity

The nonsquareness proof is correct. B=Q(sqrt2,i); h and -h have norm -2
from Q(h), so neither can be squares there. Expanding (x+iy)²=h forces
xy=0 and reduces to those two impossibilities. Since i is a square in B,
ih and hence16ih are nonsquares. For a field containing i, reducibility
of X^4-a would imply either a square or the exceptional fourth-power
factorization; that exceptional case also makes a square because -1 is
a square. Thus X^4-16ih is irreducible, with all roots in L and cyclic
Galois group generated by gamma -> i gamma.

A separate Sage construction using CyclotomicField(8), independent of the
production NumberField setup, checked nonsquareness, irreducibility, the
absolute degrees16 for L and8 for K, and c -> (-1)^a c for all four
automorphisms. The statement concerns B(gamma), not the potentially smaller
absolute field Q(gamma), so there is no hidden absolute/relative-degree
identification.

Sigma² fixes both native classes. Proper pushforward divided by2 from L
to K supplies an actual rational K-cycle whose pullback class is the
desired vector. This uses rational coefficients and is not integral
descent or descent of the original Chow representative.

For necessity, a B-defined D has the same intersection degree against C
and its actual conjugate sigma C. Their classes are opposite, so the
pairing vanishes. Repeating with g*C and using Gram4096 I2 forces both
coordinates of a class in this plane to be zero. This excludes alternative
B-cycle representatives as well as the displayed generator. It does not
postulate an unrestricted Galois action on all Betti cohomology.
The cyclic order4 group has only the intermediate fields B,K,L; hence
minimality among the stated intermediate fields follows. No absolute
minimality among all unrelated number fields is inferred. The zero class
is correctly excluded from the nonzero obstruction and is representable
over B.

## 4. Tests, literal API and bounded authority

Seven supplied Sage tests passed both before and after the origin amendment;
the latter rerun was justified by the changed code/test dependency. Runtime:
Sage10.9 Python via the repository glibc wrapper, disk-backed fresh TMPDIR,
PYTHONDONTWRITEBYTECODE=1 and absolute script path
`/home/ogi-agent/github/poly_complex/tests/test_theory318_hodge.py`.

The raw adapter is revalidated before the literal pilot identity is checked.
Its equation, nonzero differential and degree are not replaced by a j-value
lookup. Wrong u or differential branches reject. Canonical rational class
coordinates, schema/receiver/coefficient, branch powers and literal budgets
are enforced, and cached/returned data are copy-isolated. The v2 receipt
now carries the rational origin and the class-not-Chow replacement boundary.

Exact field/function arithmetic plus the fresh universal return-sign check
supports the algebra. The hyperelliptic H1 argument, actual correspondence
and source-image premises, geometric degree normalization, and intersection
necessity remain written mathematics, not new Lean-verified results. No new
source theorem or broad Hodge gate was imported or discharged.

Retained debt: changed u/raw-adapter branches such as c -> i c; mixed-degree
descent below their parameter field; original Chow-generator equality;
integral saturation and effectivity; absolute filtered periods; and arbitrary
Hodge-cycle production. These do not block the proved named class-plane
descent theorem.

## Pinned accepted bytes and necessary dependencies

```text
bf99e2363e1486cf26720281561b2fa28c5648e2bd158b9027b8428316594104 theory318-hodge.md
996e1732436d1a80e286c4318b3d2cae3af73b7587cd32e4b48b4e98f0e2734c apoly/theory318_hodge.py
cc69ade4b028da79a0fceb8b8337a9db25fa7fbf5a84ba61a4038be2292757f6 tests/test_theory318_hodge.py
bf73d787396894b09f1c82961bc168482a383fdb47aa06ff89b7d7bb32f446df theory318-hodge-v2.json
a2fb3f4815ede76c60aa4ecdabe33c0e3d14e8bdfa25a98257945b53776ce340 theory318-hodge-tests-v2.json
11004e88f913fb2f3a21c1193e801188083b2f02b4070ed51ff4f9f5e5d72070 theory297-geometry.md
44adf656e3e6dc0262ba3e297e18c8a704e8076a9cd02e9495aa5c1968577524 theory298-geometry.md
aa178c7bf2053bc2a2373d59ec06e703fafc3f4d77131f724047bbe5a54fe741 theory313-hodge.md
080135c1a7632b4bf1ce9439fbaebe6a32473a2405735bef9d82d2e55262b28a theory315-hodge.md
a29d0e4eef4197f88caf857f80fb658fd5904e0084f10f22ca876cff5b845fb4 theory317-hodge.md
fa447687fcbb858f255dbdc928301e8ee237d817c21a64f5bc396282055b2184 apoly/theory315_hodge.py
25253284ff9f092c8b61ec06b45c9d180b71eaa5137cece15fd3e567673b7ab4 apoly/theory316_hodge.py
```
