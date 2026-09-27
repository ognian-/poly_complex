# Theory288 — native principal towers and an exact conormal presentation

Advisory receiver-local mathematics at baseline
`d1f3f9f7a3e9fc6a0ce5845c44e198d4af49c250`; design frozen in
`theory288-solid-design.md`. Main alone adjudicates; `automatic_promotions=0`.

## 1. Receiver, variance, and theorem boundary

Throughout this packet, `A=E1`, `I=I1`, `F=k(omega)`, and

    L=Frac(Z2[[t]][1/t]), H=Q2((t)),
    T=Frac(Z[omega][1/(1-omega)][[t]][1/t]).

Use the ACTUAL Theory285 specified Psi, the native normal form
`eta:L tensor_F T -> A`, `ell tensor u |-> ell Psi(u)`, and

    H=L+T, L intersect T=F,
    Psi(x)ell=Psi(x ell), Psi(u)Psi(x)=Psi(ux),
    Psi|L=id, chi Psi=id_H                 (ell in L,u in T,x in H).

Thus `chi:A->H` is the admitted augmentation and `I=ker chi`. Keep the
bounded-projective native-duality, strict cochain/counit comparison,
compactness, common Laurent lower bound and integral conjugate-branch
guards unchanged. We do not construct another field embedding or native
realization. Theory287 proves that for every `h in T minus F` and
`s in L minus F`, the actual `c=[Psi(h),s]` is regular on both sides.
In particular this applies to the SPECIFIED Theory286 infinite-series
witness. It is a nonunit since `chi(c)=0`. Each positive power is regular.

All modules, tensor products, projective resolutions, Tor and Ext BELOW
are ORDINARY ALGEBRAIC modules over this actual ring A. Their ring is
native; their category is not silently changed to solid modules. Write

    B_n = A/Ac^n       (LEFT A-module),
    C_n = A/c^n A      (RIGHT A-module), n>=1.

Neither one-sided ideal is asserted two-sided, and B_n,C_n are not asserted
quotient algebras. We prove strict principal towers, complete length-one
Tor/Ext calculations with their transition maps, explicit nonsplit native
extensions, and a choice-independent native presentation of I/I². The
dimension/nonvanishing of that presented conormal remains undetermined.

## 2. Strict principal towers and finite free resolutions

Right multiplication `R_(c^n):a|->a c^n` is LEFT A-linear and injective.
Left multiplication `L_(c^n):a|->c^n a` is RIGHT A-linear and injective.
Consequently there are actual free resolutions

    0 -> A --R_(c^n)--> A -> B_n -> 0,                    (1)
    0 -> A --L_(c^n)--> A -> C_n -> 0.                    (2)

They are not resolutions in the opposite variance. Since `Ac^n,c^nA`
lie in I, their quotient modules are nonzero.

Every containment `Ac^(n+1) subset Ac^n` is strict. Equality would give
`c^n=a c^(n+1)`, hence `(1-ac)c^n=0`. Right regularity implies `ac=1`,
contradicting chi. Similarly equality `c^(n+1)A=c^n A` would give
`c^n(1-ca)=0` and then `ca=1`. This includes n=0, with `Ac^0=c^0A=A`.
The argument proves strict ONE-SIDED PRINCIPAL chains; it is not a proof
that `I^(n+1)` is a proper subset of `I^n`.

For n,r>=1, multiplication on the correct side gives short exact sequences

    0 -> B_n --j:[a]|->[a c^r]--> B_(n+r) --p--> B_r -> 0,
    0 -> C_n --j:[a]|->[c^r a]--> C_(n+r) --p--> C_r -> 0. (3)

For the first, regularity cancels the final `c^r` to check injectivity;
its image is `Ac^r/Ac^(n+r)`, exactly the kernel of the displayed quotient.
For the second cancel the initial `c^r`. The same argument gives

    Ac^n/Ac^(n+1) ~= B_1 as left A-modules,
    c^n A/c^(n+1)A ~= C_1 as right A-modules.               (4)

These are principal-filtration layers, not associated-graded pieces of I.

## 3. Tor, Ext, and the two different transition maps

