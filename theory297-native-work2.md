# Theory297 Work2 — literal normalization and the integral half-period

Advisory receiver-local derivation at baseline
`2f35de45688e7b3626891f539dc7034583c61316`. No atlas mutation;
`automatic_promotions=0`. The coefficients are integral, the base field is
the inherited subfield of C, and all cycle coordinates below are rational.
The direct route is used: no integral cubical/simplicial product theorem is
claimed. In particular the derived Tor class is not replaced by a rational
pairing or a homology-ring assertion.

## 1. An explicit normalized representative

Use the repository boundary convention
`d=sum_i (-1)^(i-1)(partial_i^0-partial_i^infinity)` and put

    f(t)=((t+1)/(t-1))^2, eta=[-1], C=(t,f(t)),
    T=C eta+eta C, C'=C-2(eta x cube),
    E=(-1,y,(1-y)/(1+y)),
    Z=C eta+eta C-2(eta x cube x eta)-2(eta x eta x cube)+2E.

Every curve means its closure in the indicated open cube, with coordinate
1 removed. The two displayed products with a free cube are integral
degeneracies. On C only `partial_2^0 C=2eta` survives: the points t=0,infinity
have the other coordinate 1, and the pole t=1 is itself excluded. Thus C'
has all zero faces zero and only `partial_2^infinity C'=-2eta`.

For T'=C'eta+eta C', its two nonzero faces are

    partial_2^infinity T'=-2(eta,eta),
    partial_3^infinity T'=-2(eta,eta).

For E, the only faces are

    partial_2^infinity E=(eta,eta),
    partial_3^infinity E=(eta,eta).

At y=0 the third coordinate is 1; at y=1 the second coordinate is 1.
All further faces of these remaining points are empty. Consequently every
individual zero and infinity face of Z=T'+2E vanishes, not merely their
alternating sum. Z is an actual normalized integral cycle.

Here is why Z represents the SAME integral class as T. In the zero-face
normalized complex take the connection

    q(y,z)=yz/(y+z-1),
    h^1(x,y,z,w)=(x,q(y,z),w), H^1=-(h^1)^*.

The degree-three normalization formula of Li, Theorem 2.6, is
`phi(T')=T'-(partial_2^infinity T')(x,q(y,z))`, since its first infinity
face is zero. The pullback of (eta,eta) is exactly E, because
`q(y,z)=-1` is `yz+y+z-1=0`. Hence phi(T')=Z. Li uses the opposite overall
boundary sign; with our d, the same homotopy reads

    Z-T'=d H^1(T')=2E.

No division by 2 is taken. The connection pullbacks are integral admissible
four-chains on this zero-face normalized domain. Equivalently this is the
explicit instance of the connection homotopy used in that theorem.

The boundary equality can also be checked without invoking the general
normalization formula. For Q=(h^1)^*T' the only nonzero infinity faces are
`partial_2 Q=T'`, `partial_3 Q=T'`, `partial_4 Q=-2E`; all its zero faces
and its first infinity face vanish. Hence `dQ=T'-T'-2E=-2E` and
`d(-Q)=2E`. The connection is multiplication in affine cube coordinates
z/(z-1); its restrictions to coordinate faces either retain a free
coordinate or impose the corresponding old face. Checking these cases
shows proper intersection for these displayed components and all their
iterated faces. This is an actual integral four-chain homotopy, not a
formal equality only after rationalization.

## 2. Current normalization: an explicit source inconsistency is not hidden

