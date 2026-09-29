# Theory325 relative AW / coherent projection independent review

Reviewer `/root/t325_blind_geometry`, after its own Hodge work and the
RDIC review. Baseline `c9a958f1e9db27dd32656d8d73c841dfdacd670d`.
No reviewed file was edited; this is mathematical advice, not promotion.
`automatic_promotions=0`.

## Exact reviewed inputs

| File | SHA256 |
|---|---|
| `theory325-fold.md` | `5de0fb64bbaab750b478f821dcb5dccac3a9f7c02e693a3252dc74464d274f21` |
| `apoly/theory325_fold.py` | `9cf08499867a174881cc6697fc512592e80d28f34a4d7dd53611527130ff6f36` |
| `apoly/test_theory325_fold.py` | `1f45b812a8b3de41af2c779ded556b28837db996240aa96e6485733f091be339` |
| `theory325-fold.json` | `ccf651cd62eaa01fdabbbba2d9ce4fc75a0a26d29c1dda5d81d5a26f8e6ebf17` |
| `theory324-fold.md` | `e2c339bd55eac786d95ce2ffa13ef81a447644546a878f4cf7632bf8d3703bf5` |
| `apoly/theory324_fold.py` | `bc6cb2822f5cf234b6cb8a331ef9a08f2e693178b55fd4c32cded0369747d7a2` |

The inherited contraction was read as a necessary proof dependency. Its
previous source interpretations remain scoped; no old full test suite,
external paper search, or corpus replay was undertaken. After the initial
independent reconstruction the author also supplied direct algebraic
expansions for the all-arity SDR/coalgebra argument; these were checked,
not counted as an independent source or a separate mathematical family.

## Findings

**Actual product and strictness.** The ordered Cech sign is correct:
`a0*g=-b`, `g*ai=b`. For the right cone, differentiating the second
component `b*f(a')` gives
`f(a)f(a')-db*f(a')+(-1)^|a| b*f(da')`, exactly the two Leibniz terms.
The result is nonunital and noncommutative, which is essential: in B,
`e*c0=0` but `c0*e=c0`, so differentiating `e^2=e` is consistent with
`de=c0+ci`. The strict finite inclusion respects every indicated product.
The kernel-to-cone DGA map realizes the relative product by the actual
restriction short exact sequence, while its naive weight filtration is
explicitly not promoted to a mixed comparison.

The stronger projection obstruction is valid for every rational q.
`f0*b[-1]=b[-1]` forces q=1, while `b[-1]*fi=b[-1]` forces q=0.
Thus even the endpoint gauges fail strict multiplicativity; this really
strengthens, without contradicting, the blind idempotent necessary test.

**Suspension and all-arity signs.** With `|sa|=|a|-1`, the conventions
`b1(sa)=-sda`, `b2(sa,sb)=(-1)^|a|s(ab)` and `h(sa)=-sH(a)` are mutually
consistent. The tensor-prefix Koszul sign in the code matches them. On
the explicit word `(sg[0],sf0[0])`, the length-one component is
`-q(1-q)se`, giving the displayed -1/4 at q=1/2. The unary gauge
homotopy is `(q-p)se=-sT_(p,q)(g[0])`, not the opposite sign.

The all-arity claim has an algebraic justification independent of the
bounded test census: every delta=b2 lowers tensor length. Thus all inverse
series are finite on any word. Abbreviate the tensor homotopy by h and
write

    H=h-h*delta*H, P=p-p*delta*H, D=d+delta.

Strictness of I gives `h*delta*i=0`. Expanding the contraction error
`E=D*H+H*D-(1-i*P)` using `dh+hd=1-ip` gives `E=-h*delta*E`.
Lengthwise invertibility therefore forces E=0. The side conditions follow
from `R*h=h`, `R*i=i`, where `R=(1+delta*h)^-1`; commuting D with E=0
and using injectivity of i gives the chain-map relation for P. Hence
higher transferred operations on B vanish for the stated reason (strict
I), not because P were incorrectly assumed strict.

The extra coalgebra step also checks. Put

    M=(h tensor 1+ip tensor h)*(delta tensor 1+1 tensor delta).

Deconcatenation and the recursion for H give
`(1+M)Delta(H)=(h tensor 1+ip tensor h)Delta`. The candidate
`(H tensor 1+iP tensor H)Delta` satisfies the same equation: its M-image
is

    (h delta H tensor 1 + ip delta H tensor h
                         + iP tensor h delta H)Delta.

The plus sign in the middle term comes from multiplying two degree-odd
tensor factors. Substituting `h delta H=h-H` and `iP=ip-ip delta H`
proves the assertion by lengthwise invertibility. Applying the recursion
for P then gives `Delta P=(P tensor P)Delta`. This verifies an actual
coalgebra SDR, not merely a unary chain contraction.

**Gauge coherences.** The definition `K_pq=-P_p H_q` gives
`dK+Kd=P_q-P_p` and its coproduct has the stated orientation
`K tensor P_p+P_q tensor K`, with the odd sign on the second tensor
action. For `C(q0,...,qk)=(-1)^k P_q0 H_q1...H_qk`, applying the Hom
differential produces the alternating omitted-vertex faces; terms with
`H_q i` vanish. Adjacent repeated gauges vanish by `P_q H_q=H_q^2=0`.
The text correctly distinguishes all-dimensional bar-chain coherence
from the specifically proved dimension-one coalgebra homotopy, and does
not advertise an unconstructed categorical universal property.

**Filtration and log receiver.** Boundary products preserve shifted W
because a nonzero product contains at most one boundary factor. The
retained acyclic pair is never discarded. Tensor h/i/p and multiplication
preserve the advertised additive F/W inequalities; lowering tensor length
also respects the displayed shifted bar-weight inequality. These claims
are narrower than a full mixed-Hodge/E-infinity bar enhancement.

The relative/log action has the correct exponent and sign:
`g[0]*dlog(z)=b[-1]`. It is a right DG-module action (d commutes with
right multiplication by the closed degree-one element), not a claim
that this is an internal B multiplication. In B, c0 and ci act to v and
-v, so `(1-q)c0-q ci` acts to v for every q. The period pairing is
`1*(2*pi*i)=2*pi*i`, and the complex weight of the degree-one log
generator is 1 rather than its cohomological weight2. The explicitly
displayed failure `(e*c0)*ell != e*(c0*ell)` correctly preserves the
module versus algebra-extension distinction.

## Checks and disposition

`PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=apoly python3 apoly/test_theory325_fold.py -v`
passed all ten tests. The service's 712-word check is exhaustive only
through arity3, with its higher deterministic bound stated accurately.

A separate fresh deterministic probe used seed325, alphabet
`g[7],g[-9],f0[2],fi[-3],a0[1],ai[-4],b[-1],c0`, gauges
`(-3/7,4/9,5/11,7/13)`, and twelve words of each length2 through6.
All sixty checked words satisfied the bar projection chain and coalgebra
identities and the degree-three simplex boundary identity. This is a
bounded cross-check, not proof by randomized samples or exhaustive search.

No mathematical correction was identified. The review supports the
actual noncommutative relative AW model, strict inclusion, coherent
projections and the relative/log pairing within their stated receiver.
It does not create an old-real-carrier algebraization, commutative or
E-infinity enhancement, full multiplicative singular-Betti comparison,
or native categorical-Kahler arrow. All standing hard gates remain open.