Regard H as either a right or left A-module through chi. Tensoring (1)
with the right module H gives the zero differential `H --0--> H`, because
`chi(c^n)=0`. Applying `Hom_A(-,H)` gives the same two-term zero complex.
Thus, with Tor in homological degrees and Ext in cohomological degrees,

    Tor_i^A(H,B_n) = H for i=0,1; 0 for i>=2,
    Ext_A^i(B_n,H) = H for i=0,1; 0 for i>=2.              (5)

Likewise, by the RIGHT-module resolution (2),

    Tor_i^A(C_n,H) = H for i=0,1; 0 for i>=2,
    Ext_(A^op)^i(C_n,H) = H for i=0,1; 0 for i>=2.         (6)

The copies of H and transition maps here use the chosen free generators
1 in (1),(2). They are algebraic calculations, not finite sampling.
Nonzero degree-one Tor proves H is neither right-flat nor left-flat over A.
Also `pd_A(B_n)=pd_(A^op)(C_n)=1`: the resolutions bound projective
dimension above, and the nonzero Tor excludes projectivity.

There are two distinct maps for m>n. The quotient

    q_(m,n):B_m -> B_n

lifts to `(degree0=id, degree1=R_(c^(m-n)))` on (1). Hence on Tor it is
the identity in degree0 and ZERO in degree1. In contrast the injection

    j_(n,m):B_n -> B_m, [a]|->[a c^(m-n)]

lifts to `(degree0=R_(c^(m-n)), degree1=id)`. It induces ZERO in Tor
degree0 and the identity in degree1. For Ext the arrows reverse but the
degree0/degree1 scalar values are unchanged. The identical statements
hold for C_n with L in place of R. These explicit chain maps are essential:
nonzero Tor at every level does not imply that the quotient tower carries
a persistent nonzero degree-one class. Its degree-one transition maps vanish.

The sequences (3) are nonsplit. If j split, any additive tensor functor
would preserve its split monomorphism. But `H tensor_A j` (or `j tensor_A H`)
is the zero map between nonzero copies of H by the preceding calculation.
Equivalently the long exact Tor sequence has connecting map `H->H` an
isomorphism. With the standard resolution generators it is multiplication
by 1 (a global connecting-sign convention can negate both generators).

## 4. Explicit extension representatives and algebraic duality

For lambda in H, choose any a0 in A with chi(a0)=lambda. Push out (1)
along `A->H, a|->chi(a)lambda`. Explicitly the middle module is

    E_(n,lambda)=(H direct_sum A)/
       {(chi(a)lambda,-a c^n):a in A}.                    (7)

The map `H->E`, h|->[(h,0)], is injective: if its pair is a displayed
relation, `a c^n=0`, so a=0. The map `E->B_n`, [(h,b)]|->[b], has that
copy of H as its kernel. This gives

    0 -> H -> E_(n,lambda) -> B_n -> 0.                   (8)

Its Ext class is lambda under (5), hence it splits exactly for lambda=0.
Directly, lambda=0 gives `H direct_sum B_n`. For lambda nonzero, a putative
section lifts `[1]` to `[(h,1+b c^n)]`; acting by `c^n` gives in the H
submodule lambda, since chi(c^n)=0 and chi(1+b c^n)=1. It cannot vanish,
whereas `c^n[1]=0` in B_n. This proves nonsplitting without a matrix model.
The right-module version uses relations `(lambda chi(a),-c^n a)`.

Applying `Hom_A(-,A)` to (1), evaluation at 1 identifies the differential
with LEFT multiplication by c^n. Left regularity therefore gives

    Hom_A(B_n,A)=0, Ext_A^1(B_n,A)=C_n,
    Ext_A^i(B_n,A)=0 for i>=2,                              (9)

as RIGHT A-modules. Similarly

    Hom_(A^op)(C_n,A)=0, Ext_(A^op)^1(C_n,A)=B_n.            (10)

Thus derived algebraic duality sends B_n to C_n with its only cohomology
in degree1, and sends C_n back to B_n with the same shift before double
duality cancels the shifts. The usual evaluation on the two-term finite
free complexes gives the bidual isomorphism. This is ordinary perfect-module
duality over A; it is not the inherited source-native duality theorem.

## 5. A native cross-tensor coordinate for the WHOLE ideal

Let `V=(L/F) tensor_F (T/F)` and write bars for quotient classes. Define

    kappa(bar x tensor bar u)=x Psi(u)-Psi(xu).             (11)

