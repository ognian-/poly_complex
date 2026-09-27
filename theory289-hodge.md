# Theory289 — opposite global residue and the actual complex Hodge flag

ADVISORY receiver-local proof for independent reconstruction and main
adjudication. Baseline `a67a2ee947b8f68c9070259f4c5ca86d0bc01d62`;
design in `theory289-hodge-design.md`; `automatic_promotions=0`.
Field C, coefficients Q before complexification, and exactly the
Theory269/286 family and Theory287/288 compact-support nearby marking.

The new opposite-eigenmode period proves, for every sufficiently small
nonzero R, that the COMPLEX span of the specified actual nearby pair has
zero intersection with smooth `F^2`. Two genuine global `F^3` residues
produce its complete rank-two period detector. This sharpens, and does not
retract, Theory288's real-plane exclusion. It does not algebraize any
excluded class or decide the Hodge conjecture for the ambient octic.

## 1. Frozen actual receiver and inherited native maps

Retain literally

    F_T=x0^8+x1^8+T*x0^4*x1^4-x2^8
                   +x3^8+x4^8-T*x3^4*x4^4-x5^8,
    R^8=1-T^2/4,  T(0)=2,  beta^4=-1,
    X={F=0},  F=a^2+(b^4-d^4)^2-q^8-h^8+1.

Theory281 supplies actual compact rational cycles `Gamma_0,Gamma_1` in
THIS X, with `Gamma_1=rho_q*Gamma_0`, `rho_q:q->zeta8 q`, and
`rho_q*^2 Gamma_0=-Gamma_0`. Its direct integrals are

    omega_+=b^2 d^2 q h Res(V/F),  omega_-=q^5 h^5 Res(V/F),
    integral_Gamma0 omega_+=P_+ !=0,
    integral_Gamma0 omega_-=P_- !=0,
    integral_Gamma1 omega_+= i P_+,
    integral_Gamma1 omega_-=-i P_-,                 (1)
    V=da db dd dq dh.

In the fixed inherited residue and chamber orientation,

    P_-=8 Beta(1/4,1/4) Gamma(1/4) Gamma(3/4)^2 Gamma(1/2)
                       /[4096 i Gamma(9/4)].        (2)

Every Gamma argument is positive, so (2) is nonzero; this is an actual
compact-chamber integral, not a scalar guessed from a rank computation.

Let `eta_j=PD_X(Gamma_j)`. Theory288 identifies their actual local compact
transports inside the nearby smooth PROJECTIVE fibre with

    c(R)=sp(j_! eta_0)(R)=PD_X_R(Gamma_0(R)),
    d(R)=sp(j_! eta_1)(R)=PD_X_R(Gamma_1(R)).          (3)

This is its smooth-open specialization/extension-by-zero naturality proof,
not singular-central Poincare duality. For the ACTUAL pair `v_0,v_1`
defined from `z_i=epsilon_delta e[Kbar_i]` in Theory287, that argument gives

    (v_0,v_1)=(c,d) C,  C=[[x,-y],[y,x]],
    x,y in Q,  x^2+y^2>0.                           (4)

Here x,y are uniquely defined by the actual compact-support inverse; no
new basis chosen only by dimension is substituted. Their numerical values
are not needed or computed. Write

    W_Q(R)=span_Q(c,d)=span_Q(v_0,v_1),
    W(R)=W_Q(R) tensor C.

Theory287 makes this a monodromy-invariant rank-two rational local system
on the sufficiently small punctured R-disk. Theory288 checks the literal
global finite action, including preservation of the original mixed term
and the modification centers. Thus W lies in the global rational e-sector.

## 2. The missing opposite mode is itself a global F^3 residue

Keep the projective form Omega and its sign exactly as in Theory288: on
`x1=1`, in order `(x0,x3,x4,x2,x5)`, it is
`dx0 dx3 dx4 dx2 dx5`. The two rational five-forms are

    Theta_+=x1^4 x3^2 x4^2 x2 x5 Omega/F_T^2,
    Theta_-=x2^5 x5^5 Omega/F_T^2,
    w_+=Res(Theta_+),  w_-=Res(Theta_-).             (5)

BOTH numerators have ordinary homogeneous degree10=`2*8-6`. Hence they
are globally defined projective rational forms, and the smooth-projective
residue-filtration theorem gives `w_+,w_- in F^3 H^4_prim(X_R,C)`.
There is no use of that theorem on the singular central fibre or affine X.

