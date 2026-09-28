# Theory308 — an integral CW realization of the spring, and its topological price

Advisory packet at mathematical baseline
`bb98b7ce939f06e44336e30786961497075bd31a`. Dependency and atlas/grammar pins
are in `theory308-metric.json`; the current planning commit does not alter
that baseline. No corpus mirror was read. This packet changes no atlas or
grammar and makes no promotion: `automatic_promotions=0`.

## Result and exact scope

Theory307's addressed K7-plus-scalar spring has an explicit **integer
cellular-chain and finite CW realization**. It is not a homology-preserving
gluing of the old K7 boundary: its integral homology is that of a 3-sphere,
and the old fundamental 4-cycle cannot be retained or repaired by adding
any scalar coordinate. The constructed CW space is in fact homotopy
equivalent to S^3, by a separate connectivity-and-homology argument.

The cell structure is not regular. No regular-polyhedral realization,
native associative operadic attachment, chain equivalence to the original
K7 boundary, or integral interpretation of Theory307's dense 11-state
compression is asserted. Equal Gram matrices do not supply any of those
conclusions. A hostile below gives identical Gram matrices but different
integral torsion.

## 1. General integer row-extension theorem

Let C be a free integral chain complex truncated above degree n, with
adjacent boundaries A:C_n->C_(n-1) and d:C_(n-1)->C_(n-2), so dA=0.
For integer matrices R of shape r by rank(C_n) and S of shape r by k,
define C'_n=C_n plus Z^k, C'_(n-1)=C_(n-1) plus Z^r, and

    D = [[A,0],[R,S]],           d'=[d,0].

Then d'D=0; all lower boundary-square identities are unchanged. This is
an exact chain construction over Z, not an inference from a Gram matrix.
There is a short exact sequence of complexes

    0 -> (Z^k --S--> Z^r) -> C' -> C -> 0.