Changing x or u by an F-scalar changes the right side by zero, so kappa
is well-defined and F-linear. Its image lies in I. Let

    P:A=L tensor_F T -> (L/F) tensor_F (T/F)=V

be the quotient projection. Its kernel is `L+Psi(T)=Psi(H)` by `H=L+T`.
The restriction of chi to Psi(H) is an isomorphism, with inverse Psi.
Consequently `A=Psi(H) direct_sum I` as F-vector spaces, and

    P kappa=id_V, kappa P|I=id_I.                          (12)

For example, for `f=sum x_i Psi(u_i)` in I, subtracting
`Psi(sum x_i u_i)=0` writes f as `sum kappa(x_i,u_i)`, proving the second
identity explicitly. Thus (11) is an isomorphism onto the ACTUAL ideal.
In these coordinates the regular commutator c is

    kappa^-1(c)=-bar s tensor bar h.                       (13)

This is an exact vector-space coordinate, not a commutative algebra
structure on V. In particular neither `Psi(H)` nor V is being asserted
to be a subalgebra. The previously proved polynomial placement remains
`F[c] subset A` and `I intersect F[c]=c F[c]`.

## 6. Explicit product relations and the exact conormal receiver

For x,y in L and u,v in T choose the following genuine field splits:

    ux=b+a, uy=d+e, ay=r+w, dv=p+q, yv=f+g,
    b,d,r,p,f in L, a,e,w,q,g in T.                        (14)

Each choice is unique only up to F. No numerical splitting algorithm for
arbitrary infinite series is assumed. Native composition gives

    Psi(u) kappa(y,v)=kappa(d,v),
    kappa(x,u) kappa(y,v)
          =x kappa(d,v)-b kappa(y,v)-kappa(r,v).            (15)

For the first identity expand and use `Psi(u)Psi(yv)=Psi(uyv)`; splitting
uy=d+e leaves `d Psi(v)-Psi(dv)`. For the second write
`kappa(x,u)=x Psi(u)-b-Psi(a)` and apply the first identity twice.
Finally apply P, obtaining the explicit product tensor

    R(x,u;y,v)
      =overline(xd-by-r) tensor bar v
         -bar x tensor bar q +bar b tensor bar g.          (16)

For example `P(x kappa(d,v))=overline(xd) tensor bar v
-bar x tensor bar q`; the scalar term xp lies on the discarded axis.
Since (16) is the projection of the actual product, it is independent
of ALL choices in (14). This also proves independence directly from the
native receiver rather than imposing a preferred splitting.

Let W be the F-linear span of (16) over ALL x,y,u,v. Bilinearity and the
isomorphism kappa show `kappa(W)=I²`, not just inclusion: every product
of two finite sums of kappas expands into the displayed generators.
Therefore we have an exact native conormal presentation

    boxed: I/I² ~= V/W.                                   (17)

It retains the actual field inputs and full product relation; it is not
the bare assertion that I/I² is some quotient. To evaluate any specified
class one must now prove its tensor does or does not lie in this explicit
span. This campaign does NOT prove W=V or W!=V.

For subsequent algebraic work the H-bimodule structure is also explicit.
It is enough to give the actions of the generating subfields L and T.
For ell in L, v in T, with `xu=b+a`, `vx=d+e`, `u ell=f+g`, one has

    P(ell kappa(x,u))=overline(ell x) tensor bar u
                                      -bar ell tensor bar a,
    P(Psi(v) kappa(x,u))=bar d tensor bar u,
    P(kappa(x,u)ell)=bar x tensor bar g,
    P(kappa(x,u)Psi(v))=bar x tensor overline(uv)
                                      -bar b tensor bar v. (18)

The native identities prove these formulas before taking W. Their actions
preserve W because I² is a two-sided ideal. On V/W the I-action is zero,
so they factor through the actual H on both sides. The two H-actions
are NOT asserted equal. Replacing them by a central H action would discard
genuine conormal information without proof.

## 7. Exactly what the Tor seed says about the conormal

The augmentation sequence and its long exact Tor sequence give the canonical
H-bimodule identification

    Tor_1^A(H,H) ~= H tensor_A I ~= I/I².                  (19)

