# Theory319 — literal c-to-ic isogeny transport and a Chow/class separator

Baseline `1d72a693f0d4f70f5b0ef6819bb10860c16190ac` (Theory318).
Advisory independently reconstructed written mathematics with exact Sage
function-field checks; main integration alone adjudicates. No atlas changes
or automatic promotions. The present source-only agent is reused openly,
not counted as a fresh blind sentinel. Fresh campaign blind packets were
frozen before this assignment.

## 1. Outcome and exact scope

On Theory318's actual shared native octic fibre, changing the channel root
from c to ic requires a changed degree-two isogeny, not a relabeling of the
old degree-one adapter. We construct that isogeny and check literal maps.
The resulting native cycle-class plane is the old plane, with change of
basis I-G for either one changed side and -2G for both changed sides, where

    G = [[0,-1],[1,0]].

The four-channel expansion holds in rational Chow by actual Poincare
correspondences. Reducing it to the inherited two marked generators is
asserted only in cohomology. This is new constructive transport in a known
native summand, not a new Hodge case or additional independent class.

We retain

    B=Q(zeta8), i=zeta8^2, h=zeta8-zeta8^3, h^2=2,
    s=t=7ih/4, c^2=9ih/4, gamma^2=(8/3)c,
    K=B(c), L=B(gamma), gamma^4=16ih.

The actual native fourfold and correspondences are unchanged:

    X_s,s: x0^8+x1^8-x2^8+x3^8+x4^8-x5^8
              +s x0^4x1^4+s x3^4x4^4=0,
    C_ij=(1/64) Gamma_Psi,* K_average
                    (e_i x e_j x id_T)^* Theta_N.

The complete rational N={(2,2,2,2),(6,6,6,6)} projector, the order64
average, the unlabelled resolved centres, and full rank10836 source-image
theorem are necessary inherited inputs. A one-sided push-pull inverse does
not replace that source-image hypothesis. The pointed elliptic projector
on E:R^2=1+q^4 uses O=(0,1), as fixed in Theory318.

## 2. The two literal isogenies

For any c with c^4=s^2-4 define

    J_c: Y^2=X(X^2+8cX+8(c^2+s)),
    b_c=8(c^2+s),
    Q_c(X,Y)=(X+8c+b_c/X, Y(1-b_c/X^2)).

Direct substitution shows that Q_c lands in

    y^2=x(x^2-16cx+32(c^2-s)).

Its degree is two: the X-coordinate has degree two and its finite kernel
is T_c=(0,0), together with the identity at infinity. Smoothness follows
from c^4=s^2-4 and s^2 !=4. The maps extend from the displayed rational
formulas to morphisms between the smooth projective elliptic curves.

Put r=(1-i)/2 and r'=(1+i)/2. Thus r^2=-i/2 and (r')^2=i/2. Then

    phi:J_c -> J_ic,    phi=(r^2 Q_c,x, r^3 Q_c,y),
    psi:J_ic -> J_c,    psi=((r')^2 Q_ic,x, (r')^3 Q_ic,y).

These are origin-preserving morphisms with

    phi^*(dX/Y)=(1+i)dX/Y,
    psi^*(dX/Y)=(1-i)dX/Y,
    psi phi=[2].                                         (1)

The executable verifies (1) by literal coordinate addition, not merely
degrees or differentials. The reverse composition is also [2]: both maps
are nonconstant, and phi(psi phi)=[2]phi implies the assertion after
surjectivity of phi.

At fixed s, u=s/c^2=7/9 changes to u'=-7/9. The normalized cubics have
j=1728 and j=287496, respectively, from

    j(J_u)=64(5-3u)^3/((1+u)^2(1-u)).

Thus the old identity adapter cannot be reused at the changed branch.
The new supplied map is

    V(x)=x+8+16/(9x), W(x)=1-16/(9x^2),
    u'=-7/9, target=(a,b,c_target)=(-16,512/9,0),
    p=b-a^2/3=-256/9, differential_scalar=1,
    kernel_polynomial=x.                                (2)

The Theory315 validator independently rechecks all of (2).

## 3. Actual native channel sums, including the translation

On the smooth genus-three quotient

    H_s: W_H^2=v^8-2sv^4+s^2-4,

retain the literal native degree16 curve maps of Theory317:

    q_+=v+c/v, q_-=i(v-c/v), Z=W_H/v^2,
    X=2(Z+q_+/-^2)-4c, Y=2q_+/- X.

Write these as f_c,+ and f_c,-. Elliptic addition gives the exact identities

    psi f_ic,+ = f_c,+ - f_c,- + T_c,
    psi f_ic,- = f_c,+ + f_c,- + T_c.                    (3)

The Sage checker verifies (3) in the quadratic function algebra of H_s
using the slope formula on J_c. Dropping T_c fails both literal checks.
For an independent sign check, dX/Y pulls back to

    (v^2-c)dv/W_H,       i(v^2+c)dv/W_H.

Multiplication of the changed differentials by (1-i) gives their difference
and sum. At the point at infinity with W_H/v^4 tending to +1, the old
plus map tends to the identity and the minus map to T_c. This explains
the required translations and prevents a differential-only argument from
quietly identifying unpointed maps.

## 4. The changed composite and its pointed group law

For the old degree-one normalization let k=8/3 and

    e_c,gamma(X,Y)=(Y/(h gamma (X+kc)),
                   ((X+kc)^2+k^2 c^2)/(2 gamma^2 (X+kc))).

For the changed raw map (2), use precisely

    c'=ic, gamma'=(1-i)gamma, (gamma')^4=-(c')^2 p.

The Theory317 general formula

    D=V(X/c')+a/3,
    q=Y W(X/c')/(c' h gamma' D),
    R=c'(D^2-p)/(2(gamma')^2 D)