The literal global automorphism `rho_q:x2->zeta8 x2` gives

    rho_q^*w_+= i w_+,  rho_q^*w_-=-i w_-.          (6)

For w_- the exponent is SIX, not five: the numerator contributes five
and dx2 contributes one. Both forms are G-invariant and tau-odd. Indeed
the last-coordinate character vectors, ordered `(x3,x4,x2,x5)`, are
`(3,3,2,2)=5(-1,-1,2,2)` and
`(1,1,6,6)=7(-1,-1,2,2)` modulo8, in the annihilator of
`G={2(Q+H)-B-D=0 mod8}`. Thus `e w_+=w_+`, `e w_-=w_-`.

Define `p_+(R)=integral_Gamma0(R) w_+` and similarly `p_-`. Equivariance
of the actual compact transport, or uniqueness of its homology marking,
then gives the exact period matrix

    D(R)=[[p_+(R), i p_+(R)],
          [p_-(R),-i p_-(R)]]                       (7)

with forms as rows and `Gamma_0(R),Gamma_1(R)` as columns. It remains to
prove the second row is actually nonzero on one punctured neighborhood.

## 3. Literal chart, Euler reduction and two nonzero leading coefficients

The actual weighted-blowup chart used for (3) is

    F_R=a^2+b^8+d^8-T(R)b^4 d^4-q^8-h^8+1,
    x1=1,  x0^4=R^4 a-T(R)/2,
    (x3,x4,x2,x5)=R(b,d,q,h),
    x0=beta (T(R)/2-R^4 a)^(1/4).                  (8)

On each fibre `dx0=R^4 da/(4 x0^3)`. Thus substitution in (5) gives
exact rational-form identities near the transported compact cycles:

    Theta_+=R^-2 b^2 d^2 q h V/(4 x0^3 F_R^2),
    Theta_-=R^2 q^5 h^5 V/(4 x0^3 F_R^2).           (9)

For w_- the numerator weight is10, volume weight8 and denominator weight16;
for w_+ the corresponding weights are6,8,16. Neither the projective degree
nor the R-weight can replace the other in this calculation.

Write `H=F-1` and

    Eul=4a partial_a+b partial_b+d partial_d+q partial_q+h partial_h.

If P has weighted degree m, then `Eul(H)=8H`, `div(Eul)=8`, and the exact
identity on the complement is

    d(i_Eul(P V/F))=(m P/F+8 P/F^2)V.               (10)

It follows by integrating on CLOSED compact Leray tubes, with the same
`(2 pi i)^-1` normalization on both sides, that

    Res(P V/F^2)=-(m/8)Res(P V/F)                    (11)

as de Rham classes. Therefore the two reduction coefficients are `-3/4`
and `-5/4`, respectively. Exactness on the complement is what justifies
this step; it is not a pointwise equality of simple residue representatives.

On any fixed compact tubular neighborhood of the inherited cycles,
`F_R=F+O(R^8)` and `x0^-3=beta^-3+O(R^4)`. Smoothness near that compact
set supplies local transport of the cycles AND their Leray tubes. Holomorphic
de Rham periods of this smooth compactly transported family are holomorphic
in R. Consequently (1), (9) and (11) yield

    p_+(R)=R^-2 u_+(R),  u_+(0)=-3 P_+/(16 beta^3),
    p_-(R)=R^2  u_-(R),  u_-(0)=-5 P_-/(16 beta^3), (12)
    u_+(R)=u_+(0)+O(R^4), u_-(R)=u_-(0)+O(R^4).

The u's extend holomorphically across zero and are units after shrinking
one disk. This is the same compact-tube analytic argument used in
Theory288, now applied to the second globally defined form. It asserts no
properness of the entire affine chart. No numerical value of the allowed
radius is claimed.

In particular both p's are nonzero for ALL nonzero R in that disk, and

    det D(R)=-2i p_+(R)p_-(R)
      -> -15i P_+P_-/(128 beta^6) !=0.              (13)

Relative to the actual pair the period matrix is `D(R) C`, so its
determinant is (13) times the nonzero rational factor `x^2+y^2`.

## 4. Complete induced complex filtration on the actual two-plane

The evaluation map using these two genuine global F^3 classes is an
isomorphism

    W(R) -> C^2,
    v |-> (integral_X_R v cup w_+, integral_X_R v cup w_-). (14)

For any smooth projective fourfold,
`F^2 H^4 cup F^3 H^4 subset F^5 H^8=0`.
Every element of `W(R) intersect F^2` therefore lies in the kernel of
(14), which is zero by (13). Thus

    W(R) intersect F^2 H^4(X_R,C)=0.                (15)