Indeed `H tensor_A A -> H tensor_A H` is the identity on H, and the map
`H tensor_A I -> H tensor_A A` is zero. This proves (19) without flatness
or a solid comparison. Mapping resolution (1) to `0->I->A->H->0` identifies
the induced map of Tor groups as

    Tor_1^A(H,B_n)=H -> I/I²,
    lambda |-> lambda [c^n].                              (20)

Here the multiplication is the LEFT H action in (18). On the right-module
side the map is `lambda |->[c^n] lambda`, using the RIGHT H action.
For n>=2 these maps are zero since c^n lies in I². For n=1 the map is
zero precisely if c lies in I²; otherwise it is injective as a map from
the one-dimensional H-vector space on that side. Nonzero source Tor is
therefore NOT evidence that [c] is nonzero.

For completeness set `K_n=I/Ac^n`, a left module. The exact sequence
`0->K_n->B_n->H->0` and right exact tensor give

    H tensor_A K_n ~= I/(I²+Ac^n).

For n>=2 this is I/I², and its long exact Tor sequence specializes to

    0 -> Tor_2^A(H,H) -> Tor_1^A(H,K_n) -> H -> 0.         (21)

Neither term involving H,H is computed merely by knowing (5). This is a
useful residual, not a vanishing claim. The opposite-side sequence holds
with `I/c^nA` and correctly reversed Tor inputs.

Every ideal element is an F-linear sum of the commutators in (11).
Terms with a scalar input vanish; every other such commutator is regular
by Theory287. Hence `I!=I²` is equivalent to survival of at least one of
these regular-commutator classes under (20), equivalently a rank-one tensor
`bar s tensor bar h` not belonging to W. This reduces the conormal question
to a precise actual tensor-span problem, without asserting survival of
the specified Theory286 c or strictness of all two-sided ideal powers.

## 8. Hostiles and preserved failed routes

There is a particularly sharp ordinary COMMUTATIVE control. Let

    R=F[t^q : q in Q, q>=0],
    J=span_F{t^q:q>0}, epsilon(t^0)=1, epsilon(t^q)=0 (q>0).

Elements are finite sums. A nonzero product has nonzero least-exponent
coefficient, so R is a domain. The element c=t is regular and nonunit,
F[c] embeds, and `J intersect F[c]=c F[c]`. Its principal powers are
strict: every exponent in `(t^(n+1))` is at least n+1, so t^n is absent.
Nevertheless `J²=J`, since `t^q=(t^(q/2))²` for every q>0. Thus ALL J
powers coincide and `J/J²=0`, while the same length-one Tor/Ext formulas
and all principal-tower maps in (5) hold with H=F.

In contrast R'=F[t], J'=(t) has `J'/J'^2 ~= F` and strict two-sided
ideal powers, with exactly the same principal Tor/Ext calculations. These
two ordinary algebras are NOT models of native A. They refute the proposed
inference from regularity, nonnilpotence, polynomial placement, strict
principal chains and the Tor seed ALONE to a conormal or ideal-power verdict.
No finite matrix has been substituted for the native algebra.

Dropping regularity also fails sharply: in F[z]/(z²), multiplication by z
has kernel (z), so the purported two-term complex is not a resolution.
An exact polynomial truncation can check the failure but does not repair it.

Retained unsuccessful routes: (a) use the nonzero H in (5) as I/I²;
(b) infer strict I-powers from the principal tower; (c) replace (18) by a
central H-bimodule; (d) identify F[c] itself with a subspace of I;
(e) tensor a completed/solid realization without a comparison theorem.
Each is rejected at its exact missing premise, not labeled impossible.

## 9. Validation, unchanged clients and successor

`apoly/theory288_solid.py` supplies exact finite controls for the extension
pushout in F[t], chain-map squares and transition scalars, nonregular and
rational-exponent hostiles, the noncommutative product identity (15), and
choice-independence of (16) under all five independent scalar split shifts.
The tests are companion arithmetic, not native-category execution, not an
evaluation of V/W, and not independent mathematical families by file count.
The universal conclusions are the written proofs above. Independent review
is required before main admission.

No new mirrored source theorem was needed; this lane consumed only inherited
repository mathematics. Root owns blind/conditioned halo, corpus recurrence,
trajectory-policy accounting, all authority changes and closure. No geometric,
perfectoid, completion-order or standing benchmark obligation is discharged.
All principal results use the actual A and c, but solid/condensed/completed
derived tensor requires new input: an appropriate module-category realization,
exactness/projectivity or a valid derived comparison for (1),(2), and any
necessary compatibility with limits/completion. None is supplied here.