Consequently there is the exact sequence

    0 -> ker S -> H_n(C') -> H_n(C) --delta--> coker S
      -> H_(n-1)(C') -> H_(n-1)(C) -> 0,
    delta([x]) = [Rx],

and lower homology is unchanged. Here truncation makes H_n(C)=ker A;
there is no old top-boundary quotient being silently ignored. The formula
for delta follows by lifting x to (x,0), whose boundary is (0,Rx).

If an old next boundary has a column b with Ab=0, a lift with the same old
coordinates must be (b,c), and it is a cycle exactly when

    Rb+Sc=0,   equivalently [Rb]=0 in coker S.

This tests an integral lift, not merely a rational one. Applied columnwise
it tests a candidate lifted next matrix; compatibility with further higher
maps would be an additional condition. In an arbitrary CW complex, being
a cellular cycle does not by itself construct a spherical attaching map.
The special K7 receiver below has enough connectivity for a separate
relative-Hurewicz sufficiency argument.

### Explicit CW realization of the row extension

Suppose the old truncated complex is the cellular complex of a connected
CW space X of dimension n>=3, with a chosen vertex and actual based
attaching maps f_j:S^(n-1)->X^(n-1). Set

    Z = X^(n-1) wedge (wedge of r copies of S^(n-1)).

Each new sphere has one new (n-1)-cell attached constantly at the vertex,
so its lower cellular boundary is zero. Let i_a denote its inclusion.
Replace each old n-cell attaching map by the based homotopy sum

    f'_j = f_j + sum_a R_aj i_a,

and attach k additional n-cells by

    g_l = sum_a S_al i_a.

These maps exist concretely: pinch the domain sphere to a finite wedge,
use f_j on the old summand, use degree-R_aj or degree-S_al maps on the
sphere summands, and fold into Z. Negative degrees reverse orientation;
zero summands are omitted. Attaching degrees in old cells remain A, and
in new spheres are exactly R,S, giving D. Based representatives exist
because the old skeleton is connected. This constructs a CW space, not
just a matrix with square-zero boundary.

Old n-cell attaching maps have been changed. The old X need not be a
literal subcomplex of the result; a chain projection to C is not a
cellular embedding. The one-cell sphere structures already fail regularity
(their characteristic maps collapse the entire boundary). Nothing in this
proof supplies a regular polyhedral complex with the same addressed cells
and metric.

## 2. Actual addressed K7 and the unit spring

The pinned native carrier is `theory173-k7-incidence-carrier.json`, SHA256
`3d96cf5ab319e9c80b2405ec4c5351ee852f21a98389e1b36e28ef0d69038011`.
Use the UNFILLED boundary X=partial K7, a 4-sphere, with cells by degree

    (132,330,300,120,20),

and native matrices d3:Z^120->Z^300, A=d4:Z^20->Z^120. The omitted native
5-cell has boundary B=(1,...,1)^t. Original d²=0 is checked in all four
adjacent degrees, and the new computation uses the actual sparse carrier,
not a synthetic surrogate. Exact Smith data reconstruct rank(d3)=101,
rank(A)=19, with all nonzero Smith entries equal to 1. Hence

    ker(A)=Z B,      ker(d3)=image(A) over Z.

The second equality follows because the ranks agree and image(A) is
saturated (all its nonzero Smith divisors are units). This is stronger
than rank equality over Q.

Add three 3-spheres p,q,r and one scalar 4-cell y. Change only the first old
facet attachment by adding degree 1 into r; attach y by p+q-r. Thus

    D = [ A      0 ]
        [ 0      1 ]  p
        [ 0      1 ]  q
        [ e0^t  -1 ]  r,          d3'=[d3,0,0,0].

D has shape 123 by 21. Every relevant boundary-square identity is zero:
d1d2=0, d2d3'=0, d3'D=0. There is no nonzero possible next boundary,
since the two scalar rows imply y=0 for any element of ker D, then
Ax=0 implies x=tB, and the final row gives t=0. Thus rank(D)=21 and
H4=0. Attaching 5-cells by zero cellular boundary is not forbidden; they
are not fillings of the old B, and would introduce new cellular homology.

For H3, S=(1,1,-1)^t is primitive, so coker S is free of rank 2. It has
generators p,r with q=-p+r. The connecting map sends B to r. The row-
extension exact sequence gives

    H3=Z[p],  [q]=-[p],  [r]=0;      H4=0.

All lower homology equals the old boundary's: H0=Z and H1=H2=0. There
are no higher cells. The direct Smith computation gives 21 unit invariants
for D. Torsion of H3 equals torsion of coker D because the quotient of
coker D by H3 is image(d3'), a free subgroup of C2; this independently
checks that no integral torsion has been suppressed.

### The old top filler really is obstructed

The old B, treated as a vector in the new C4, satisfies

    D(B,0) = r,
    D(B,t) = t p + t q + (1-t) r.

No integer, rational, or real t makes the three coordinates vanish.
Therefore the old next boundary cannot be retained, even after arbitrary
scalar correction. This is a nonzero boundary-square obstruction, not
just a comparison of Betti numbers. Since D is injective, no nonzero
multiple of B and no other nonzero next cellular boundary can occur.
An arbitrary positive-definite lower Gram realization of this same
positive-definite 21-state energy must likewise have injective d4. Thus
preserving the old H4 within this exact lower-energy receiver is impossible.

### Homotopy type from the constructed CW space, not from energy

X^3 is 2-connected: attaching the native 4-cells yields S^4 and does not
alter pi1 or pi2. Wedging on 3-spheres and attaching 4-cells still leave
pi1=pi2=0. The constructed Y is therefore 2-connected. Hurewicz gives
pi3(Y)=H3(Y)=Z; represent a generator by h:S^3->Y. The computed integral
homology shows that h is an isomorphism in every homology degree. A
homology isomorphism between simply connected CW spaces is a homotopy
equivalence. Equivalently, the simply connected mapping cone has no
homology; a hypothetical least nonzero homotopy group would contradict
Hurewicz, and CW Whitehead then makes the cone contractible. Hence Y is
homotopy equivalent to S^3. This is a claim about the explicit CW
construction, not about an arbitrary matrix with the same spectrum.

## 3. Exact scalar and spectrum comparison with Theory307

Use unit cell metrics on C3' and C4'. With v=(e0,-1)^t,

    D^t D = diag(A^t A,2) + v v^t.

The two degree-one scalar rows realize scalar energy 2 without an
irrational attaching degree sqrt(2). The final row is exactly the spring
(x0-y)^2. Since there is no next boundary, this is the entire degree 4
Hodge energy, not only a lower part of an undisclosed filled Laplacian.

This is IDENTICALLY Theory307's coupled 21-state matrix, in the same state
coordinates and unit metric. Thus its full scalar characteristic
polynomial, generalized spectrum, and transfer at every regular parameter
agree, not just a few sampled eigenvalues. The independent matrix-derived
characteristic polynomial exactly matches the pinned degree 21 receipt;
the energy determinant is

    50926705949622140928.

The inherited full 21 -> port-complete 11 -> external-minimal 11 reduction
and old hidden degree 10 sidecar therefore apply without change to this
energy. They do not make the 11 retained dense states cellular generators.
For the two external columns E=diag(B,1), direct exact probes at z=1,3
match Theory307. At z=1 the transfer is

    [[36927077860,441176960],
     [441176960,490451159]] / 1912530437.

The symbol B in this external load remains the same addressed vector;
it is no longer a cellular cycle in Y. Spectral-response equality has not
preserved its old topological interpretation.

For positive rational sphere weights a,b,c and integer nonzero spring
degree m, use the same scalar rows and final attaching row m*(e0^t,-1):

    D_m^t diag(I120,a,b,c) D_m
      = diag(A^t A,a+b) + c*m^2*v*v^t.

In particular a=b=c=m=1 is the exact Theory307 receiver. Other a,b>0 with
a+b=2 and c=1 preserve that same energy with unchanged integer boundary.
Changing weights changes the inner product, not the topology. A general
positive state metric G4 produces lower operator G4^-1 D^t G3 D; keeping
the original Theory307 spectrum requires the declared G4=I, not an unrecorded
coordinate or metric substitution. Zero or negative sphere weights are
not positive cell metrics; equality-constraint gluing and an infinite-
coupling limit are outside this construction.

## 4. Hostile: identical energy, different integral torsion

For any nonzero integer m, D_m uses primitive scalar vector
S=(1,1,-m)^t, so coker S is free on p,r with q=-p+m r. Its connecting
map sends B to m r. Therefore

    H4(D_m)=0,         H3(D_m)=Z plus Z/|m|,

with Z/1 omitted. Direct Smith checks for m=2,3,-2 confirm 20 units and
one divisor|m|. Each is an actual CW realization by the degree-m pinch
construction, not a merely asserted realizable chain.

Compare (i) D_1 with spring-cell metric weight m² and (ii) D_m with unit
metric. Both have EXACTLY

    K = diag(A^t A,2) + m²*v*v^t,

in the same 21 state coordinates and unit C4 metric. Their spectra and
all external responses agree, yet the first has H3=Z and the second has
H3=Z plus Z/|m|. At m=2 this proves they cannot be integrally chain-
homotopy equivalent or homotopy equivalent as spaces. Positive metrics
and genuine CW realization do not repair the Gram-to-topology inference.

## 5. Balanced-port control: the exact top-lift guard can pass

Replace e0^t by ell=e0^t-e1^t, keeping m=1 and the scalar rows. Then
ell B=0, so delta(B)=0. The extension has

    H4=Z[(B,0)],       H3=Z²,
    D_ell(B,0)=0.

The direct Smith rank is 20 with all nonzero invariants 1. There is no
torsion. The proposed d5=(B,0) now satisfies the next boundary square
and is primitive. This is also an actual possible CW attaching map,
not just a necessary chain condition: let Z be the 2-connected augmented
3-skeleton and Y_ell be obtained by its 21 four-cell attachments. The pair
(Y_ell,Z) is 3-connected. Relative Hurewicz identifies

    pi4(Y_ell,Z) = H4(Y_ell,Z) = Z^21,

while absolute Hurewicz identifies pi3(Z)=H3(Z). Under these
identifications, the relative-homotopy boundary is the integral attaching
map D_ell into ker(d3'). Exactness of the homotopy sequence therefore
lifts (B,0) to a map S^4->Y_ell. Attaching a 5-cell by such a map realizes
exactly d5=(B,0). It kills H4 and leaves H3=Z². The argument provides
existence, not a canonical lift or proof that the original top attaching
map is literally unchanged.

Thus this control can retain the native top B as a cellular boundary,
but it still does not preserve the homology of the whole native K7 ball.
Moreover adding the 5-cell adds its upper Hodge term d5*d5^t to degree 4
energy. Its filled spectrum is not the unfilled lower-energy spectrum.

## 6. Validation, authority, residuals

The companion module `apoly/theory308_metric.py` validates literal integer
degrees, chain dimensions, original d²=0, and positive rational cell
weights. Its native loader rejects a changed carrier digest. It constructs
the full addressed matrices, computes exact Smith invariants, compares
the full characteristic polynomial and direct transfer probes with Theory307,
and freezes a reproducible receipt. The generic row-extension function
explicitly does not claim to decide arbitrary CW realization.

The 10-test suite passed in 4.206s in the audited runtime:

    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly:/home/ogi-agent/github/poly_complex /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python -m unittest -v apoly.test_theory308_metric

Native replay was necessary input to the new proof and hostile, not a
replay ritual. Tests cover all original boundary squares, new chain
identities, integral Smith groups, scalar-lift impossibility, exact Theory307
energy/characteristic polynomial, weighted-vs-degree torsion, balanced
ports, negative-degree orientation, and rejected fractional/boolean/
irrational attaching data and nonpositive metrics. They check a frozen
receipt exactly when it exists.

Authority: written integral and CW arguments plus exact computations;
not Lean kernel verification. The main agent owns independent review,
integration, and any authoritative publication. The campaign's benchmark,
corpus, and trajectory lanes are outside this bounded packet and are not
claimed as executed here.

Remaining debt and reopening conditions: regular/polyhedral and operadic
realization; interpretation of dense rational reduced states as native
cells; receiver changes that include upper Hodge terms; coefficient or
metric changes; actual geometric embedding/gluing; and explicit rather
than existential balanced 5-cell attaching maps. The successor frontier
is a typed native-realization contract distinguishing integral attaching
maps, cell metrics, spherical upper lifts, and addressed regularity.