Theory288's complex kernel vector `(-i,1)` for its ONE row is not lost:
the second row evaluates it as `-2i p_-(R) !=0`. This is precisely the
new missing test, not a correction of the inherited real statement.

For completeness the entire induced flag on W can be determined. The
global rational e-sector `H_e=eH^4(X_R,Q)` has no `(4,0)` or `(0,4)`.
One direct proof for `(4,0)` uses the degree2 first-pole numerators: after
including differentials, their six positive character entries sum to8;
G-invariance and tau-oddness require the last four entries to be one of

    (7,7,2,2), (5,5,6,6), (3,3,2,2), (1,1,6,6),   (16)

whose sums are18,22,10,14. Even the smallest cannot occur when the other
two entries are positive. Complex conjugation and rationality of e give
the `(0,4)` vanishing. Since W is in H_e, this gives

    W intersect F^p = W  for p<=1,
    W intersect F^p = 0  for p>=2.                  (17)

These are intersection filtrations, not a weight-four Hodge structure on
W. In fact W cannot be a Hodge substructure: a nonzero real weight-four
Hodge structure cannot have both `F^2=0` and its conjugate `bar F^2=0`.
The projections of W to ambient `H^{1,3}` and `H^{3,1}` are both injective,
because their kernels are (15) and its conjugate. Its `H^{2,2}` projection
is NOT computed, nor is the smallest rational Hodge substructure containing
W. The outer projections alone force any such envelope to have dimension
at least4; they do not identify an envelope or make W algebraic.

## 5. Actual annihilator and minimal restricted-period quotient

Let `Q(v,h)=integral_X_R v cup h` and use the flat rational quotient map

    Pi:H_e -> W_Q^vee,  Pi(h)(v)=Q(v,h),
    A=ker Pi=W_Q^perp intersect H_e.                (18)

We suppress the Tate-valued pairing convention in this linear-algebra
notation: as Hodge-valued notation the codomain is
`Hom(W_Q,Q(-4))`, not the untwisted Hodge dual. No pure Hodge structure
on W or this quotient is being asserted. Flatness follows from the actual
flat W and flat cup product. Equations (7), (13) prove surjectivity even
on `F^3 H_e`, so (18) is an ACTUAL quotient, not a hypothesized producer.
Any vector-space period detector of all of W needs rank at least2; these
two residue restrictions attain that minimum. This is minimal detector
rank, not minimal differential order of the global forms.

The full smooth e-sector has Hodge dimensions `(h31,h22,h13)=(6,12,6)`.
To reconstruct this inherited census, at the Fermat member let
`a_j in {1,...,7}`, `sum a_j=8k`, Hodge type `(5-k,k-1)`.
The four choices in (16), together with the congruence on `a0+a1`, give:

    last four sum18: pairs sum6 or14 -> five (2,2), one (1,3);
    last four sum22: pairs sum2 or10 -> one (2,2), five (1,3);
    last four sum10: pairs sum6 or14 -> five (3,1), one (2,2);
    last four sum14: pairs sum2 or10 -> one (3,1), five (2,2).

The finite-group idempotent defines a subvariation over the smooth
T-parameter locus, which is connected and contains the Fermat member;
equivariant Hodge ranks are therefore constant. The ambient hyperplane-square
class is killed by tau-odd projection, so no extra rank-one summand occurs.

Using the resulting dimensions24,18,6 for `F^1,F^2,F^3 H_e`, surjectivity
of Pi on F^3 gives the exact filtered annihilator ranks

    dim F^1 A=22,  dim F^2 A=16,  dim F^3 A=4,
    F^4 A=0.                                       (19)

Thus `Gr_F^(3,2,1) A` has dimensions `(4,12,6)`. In particular this flat
rational annihilator is NOT a Hodge subvariation: those outer dimensions
would have to be conjugate-equal in a pure rational weight-four Hodge
structure. The induced quotient filtration has `F^3=W_Q^vee tensor C`
and `F^4=0`; it is not the filtration of a rational pure weight-four
Hodge quotient. This distinguishes a flat period quotient from a quotient
in the category of polarizable Hodge variations.

## 6. Two-period lattice and the full-extension guard

This calculation also supplies exact local analytic module information.
Let `O=C{R}` and `K=Frac(O)`, and trivialize the dual of the flat actual
W by the rows `ell_+=(1,i)`, `ell_-=(1,-i)`. Its flat extension lattice is

    L=O ell_+ directsum O ell_-.