The strongest successor is now concrete: evaluate W in (16), beginning with
the specified rank-one tensor in (13), while retaining both H-actions (18).
Separately test higher Tor of H,H and a genuine solid comparison. Remaining
debt includes conormal nonvanishing/idempotence, strictness of I-powers,
domain and unit classification of A, and geometric realization.

## 10. Post-presentation discovery: a nonzero native conormal quotient

This section records a NEW probe after Sections1–9 and companion attempt001
were frozen. It strengthens their then-undetermined conormal status, without
rewriting that discovery chronology. The exact presentation (17) is retained.
The specified Theory286 commutator is NOT replaced silently.

### 10.1 A canonical coefficient-differential receiver

Use ordinary algebraic Kähler differentials of fields, and put

    M=Omega^1_(H/T) tensor_H Omega^1_(H/L),
    beta(x,y)=d_T(x) tensor d_L(y).                        (22)

M is a CENTRAL H-bimodule. On `D=H direct_sum M` define

    (x,m)(y,n)=(xy, x n+m y+beta(x,y)).                    (23)

The unit is (1,0), and 0 direct_sum M is square-zero. This multiplication
is associative. Indeed the only additional requirement is the cocycle law

    beta(x,y)z+beta(xy,z)=x beta(y,z)+beta(x,yz),            (24)

which follows by expanding both differentials with their Leibniz rule.
We do NOT claim D is commutative. The asymmetry in beta is essential:
`beta(u,x)=0` for u in T, and `beta(x,ell)=0` for ell in L, exactly matching
the specified native Psi conventions.

Define on the ACTUAL normal tensor space

    rho(ell Psi(u))=(ell u, d_T(ell) tensor d_L(u)).        (25)

It is F-balanced and hence F-linear. We check multiplication on arbitrary
normal pure tensors, not merely necessary generator identities. For
`u m=b+a`, with b in L,a in T, the native product is
`ell b Psi(v)+ell Psi(av)`. Its second component under rho is

    d_T(ell b) tensor d_L(v)+d_T(ell) tensor d_L(av).

Because `d_T(b)=u d_T(m)` and `d_L(a)=m d_L(u)`, expansion gives

    ell u d_T(m) tensor d_L(v)
       +d_T(ell) tensor (m v d_L(u))
       +u m d_T(ell) tensor d_L(v).                       (26)

This is exactly the second component of the product under (23) of
`rho(ell Psi(u))` and `rho(m Psi(v))`. First components are both ell u m v.
Thus rho is a unital homomorphism from the ACTUAL A to D. Further

    rho(Psi(x))=(x,0),
    rho(kappa(ell,u))=(0,d_T(ell) tensor d_L(u)).            (27)

The restriction I->M kills I² and is H-bilinear on I/I², with central
H actions in the target only. It is surjective. Indeed H=L+T implies
that Omega_(H/T) is H-generated by d_T(L), and Omega_(H/L) is H-generated
by d_L(T). All their pure tensor generators occur in (27), and multiplying
an ideal preimage by a lift Psi(lambda) supplies any H coefficient.
Consequently the exact conormal (17) has the canonical quotient

    boxed: I/I² ->> Omega^1_(H/T) tensor_H Omega^1_(H/L).  (28)

This also gives rho:A->D surjective, because (27) supplies H on the first
axis. Formula (28) is a quotient, NOT an identification or a claim that
I/I² itself is central. The explicit W in (16) lies in the kernel of the
map `bar ell tensor bar u |->d_T(ell) tensor d_L(u)`.

### 10.2 Nonvanishing, with a genuinely new witness

Let

    h_star=sum_(j>=0) (1-omega)^(-j²) t^j in T.

This is the actual Theory285 specified one-prime series, proved
transcendental over L by its coefficient valuation growth and the admitted
algebraic-root affine-bound lemma. Next fix ANY constant

    tau in Q2 transcendental over Q(omega).

