# Theory318 — actual signed channel permutation below the c-fixing field

Advisory written proof with executable function-field checks. Baseline
`bd5b584933c11071ea4db19db7654c45ce461434`; automatic_promotions=0.
This advances the native octic receiver, not the normalized product alone.

## 1. Outcome

For the shared degree-one native pilot, the two-dimensional marked cycle
class plane is realizable over the degree-eight field K=B(c), but no nonzero
class in that plane is representable by a rational B-cycle, where

    B=Q(zeta8), i=zeta8², h=zeta8-zeta8³, h²=2,
    s=7ih/4, c²=9ih/4, gamma²=(8/3)c,
    L=B(gamma), gamma⁴=16ih.                              (1)

The missing transport below the c-fixing base is now supplied by actual
curve and elliptic maps. The generator sigma(gamma)=i gamma of Gal(L/B)
sends c to −c and acts by −I on the **native** two-class plane. Its square
fixes that plane. Therefore K, not B, is its minimal nonzero class field
among intermediate fields of L/B. The original Chow generators are not
asserted to descend, and a zero-class trace is not declared zero in Chow.

This is an exact obstruction to further descent on this named pilot, not
an obstruction to every branch family or a global Hodge claim.

## 2. Actual branch transport, including the necessary return sign

Keep the literal Theory317 maps from the same native curve

    C_s: x⁸+y⁸+s x⁴y⁴=z⁸,
    v=z²/(xy), W=x⁴/y⁴-y⁴/x⁴, Z=W/v²,
    q+=v+c/v, q−=i(v-c/v),
    X=2(Z+q±²)-4c, Y=2q±X.

Each lands in J_s^c: Y²=X(X²+8cX+8(c²+s)). The holomorphic involution
tau(x,y,z)=(y,x,z) of C_s fixes v and negates W. Direct substitution gives

    f[-c,+] tau = phi+ f[c,−],   phi+(X,Y)=(-X,+iY),
    f[-c,−] tau = phi− f[c,+],   phi−(X,Y)=(-X,−iY).       (2)

Both phi± really map J_s^c to J_s^(-c). The asymmetry of their Y signs is
essential. For example X[-c,−]tau=−X[c,+], while its q-coordinate is
i q[c,+], hence Y[-c,−]tau=−iY[c,+], not +iY[c,+]. The exact checker
retains the wrong-return-sign hostile.

The raw degree-one normalized adapter is V(x)=x, W_map(x)=1, a=8,
p=−64/9, u=7/9; it is revalidated as a supplied rational-function map.
Writing k=8/3, its actual quartic composite is

    e[c,gamma](X,Y)=(q,R),
    q=Y/(h gamma (X+kc)),
    R=((X+kc)²+k²c²)/(2 gamma² (X+kc)),
    R²=1+q⁴.                                            (3)

The change c→−c, gamma→i gamma in (3), combined with (2), gives literal
equalities of maps to E: R²=1+q⁴:

    e[-c,i gamma,+] tau = alpha2 e[c,gamma,−],
    e[-c,i gamma,−] tau = e[c,gamma,+],
    alpha2(q,R)=(-q,R).                                  (4)

The same calculation of (4) applies to any fixed raw adapter of Theory317
when its constants are unchanged and gamma is transported to i gamma;
the executable service deliberately restricts to (1) and the displayed
degree-one map. A c→ic change would alter u and is not smuggled into (4).

## 3. From literal maps to the signed H1 channel rotation

The maps factor through the smooth genus-three hyperelliptic curve

    H_s: W²=v⁸-2s v⁴+s²-4.

Its polynomial has no repeated roots: a common root with its derivative
would have v=0 or v⁴=s, giving respectively s²-4 or −4, both nonzero.
The involution (v,W)→(v,−W) acts by −1 on its holomorphic differential
basis dv/W, v dv/W, v² dv/W, and therefore by −1 on its rational H1.
Consequently tau acts as −1 on every H1 image of the maps in (4).
Likewise alpha2 acts as −1 on H1(E), as seen from dq/R.

For every a in H1(E;Q), (4) therefore implies

    e[sigma,+]^* a = e[−]^* a,
    e[sigma,−]^* a = −e[+]^* a.                          (5)

Thus columns in the ordered channel basis (+,−) transform by

    J=[[0,-1],[1,0]], J²=−I, J⁴=I.                       (6)

This derives the branch matrix from the actual maps and the hyperelliptic
involution. It is not an assumed identification of equal-rank images.

## 4. Why this covariance reaches the actual native classes

Retain the actual Theta_N, the rational complete surface-character
projector N={(2,2,2,2),(6,6,6,6)}, order64 average K_average, and resolved
degree64 correspondence Gamma_Psi. On the shared s=t fibre define

    Z_ij=K_average (e_i x e_j x id_T)^*Theta_N,
    C_ij=(1/64) Gamma_Psi,* Z_ij.                         (7)

