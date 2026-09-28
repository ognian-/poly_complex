# Theory313 — complete lower moduli in a nonminimal Hom complex

Review-ready advisory packet. The inherited mathematical baseline is
`7c3180e319b03915b24ea2b0dbb0f32ff07733f0`; execution occurred in the campaign's shared worktree. This lane
does not mutate atlas/grammar and `automatic_promotions = 0`. Its contribution
is an actual finite nonminimal comparison with a mandatory binary primitive,
an exact ternary repair, and a retained obstruction after **every** relevant
lower-component variation. The Hom contraction itself is classical linear
homological algebra; no novelty claim is attached to that general device.

## 1. Guards, conventions and scope

Work over Q with finite graded cochain complexes and **supplied, checked**
normalized contractions onto zero-differential cohomology representatives.
The constructive statement is conditional on this data; it is not a theorem
that an arbitrary integral complex admits a split contraction. Use the
Theory296/312 shifted convention

    |sx|=|x|-1,    D=-d,    b2(sx,sy)=(-1)^|x| s(xy).

All tensor operations carry Koszul signs. The finite client is augmented and
strictly unital. Computation is on its reduced shifted augmentation ideal;
f1 extends by f1(1)=1 and higher components extend by zero on unit inputs.
The no-morphism obstruction also excludes non-normalized homogeneous lower
components: their restrictions to the positive triples have exactly the
same equations and full ambiguity. Parameter counts below refer specifically
to normalized augmented components.

The inherited transfer theorem produces the higher operations of
H=H(Lambda_Q(a,b,c,t), dc=ab). The full inherited contraction and sign
recursion are in `theory312-rank-laws.md`; no new source theorem is inferred
from this lane's finite checks. The new all-arity source extension is proved
below. The numerical tests verify the complete finite arity-two/three
equations, not an extrapolation to an arbitrary obstruction tower.

## 2. Tensor and Hom contraction: exact formulas

Let (V,D_V) and (W,D_W) have contractions

    p i=1,   D k+k D=1-e,   e=i p,
    D i=0, p D=0, k i=p k=k²=0.                         (1)

The retract differentials are zero. Degrees of i,p,e are zero; k has degree
-1. On V^tensor n put E=e^tensor n and

    K_n=sum_(j=0)^(n-1) e^tensor j tensor k tensor 1^tensor(n-1-j).  (2)

On homogeneous v1 tensor ... tensor vn, the j-th summand has sign
(-1)^(|v1|+...+|vj|). The tensor differential has the same prefix sign at
each D insertion. Mixed-factor terms in D K_n+K_n D cancel. The remaining
same-factor terms are

    sum_j e^tensor j tensor (1-e) tensor 1^tensor(n-1-j)
      =1-e^tensor n.                                    (3)

This telescoping proves the identity at every finite arity. It also gives
K_n i^tensor n=p^tensor n K_n=K_n²=0 from the side conditions.

Set C_n=Hom(V^tensor n,W) and, for homogeneous U of degree q,

    delta U = D_W U-(-1)^q U D_tensor,
    P U = p_W U i_V^tensor n,
    I theta = i_W theta p_V^tensor n,
    H U = k_W U+(-1)^q e_W U K_n.                        (4)

Then PI=1, delta I=P delta=0 and

    delta H+H delta=1-I P.                              (5)

Proof with signs retained: the k_W part contributes
(D_W k_W+k_W D_W)U=(1-e_W)U; its two U D_tensor terms cancel.
For the second part, the D_W U K_n terms cancel because the sign in
H(delta U) is (-1)^(q+1), leaving
e_W U(K_n D_tensor+D_tensor K_n)=e_W U(1-E). Their sum is
U-e_W U E=U-I P U. No source differential has been set to zero.

For a closed R of degree one,

    R=I P R+delta H R.                                  (6)

Thus delta f=R is solvable **iff** P R=0, with one primitive H R. Every
primitive, with no omitted closed component, is

    f=H R+I theta+delta lambda,                          (7)

where theta ranges over all degree-zero Hom maps on the retract and lambda
over all degree-minus-one maps. Conversely every displayed expression is a
primitive when P R=0. To see exhaustiveness, set z=f-H R: delta z=0 and
z=I Pz+delta Hz. Lambda is not unique; this is a complete parameterization,
not a claim that exact-gauge coordinates are independent.

For a changed representative R'=R+delta t, P R'=P R and any primitive f
transports to f+t. If a preliminary cochain t is prescribed, use
R-delta t and f=t+H(R-delta t) when its projection vanishes. Preserving an
external boundary restriction requires the contraction to operate in its
relative kernel; arbitrary H is **not** asserted to preserve boundary data.
This is the noncontractible replacement for Theory296's acyclic-input
special case: the term I P R is retained rather than silently discarded.

## 3. The entire binary ambiguity and its ternary quotient