Such constants exist because the algebraic closure of the countable field
Q(omega) inside Q2 is countable whereas Q2 is uncountable. They lie in L.
Moreover tau is transcendental over T. Indeed T embeds in Q(omega)((t)):
its coefficient series do, and so do their field fractions. If a nonzero
polynomial over T annihilated the constant tau, expand its finitely many
coefficients as Laurent series over Q(omega) and take the least t-degree
where some coefficient is nonzero. The resulting coefficient equation is
a NONZERO polynomial over Q(omega) annihilating tau, contradiction.

In characteristic zero, an element z transcendental over a field K has
nonzero `dz` in Omega_(H/K). For a self-contained separator, extend {z}
to a transcendence basis of H/K, define a K-derivation with D(z)=1 and
zero on the other basis elements, and extend uniquely across the separable
algebraic extension to H: differentiation of a minimal polynomial gives
`D(alpha)=-D_coeff(p)(alpha)/p'(alpha)`. Every finite set of algebraic
elements lies in a finite separable subextension, so these compatible
formulas define the derivation on the whole extension. Its factorization
through universal differentials proves dz!=0.

Apply this first to K=T,z=tau and then to K=L,z=h_star. Both factors in

    d_T(tau) tensor d_L(h_star)                            (29)

are nonzero vectors over the field H, so their tensor is nonzero (extend
each to a basis, or apply H-linear functionals taking both vectors to 1).
The NEW actual native commutator

    c_star=[Psi(h_star),tau]

is two-sided regular by Theory287, and by (27)

    rho(c_star)=(0,-d_T(tau) tensor d_L(h_star)) != 0.

Since rho kills I², this proves

    boxed: c_star in I minus I², I!=I²,
           Tor_1^A(H,H)!=0.                              (30)

The older SPECIFIED Theory286 c=[Psi(h),s] remains distinct: its scalar
s is algebraic over T, being a root of `z²-hz+n` with h,n in T. Thus
`d_T(s)=0`, and the quotient (28) sends that older c to ZERO. Its class
in the full I/I² could still be nonzero; this detector does not decide it.
Nor does (30) prove strictness of I^n for every n. It establishes precisely
the first strict step I>I², in addition to all the principal-tower results.

### 10.3 Explicit nonsplit self-extensions of the augmentation module

Choose the two H-linear differential functionals in the preceding argument.
Equivalently choose F-linear derivations

    D_T:H->H, D_T|T=0, D_T(tau)=1,
    D_L:H->H, D_L|L=0, D_L(h_star)=1.

They need NOT commute. Compose (28) with their tensor product. The resulting
square-zero quotient is the ordinary algebra

    D_1=H direct_sum H epsilon,
    (x,a)(y,b)=(xy,xb+ay+D_T(x)D_L(y)), epsilon²=0.         (31)

The same associativity calculation (24) needs no commutation of derivations.
The actual homomorphism A->>D_1 sends c_star to -epsilon, sends Psi(x) to
(x,0), and induces chi on the quotient. Hence D_1 is an ordinary left
A-module in a short exact sequence

    0 -> H epsilon -> D_1 -> H -> 0.                      (32)

It is nonsplit: any hypothetical A-linear section takes 1 to (1,b), but
c_star acts on that lift as -epsilon!=0, although it kills the quotient H.
The same argument using right multiplication proves the RIGHT-module
extension is nonsplit. In particular

    Ext_A^1(H,H)!=0, Ext_(A^op)^1(H,H)!=0.                 (33)

These self-extensions differ from the B_n-by-H extensions of Section4.
They are modules over the ACTUAL A obtained from its verified quotient,
not a claim that the native ring itself is a dual-number algebra.

### 10.4 Updated scope and residuals

The conormal-nonvanishing debt from Sections1–9 is now discharged by
(22)–(30), and ideal idempotence is REFUTED for this actual I. The exact
conormal presentation, full dimension/structure of I/I², the old specified
c's conormal class, strictness beyond I>I², higher Tor of H,H, domain/unit
classification and solid/completed/geometric comparison remain open.
The rational-exponent hostile still rejects inference from the old Tor
seed alone; the new proof supplies genuinely additional native information.

Companion attempt002 checks the cocycle, associativity and normal-product
calculation by exact polynomial identities, including noncommuting
derivation controls. These checks do not numerically sample tau or the
infinite h_star and do not prove their transcendence; the written arguments
and inherited valuation lemma do. No new literature theorem was imported.