The O-module generated by the restrictions of the TWO specified global
forms in (5) is, by the unit statement in (12), exactly

    M=O Pi(w_+) + O Pi(w_-)
     =R^-2 O ell_+ directsum R^2 O ell_-.           (20)

Thus its relative elementary orders are `(-2,+2)`, not `(0,0)`, despite
the unit determinant (13). Precisely,

    M intersect L=O ell_+ directsum R^2 O ell_-,
    M+L=R^-2 O ell_+ directsum O ell_-,
    length[L/(M intersect L)]=2,
    length[(M+L)/L]=2.                              (21)

In the frame `Pi(w_+),Pi(w_-)`, the flat quotient connection is diagonal

    (-2 dR/R+d log u_+, 2 dR/R+d log u_-),           (22)

so M is a logarithmic lattice with integer residues `(-2,+2)`. Its
monodromy is trivial. Rescaling these RESTRICTED sections by `R^2,R^-2`
recovers the flat, residue-zero lattice L. This computes the canonical
extension only of the rank-two evaluation quotient's underlying flat
connection. It does NOT compute the full rank24 cohomology extension,
the canonical positions of either global form, or its limiting Hodge
filtration. It is not a two-dimensional global Gauss--Manin subsystem
spanned by `w_+,w_-`: their covariant derivatives may have components in A.

The guard is essential even though both restrictions are now known. In a
constant rank-three flat space with basis `ell_+,ell_-,n` and quotient
killing n, take

    s_+=R^-2 ell_+ + R^-5 n,  s_-=R^2 ell_-.

The entire two-period restriction matrix and its elementary orders agree
with (20), and its rescaled restrictions form L. Nevertheless `R^2 s_+`
still has the pole `R^-3 n` in the full constant extension. A unit quotient
determinant does not remove poles in the period kernel. This is a linear
extension hostile, not a proposed octic Hodge realization.

Accordingly Theory287's limiting-Tate statement is preserved. Resolving
its compatibility with global residue sections requires all relevant
global periods or an equivalent full canonical-extension argument.

## 7. Authority, origin and retained successor frontier

Internal first-origin: starting from the parent-specified opposite-mode
direction, the degree10 global lift of the ALREADY inherited actual
`omega_-` was proposed before corpus access or new computation. The
opposite period, determinant, full intersection flag, exact flat annihilator
and quotient-lattice consequences are receiver-local deductions above.
The residue-filtration input is the inherited smooth-projective theorem;
source verification and finite symbolic verification are separate authority
classes. Root alone may admit any result to the atlas.

After root froze the blind packet
`4ca82e8d4f3a0bf8a4989650c58d20d906a9c880d4f94265dfab5db77a94783b`,
the read-only source challenge checked Heal--Kulkarni--Sertoz,
`2007.13786/source/gauss.tex:163-180` (SHA256
`3d3710c047c820138dbab1cabdd552b8c32cf082f367b4baecc51af1a7c04333`).
Its formula `S_((n+1-ell)d-n-2) -> F^ell` and Jacobian graded quotient
apply at `(n,d,ell)=(4,8,3)` and `(4,8,4)` for the degree10 pole-two and
degree2 pole-one arguments. The smooth projective hypothesis is met only
on the nonzero nearby fibres; no singular/affine application is made.
The source's neural path ranking has no role in mathematical certification.
The global opposite residue, chart calculation, actual-pair determinant
and period quotient are not conclusions imported from that paper.

Virk, `2509.03700v2/source/clemens-schmid.tex:447-449` (whole-file SHA256
`edeec8526b817f759f2eac837b412e958aada30531ca54e5df247f5a3b2e1c4b`),
explicitly distinguishes the marked nearby vector space from its limit
Hodge structure. This supports the guard, not a calculation of either
global canonical extension. The mirror was not changed; exact passage
digests are in `theory289-hodge.json`.

The finite companion verifies projective degrees, literal substitutions,
both differential characters, exact Euler identities, sector census,
determinants, kernels, lattice orders and the hidden-pole hostile. It does
not execute the actual specialization functor, compact tube transport,
holomorphic period theorem, Hodge decomposition, or canonical extension.

Remaining native frontier: determine the global Gauss--Manin closure of
these residue sections; evaluate the omitted periods in A; compute the
smallest rational Hodge envelope of the actual W; and compute the FULL
canonical-extension/limiting-filtration comparison. None is inferred from
the rank-two quotient. The actual named smooth pair is now excluded over
C from F^2; seeking algebraic representatives for that pair is not an
open branch of this campaign.