satisfies the literal equality

    e_new = e_c,gamma psi.                              (4)

Both sides of (4) are checked in each native channel. Choosing (1+i)gamma
instead would add a nontrivial quartic automorphism; that is not the root
choice made here.

Let P be the infinity of E characterized by R/q^2 tending to +1. The old
isomorphism e_c,gamma sends the identity of J_c to P and T_c to O=(0,1).
Moreover 2P=0: the involution (q,R)->(-q,R) fixes O, acts by -1 on its
holomorphic differential and is therefore [-1]; it fixes P. Consequently
e_c,gamma is a group isomorphism followed by translation by P, and the two
translations in (3) cancel after (4). We obtain literal identities in the
elliptic group with origin O:

    e'_+ = e_+ - e_-,      e'_- = e_+ + e_-.             (5)

The matrix on ordered channel columns is

    U=[[1,1],[-1,1]]=I-G,   U^t U=2I, U^2=-2G.         (6)

This is actual changed-isogeny transport on the same native curve, not a
postulated class action between equal-dimensional spaces.

## 5. What lifts to Chow and what is only a class identity

The divisor pi1=Delta_E-[O x E]-[E x O] is the normalized Poincare divisor
on E x E (with the stated diagonal convention). Its biextension property
gives, for any two maps f,g from a smooth curve to E,

    Gamma_(f+g)^t pi1 = Gamma_f^t pi1 + Gamma_g^t pi1

in the divisor Chow group of curve x E. One can see this directly by
pulling the normalized Poincare line bundle along (f+g,id); its line bundle
is the tensor product of the two pullbacks. Thus graph correspondences,
not Betti faithfulness, prove additivity. Theta_N was projected by pi1 in
each elliptic slot, so (5) gives an exact rational Chow identity after the
same K-average and proper Gamma_Psi pushforward:

    C'_(left) = C_++ - C_-+,
    C'_(right)= C_++ - C_+-,
    C'_(both) = C_++ - C_+- - C_-+ + C_--.              (7)

The geometric algebraicity and variance of these operations are inherited
from Theory297/317; blowup pullback is refined/intersection pullback, not
claimed flat. Nothing in (7) treats a class projector as a cycle producer.

Now use the separately proved inherited cohomological relations

    [C_-+]=[C_+-]=g^*[C_++], [C_--]=-[C_++],
    Gram([C_++],g^*[C_++])=4096 I.

On the marked two-class basis, changing one side therefore acts by I-G
and changing both sides by -2G. The new Grams are 8192 I and 16384 I,
matching 4096 d_left d_right I with actual map degrees (2,1)/(1,2)/(2,2).
The determinants are 2 and 4, so the rational plane is unchanged, while
integral saturation is not determined. No additional Hodge rank is claimed.

We have not promoted the inherited two-class reductions to Chow. For
example C'_(both)+2g^*C_++ is an explicit homologically trivial Chow class;
we do not assert that it is zero or nonzero in Chow. The orthogonal
DB-Massey source suggests testing Abel-Jacobi, but on this receiver that
test has an exact obstruction: weak Lefschetz gives H^3(X_s,s,Q)=0, so
J^2 H^3(X_s,s,Q)=0. Every codimension-two homologically trivial cycle has
zero ordinary Abel-Jacobi invariant here. A vanished DB/AJ observer cannot
close the Chow residual; higher invariants or direct rational equivalences
would be needed.

## 6. Field boundary, API and controls

This root change is not an automorphism of L fixing B: c^2=9ih/4 lies in B
and is nonzero, whereas (ic)^2=-c^2. Nonetheless both literal adapters and
their roots lie in the same L, and (6) gives an invertible rational change
of class basis. Theory318's actual trace sufficiency and intersection-degree
necessity therefore retain K=B(c) as the minimal field for any nonzero
class in this plane among intermediate fields of L/B. The zero class is
representable over B. No new Galois action or Chow-generator descent is
asserted.

`apoly/theory319_hodge.py` exposes `fixture()`, `receive_packet(packet)` and
`evidence()`. The strict packet supplies both complete raw certificates,
one of left/right/both, and two canonical rational coordinates. Unknown
metadata, noncanonical fractions, booleans, wrong maps and branch changes
reject; outputs and fixtures are deep-copy isolated. Eight tests pass,
including literal isogeny/addition/composite checks, the dropped-translation
hostile, false fixed-base Galois action, all three native basis/Gram cases,
and unchanged class/Chow authority boundaries.

The code is exact computational evidence; elliptic Poincare additivity,
native source-image geometry and weak Lefschetz are written mathematics,
not new Lean proofs. Broad Hodge gates, uniform10635/complement4072,
integral saturation, effectivity, arbitrary raw-isogeny branches, and actual
vanishing/nonvanishing of the Chow residual remain open.

## Necessary inherited pins (raw-file SHA-256)

```text
bf99e2363e1486cf26720281561b2fa28c5648e2bd158b9027b8428316594104  theory318-hodge.md
a29d0e4eef4197f88caf857f80fb658fd5904e0084f10f22ca876cff5b845fb4  theory317-hodge.md
080135c1a7632b4bf1ce9439fbaebe6a32473a2405735bef9d82d2e55262b28a  theory315-hodge.md
aa178c7bf2053bc2a2373d59ec06e703fafc3f4d77131f724047bbe5a54fe741  theory313-hodge.md
44adf656e3e6dc0262ba3e297e18c8a704e8076a9cd02e9495aa5c1968577524  theory298-geometry.md
11004e88f913fb2f3a21c1193e801188083b2f02b4070ed51ff4f9f5e5d72070  theory297-geometry.md
```

Sources and their audit limits are recorded separately in
`theory319-corpus-hk.md` and `theory319-corpus-hk.json`.