All this geometry is defined over B, not merely over K: s is in B;
zeta8 and h are in B; the Fermat elliptic map constructing Theta_N needs
the coefficient a²=h, not a new eighth root as an independent coefficient.
Fix explicitly the quartic origin O=(q,R)=(0,1), which is Q-rational.
Use the pointed projector pi1=Delta_E-[O x E]-[E x O] on each elliptic
slot in constructing Theta_N. These projectors are therefore B-defined;
this fixes an otherwise unspecified origin in the inherited presentation.
Reconstruct Theta_N with this choice. Its H1 x H1 component, and hence
the complete projected cycle class used here, is unchanged from the
inherited one: a change of origin changes the Chow representative but
not the H1 projector on cohomology. No equality of those representatives
in Chow is asserted. The surface group actions, g, and their complete
rational projectors are B-defined. The unlabelled resolution centres are the B-defined ideals and
unions in Theory297. Its smooth-variety pullbacks are intersection/graph
pullbacks, not a claim that the blowup is flat.

The necessary inherited source-image theorem is retained: the degree64
identity first gives injectivity of Gamma_Psi^* on the nonzero-pair native
receiver, and the separate rank10836 equality with the **entire** invariant
source receiver gives surjectivity there. This is why each Z_ij in (7)
returns to an actual native class. A one-sided inverse alone would not do.

Theory313/315 gives the cohomological channel relations and native Gram

    [C_−+]=[C_+−]=g^*[C_++], [C_−−]=−[C_++],
    Gram([C_++],g^*[C_++])=4096 I_2.                     (8)

Apply sigma to the actual algebraic cycles in (7). Since their remaining
correspondences are B-defined, (5) in both elliptic slots and (8) give

    [sigma C_++]=[C_−−]=−[C_++],
    [sigma g^*C_++]=−g^*[C_++].                          (9)

This is equality of classes of actual conjugate cycles. It does not posit
a canonical action of every field automorphism on all Betti cohomology.

## 5. Minimal field: actual trace sufficiency and intersection necessity

The element ih is not a square in B. Since i is already a square in B,
this reduces to h not being a square. In Q(h), neither h nor −h can be a
square because each has norm −2. If (x+iy)²=h with x,y in Q(h), its
imaginary part forces xy=0, reducing to those two impossible cases.
Hence 16ih is nonsquare in B. Because B contains i, X⁴−16ih is irreducible:
if a root had degree two, a quadratic factorization of X⁴−a would either
make a a square or make −4a a fourth power; the latter also makes a a
square when i belongs to B. A linear factor does so as well. Thus [L:B]=4,
with the four automorphisms gamma→i^a gamma. The executable checker
independently verifies irreducibility and the four literal automorphisms.

The fixed field of sigma² is K=B(gamma²)=B(c), of degree two over B.
For any rational combination V=aC_+++b g^*C_++, its K-cycle representative

    D_K=(pi_LK)_* V/2                                   (10)

has class V after pullback: sigma² fixes that class by (9). This is a
proper trace of actual cycles, not a projector substituted for a cycle.

Conversely, suppose a B-defined rational cycle D represents a nonzero
class v in this plane. Since D and the intersection-degree construction
are B-defined, deg(D.C_++)=deg(D.sigma C_++). By (9), this is its own
negative. The same applies to g^*C_++. Hence both pairings vanish. The
nondegenerate Gram (8) forces v=0, a contradiction. The cyclic degree-four
extension has only B,K,L as intermediate fields, so K is minimal for every
nonzero class in this plane. The zero vector remains representable over B.

## 6. API, checks, source scope and remaining debt

`apoly/theory318_hodge.py` provides `fixture()`, `receive_packet(packet)`
and `evidence()`. Exact fields are schema/coefficient/receiver, the raw map
certificate, branch_power in {0,1,2,3}, and two canonical rational class
coordinates. The receiver rechecks the supplied degree-one map, constructs
the B/L fields, verifies native curve equations and all four composite/map
identities in the quadratic function algebra, and computes the signed
channel/class actions. Unknown metadata, wrong raw branches, noncanonical
coefficients, Boolean phases and forged derived conclusions reject.
Returned packets are deep-copy isolated.

Seven tests passed using the repository Sage wrapper. The field/function
arithmetic is exact computational evidence. The map-to-H1 argument,
inherited native correspondence hypotheses and intersection-degree proof
remain written mathematics, not a new Lean theorem. The field/minimality
result is scoped to intermediate fields of the supplied L/B.

The post-blind source/adapter role used the mirrored Kimura source for the
parallel supported-geometry receiver; it supplies no branch-descent theorem.
This branch result was derived directly from the existing literal maps.
No source proximity or general affine trace-test result is imported.

Remaining debt: c→ic or genuinely changed raw-isogeny branches, mixed-degree
descent below their parameter field, original Chow-generator equality,
integral saturation, effectivity, absolute filtered periods, and arbitrary
Hodge-cycle production. Broad Hodge benchmark gates remain open.

## Necessary inherited pins (raw-file SHA-256)

```text
11004e88f913fb2f3a21c1193e801188083b2f02b4070ed51ff4f9f5e5d72070  theory297-geometry.md
44adf656e3e6dc0262ba3e297e18c8a704e8076a9cd02e9495aa5c1968577524  theory298-geometry.md
aa178c7bf2053bc2a2373d59ec06e703fafc3f4d77131f724047bbe5a54fe741  theory313-hodge.md
080135c1a7632b4bf1ce9439fbaebe6a32473a2405735bef9d82d2e55262b28a  theory315-hodge.md
a29d0e4eef4197f88caf857f80fb658fd5904e0084f10f22ca876cff5b845fb4  theory317-hodge.md
```