Fix f1 satisfying arity one, and a solvable arity-two equation
delta f2=R2. Put f2^0=H R2. For the native client f1=id and the target is
strict. Write B2S for the signed source binary insertion operator on tensor
words. For a homogeneous binary map g of degree q define

    L_q(g)=g B2S-(-1)^q b2T(1 tensor g+g tensor 1).        (8)

The tensor term 1 tensor g carries its additional sign (-1)^(q|x1|).
Then the ternary morphism equation is

    delta f3=R3(f2)=b3S+L_0(f2).                        (9)

The chain-closedness of b2S,b2T and the Leibniz formula for Hom composition
give delta L_q=L_(q+1) delta. For example, delta(g B2S)=delta(g) B2S,
whereas delta(b2T(1 tensor g+g tensor 1)) is minus the corresponding
expression with delta g. Hence an exact binary gauge satisfies

    R3(f2+delta lambda)-R3(f2)=delta L_-1(lambda).       (10)

Its **actual cochain** may change; its projected obstruction does not.
The primitive changes by L_-1(lambda), not by zero.

Every arity-two solution is f2^0+I theta+delta lambda by (7). Consequently
the full obstruction is the affine family

    P R3(f2^0)+A(theta),        A=P L_0 I.               (11)

There exist f2,f3 iff -P R3(f2^0) lies in im A, equivalently its class in
coker A vanishes. Exact boundary gauges have not been excluded; (10)
proves why they disappear from this quotient and supplies their primitive
transport. Once a suitable theta is chosen, f3=H R3(f2) and all its other
solutions are obtained by its own I eta+delta xi. The affine-linear formula
is the ternary fixed-f1 statement; dependence on many lower components at
arbitrary arity can be nonlinear and is not silently linearized.

Closedness in (9) follows either from the arity-three defect identity once
lower equations are solved, or directly here from the supplied source and
target operations. The executable rejects a nonclosed residual rather than
using a cohomological projection as a substitute for that hypothesis.

## 4. A finite nonminimal native receiver, not an ignored summand

Let H be the twelve-dimensional cohomology algebra from Theory312, with
representative masks other than c,ab,ct,abt, in degree order as inherited.
It has Betti ranks (1,3,4,3,1). Its associative product is the projected
exterior product; ac and bc are nonzero degree-two classes.

Adjoin u of degree one and v of degree two. Both native DGAs S and T have
underlying space H direct-sum Q u direct-sum Q v, differential du=v, and
the inherited H products and unit. Products of u,v with positive classes
are zero except

    S: u b=v,
    T: u b=v,   a a=v.                                (12)

All products involving v and a positive element are zero. These are genuine
14-dimensional unital DGA tables. Associativity for the extra products
holds because their value v annihilates positive elements and a positive
H-product cannot be a degree-one generator. Any remaining nonzero triple is
a triple in H, where associativity holds. Leibniz holds on du=v because
v annihilates positive elements and all added products are closed. The unit
cases and d²=0 are immediate. The code exhaustively checks every basis
instance of associativity, Leibniz, unit and differential square for both
DGAs. Neither native algebra is claimed graded commutative: ub=v but bu=0.

Projection p kills u,v and inclusion i retains H. Both complexes have
dh+hd=1-ip for h(v)=u, with the other h-values zero. On their reduced
shifted ideals D(u)=-v and k(v)=-u. Thus b1 is genuinely nonzero in BOTH
source and target, and D_tensor is nonzero. This is not the old b1=0 problem
with an unused pair attached: target aa=v forces a binary primitive, and
ub=v makes that primitive contribute a nonzero ternary exact defect.

### Source with genuine higher operations

For the negative client, keep S's b1,b2 and set, for n>=3,

    b_n^S=i b_n^H p^tensor n,                           (13)

using the inherited transferred operations on H. This is an all-arity
A-infinity source, for the following direct reason. A reduced pure-H input
word has exactly the inherited H identities, because S's multiplication
restricts to that of H. Any higher operation on positive inputs has output
degree at least two: sum |xi|+2-n >=2. If a word contains u or v, an inner
higher operation involving that input is zero; an inner b1 or b2 involving
it either is zero or stays in span(u,v), so any outer higher operation kills
it. The only remaining potential mixed composition is an outer binary
operation with u/v and the output of an inner higher operation. It is zero
because that output has degree at least two, whereas the only extra binary
product requires the degree-one input b. Hence identities involving any
higher operation vanish termwise on mixed words. The remaining identities
are precisely the verified DGA identities for S. Strict unit inputs extend
by the inherited unit cancellation. This proves (13), not merely a finite
arity check. The positive client instead uses S itself with b_n=0 for n>=3.

## 5. Actual equations, full moduli, and controls

Set f1=id on the **entire** nonminimal complex S→T. The arity-two residual
is the single cochain R2(a,a)=v. Formula (4) gives

    f2^0(a,a)=-u,       delta f2^0(a,a)=v.               (14)