The source is Muxi Li, *Integral Regulators for Higher Chow Complexes*,
SIGMA 14 (2018), 118,
[published paper](https://sigma-journal.com/2018/118/sigma18-118.pdf).
The mirrored v2 TeX is pinned in the companion JSON. Sections 2.3, 4, and
6--7 supply integral normalization, sufficiently small independent cuts,
and the integral perturbation homotopies needed to descend to higher Chow
homology. These are source theorem inputs, not numerical checks.

There is a literal inconsistency in the displayed expanded formula in
Section 5.3: its coefficient is printed
`(-1)^(k choose 2)(2pi i)^k`. At n=1 that puts an extra 2pi i on log(z),
contradicting both Section 5.2 and the elementary triple in Section 6.1.
We do NOT use that expanded display or silently quote a corrected version.

Instead define the current by the ordered cup of the actual elementary
triples from Section 6.1,

    r_i=(2pi i T_i, dlog z_i, log^(epsilon_i) z_i),
    (a,b,c) cup (A,B,C)=(a intersect A,b wedge B,
                         c wedge B+(-1)^degree(a) delta_a C).

The Section 5.1 product is associative and its differential is a graded
derivation. Multiplying three triples therefore DERIVES

    R3 = log^epsilon1(z1) dlog z2 wedge dlog z3
         -2pi i delta_T1 log^epsilon2(z2) dlog z3
         +(2pi i)^2 delta_(T1 intersect T2) log^epsilon3(z3).

This also reconstructs the requisite integral identities: the elementary
identity `d log^epsilon z=dlog z-2pi i delta_T` gives the face differential
by Leibniz; replacing one r_i at a time by its integral cut-sector homotopy
gives the telescoping homotopy. On normalized chains only the last face
survives, so deleting its last cut parameter matches the lower-degree map.
These are exactly the elementary identities used in Section 6; all
integral-current components are retained. Together with the source's union
of good-position normalized subcomplexes, the reconstructed product currents
define the integral homology map. For a point, p=2,n=3, the scalar is
`(-2pi i)^(-1) integral R3`, taken modulo `(2pi i)^2 Z`.

More explicitly, with Delta_i the elementary zero-minus-infinity face
current, `D r_i=-2pi i Delta_i`. The differential of the ordered n-fold
product is therefore `-2pi i sum_i (-1)^(i-1) Delta_i` times the omitted
product. Scaling by `q_n=(-2pi i)^(p-n)` gives
`q_n(-2pi i)=q_(n-1)`, exactly our repository boundary convention. This
fixes the chain-map sign in every degree, including the degree-four
boundaries needed to detect a degree-three torsion class. The cut-sector
homotopy is the signed telescoping sum with one degree-zero sector factor;
the same Leibniz calculation gives the chain homotopy. We use the
source's geometric smallness/union theorem, not its inconsistent expanded
coefficient display, at this step.

Only the overall orientation sign of this scalar is immaterial below;
an extra factor 2pi i would NOT be immaterial. This is why the source
normalization check is included explicitly.

## 3. Good position and a single transverse cut intersection

Take `0<epsilon_i<pi/4`, with the source's successive smallness conditions.
Every component of Z other than C eta has z1=-1. Since the first perturbed
cut has argument pi-epsilon1, it misses all those components. Their first
current term is also zero: the two meromorphic differentials are on one
complex curve, so their wedge is identically zero. Thus they contribute
zero, including both degeneracies and the normalization correction 2E.

On C eta, dlog z3=0, so only the LAST term of R3 can contribute.
Write a=epsilon1, b=epsilon2 and parametrize its first cut by

    t=-r exp(-i a), r>0, w=(t+1)/(t-1).

A direct calculation gives

    Re w=(r^2-1)/|t-1|^2,
    Im w=-2r sin(a)/|t-1|^2 <0.

The second cut, `arg(w^2)=pi-b`, therefore selects the unique lower-half-plane
angle `arg(w)=-(pi+b)/2`. Its equation is

    r^2+2r sin(a)tan(b/2)-1=0.

Set c=sin(a)tan(b/2)>0. There is exactly one positive root,
`r=sqrt(1+c^2)-c`, lying strictly between 0 and 1. The derivative at that
root is `2sqrt(1+c^2)>0`, so the intersection is transverse and has oriented
multiplicity +1 or -1, never 0 or 2. It is away from t=0,1,-1,infinity.
No coordinate equals the removed value 1. The third coordinate -1 misses
its own perturbed cut. Consequently the triple-cut intersection is empty.
Intersections of the first cut with the only nonempty algebraic faces are
empty as well: those faces have first coordinate -1. This verifies the
good-position conditions for every sufficiently small hierarchical choice,
not just one numerically chosen triple.

On the chosen branch, `log^epsilon3(-1)=-pi i`. The only contribution to the
normalized point regulator is accordingly

    [(-2pi i)^(-1) (2pi i)^2 (-pi i)] / (2pi i)^2
        = 1/2 modulo Z,

up to the harmless overall sign. Thus the ACTUAL normalized representative
Z, and hence T, has nonzero integral regulator of exact order two.

The inherited identity `d(-CC)=2T` supplies the upper bound, so

    [T] has exact order 2.

Using only the inherited native geometric retraction identifying the orders
of W and T, this gives the same exact order for W in that named receiver.
This is not an arbitrary native-filler theorem or a universal regulator
product theorem. The full integral cubical/simplicial derived product square
remains unproved and is unnecessary for this particular calculation.

## 4. Failed direct triangulation retained as a hostile control

Under the affine cube coordinate x=z/(z-1), C has equation
`4x(x-1)y-(2x-1)^2=0`. Pull back the ACTUAL bounding chain CC along the
full diagonal edge of a staircase triangulation of the four-cube. Its two
equations coincide and reduce to

    4r^3-8r^2+4r-1=0.

This polynomial has roots over C, none at r=0 or 1. A codimension-two cycle
should meet a one-dimensional simplex edge in the empty set. Instead CC
has this nonempty intersection. Thus a raw simplex-triangulation pullback
does not define the integral comparison on even this small chain packet.
The direct normalization above genuinely resolves a needed domain issue;
one cannot regard a formal shuffle identity as an admissible comparison.

## 5. Authority and falsifiers

The normalized face table, unique-cut calculation and integral-period
calculation are written local proofs. The source inputs and its inconsistent
expanded display are separately identified. The companion exact checks test
face cancellation, rational connection identities and polynomial controls;
they do not numerically integrate a current or prove the source theorem.
Reopen if the inherited base does not embed in C, the literal C or eta is
changed, the integral normalized model is changed, or the W-to-T retraction
does not identify the receiver under discussion. Independent reconstruction
is required before main-agent promotion.