All other values of f2^0 vanish. Using (8), the positive strict-source client
has exactly one nonzero ternary residual coordinate:

    R3(a,a,b)=-v,       f3(a,a,b)=u,    delta f3=R3.     (15)

This last equality is checked on **all** basis triples, including noncycle
inputs, and all other f3 values vanish. A rule that declares every nonzero
cochain an obstruction would incorrectly reject this native exact repair.
No uncomputed higher component is claimed constructed by the arity-three
receipt.

For the nonformal source (13), inherited b3H(a,a,b)=ac and
b3H(b,b,a)=-bc instead give

    R3(a,a,b)=ac-v,            R3(b,b,a)=-bc.            (16)

The Hom contraction separates the exact -v from ac; it cannot erase the
cohomological part. The code's lower-component space has 449 raw degree-zero
coordinates on reduced S^tensor2→T. Of these, 255 are independent
cohomological coordinates. Exact elimination gives arity-two linear rank 77,
boundary rank 117, and full affine solution dimension 372=255+117. Thus the
449 raw coordinates are not falsely treated as unrestricted lower choices.
The 538 raw degree-minus-one lambda coordinates are redundant; none are
mistaken for independent cohomology classes.

On the two named triples, only the four distinct f2 slots (a,b),(a,a),(b,a),
(b,b) occur, because their inserted source products all vanish. For any
closed binary variation, each slot value is an arbitrary closed degree-one
vector, hence lies in span(a,b,t); the u coefficient is forced zero by du=v.
Conversely each of these 12 coordinates extends by I to a global homogeneous
closed map. Every other theta coordinate is invisible on these two triples.
Exact gauges vanish there already at f2, since a,b are cycles and there are
no degree-one boundaries, and equation (10) handles their effects elsewhere.

The full relevant projected ambiguity is therefore precisely the inherited
span(at,bt) in each component, of combined rank four. The ac coordinate of
the first triple and bc coordinate of the second annihilate all ambiguity
columns and return (1,-1) on (16). Neither f2 nor f3 can solve the negative
client, with f1=id and this strict target, despite the nonzero target
differential. This is a lower-component-complete obstruction, not one
preferred primitive. Taking the common ambiguity quotient in H² still
retains the two independent ac and -bc classes; no new CE-to-ordered DGA map
or period comparison is asserted.
Every one of the 255 cohomological f2 elementary maps is separately checked
on the detecting pair; the 243 maps outside the named slots contribute zero.

### Noncycle gauge and boundary controls

Take the degree-minus-one binary map lambda(v,a)=a and zero elsewhere.
Then delta lambda(u,a)=-a. This changes the actual R3 cochain on noncycle
inputs; equation (10) is checked exactly and the primitive transports by
L_-1(lambda). The code additionally checks (10) for **all 538 homogeneous
lambda basis maps**, not just this illustrative gauge. A ternary boundary
shift t(a,a,b)=2u changes (16) by delta t=-2v while leaving P R3 unchanged;
its exact repair changes by +2u.

For an odd shifted prefix, D(ac tensor u)=+ac tensor v, not its negative.
All 2,379 tensor basis words in arities one through three satisfy (3).
The generic Hom identity is checked on every elementary map in arities one
through three for a separate three-dimensional nonminimal SDR with odd
cohomological degree. Coefficient booleans/floats, wrong Hom degrees,
broken homotopies and nonclosed residuals are rejected.

## 6. Cross-rank transport, authority and successor

The concrete rank change is from the 13-dimensional reduced nonminimal
complex to its 11-dimensional cohomology retract, and from its 449 raw
binary coordinates to 255 cohomological ones plus explicit exact gauges.
The actual maps P,I,H and (5) prove precisely which lifting obstruction is
preserved. A strict associative quotient or the vanishing of a chosen raw
defect does not promote strict comparison coherence. Conversely a nonzero
raw defect may be exactly repairable, as (15) demonstrates. This is typed
rank transport by chain maps and primitives, not a claim that increasing
an integer rank itself forces associativity, commutativity or formality.

`env-lean/EnvLean/Theory313Hom.lean` kernel-checks the conditional
exactness/projection equivalence, exhaustive primitive decomposition, full
family solvability criterion and primitive transport in additive groups.
It does **not** formalize tensor Koszul signs, the inherited transfer theorem,
the finite native tables or rational elimination. Those have written proofs
and exact computational receipts, with independent review still required.

The strongest successor is a finite arity-four/five obstruction service on
nonminimal complexes which keeps the nonlinear interactions of all lower
cohomology parameters, supplies relative contractions when external boundary
conditions are present, and evaluates named changes of f1. Neither the
fixed-f1 affine ternary theorem nor a finite successful repair proves a
universal strictification algorithm, integral splitting, geometric native
realizability, or convergence of infinite tensor/completed constructions.
