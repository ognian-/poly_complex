# Theory284 — a strict native product and a second coefficient field

ADVISORY theorem attempt for independent review. Baseline
`98e56028ecf097520d1746e9d0a3da106a7d81a4`. The receiver is the actual
Theory282/283 invisible object W, not an ordinary vector-space substitute.
Main alone admits results; `automatic_promotions=0`.

## 1. Scope, notation, and proposed conclusions

Initially work in the underlying native category, with

    B=Z[t,(1+t)^-1], C=Z[[t]][1/t], k=Frac(C),
    D0=Z2[[t]][1/t], L=Frac(D0), H=Q2((t)), P=H/L,
    E=End_K(W).

All products act last on the left. Retain the actual cellular counit and
the admitted exact sequence

    0 -> L -> E --partial--> P tensor_k L -> 0,                 (1)
    a (p tensor b) c = cp tensor ab.

Introduce a DIFFERENT ordinary coefficient ring and its fraction field:

    G=Z[1/2][[t]][1/t], T=Frac(G).                             (2)

Coefficients of G are individually dyadic rational numbers; their
2-denominators need not be uniformly bounded. Thus G is not
Z[[t]][1/2,1/t], and is not D0[1/2]. Every series still has a common finite
lower t-exponent bound. Both G and T embed in H coefficientwise.

The proposed new native result is a specified k-linear map Phi:H->E and
a normal form

    eta: L tensor_k T -> E,  ell tensor u |-> ell Phi(u).       (3)

Here eta is an isomorphism of vector spaces, NOT a commutative tensor-product
algebra isomorphism. Phi restricts to the existing L action and to a new
field embedding T->E. For ell,m in L and u,v in T, choose

    um=b+a, b in L, a in T.

Then the actual composition law in normal form is

    (ell tensor u)(m tensor v)
       = ell*b tensor v + ell tensor (a*v).                    (4)

Such a decomposition exists because H=L+T. It is unique only modulo k;
that ambiguity cancels by tensor balancing. Section 5 proves the central
localization statements needed here; no noncentral Ore localization is used.

Consequences, if the strict native reconstruction below is accepted:

* chi:E->H, chi(ell Phi(u))=ell*u, is a surjective algebra map.
* Its kernel is EXACTLY Theory283's canonical commutator image j(J), where
  J=ker(P tensor_k L -> P). Thus this particular native image IS an ideal.
* h(t)=sum_{n>=0} 2^(-n^2)t^n in G\L gives a specified nonscalar native
  unit Phi(h), with inverse Phi(h^-1). The inverse series belongs to G.

These statements distinguish the actual algebra from the rank-one hostile.
They do not assert that its commutator ideal is square-zero, classify all
units, or give an H action on W. The map chi is a QUOTIENT to H, not an
embedding of H as scalars.

## 2. An elementary injective model over the correct ring B

For an abelian group A define

    Tt(A)=direct_sum_{j>=1} A*t^(-j).

Multiplication by t lowers negative degree and kills t^-1; (1+t)^-1 acts
by a finite geometric sum on each element. This is a B-module. Thus the
inherited T_t is Tt(Z), and M=Tt(Q2/Z2).

### Injectivity lemma

If A is divisible, Tt(A) is an injective B-module.

Proof. The coinduced module J_A=Hom_Z(B,A) is injective: Hom_B(-,J_A)
is Hom_Z(-,A), an exact functor. Its t-power-torsion submodule is

    Gamma_(t) J_A = colim_m Hom_Z(B/t^m,A) = Tt(A).

The last equality uses B/t^m=Z[t]/t^m and the coefficient-dual bases;
the t action is exactly the lowering action just specified.

For clarity, t-torsion of this injective module is injective without an
unproved limit interchange. Let I be any ideal of the noetherian ring B
and f:I->Gamma_(t)J_A a B-map. Finite generation of I gives N with t^N f=0.
The ideals (I:t^r) stabilize, say at r0. Consequently

    I intersect t^(r0+N)B subset t^N I.

Indeed t^(r0+N)b in I implies b in (I:t^r0). Extend f by zero on
t^(r0+N)B; the displayed containment makes this well-defined on their sum.
Injectivity of J_A extends it to B. The extending element is annihilated
by t^(r0+N), so lies in Gamma_(t)J_A. Baer's criterion proves the lemma.

Set I0=Tt(Q), I1=Tt(Q/Z), and M=Tt(Q2/Z2). Divisibility applies to all
three groups. There is a canonical injective resolution

    0 -> Tt(Z) -> I0 --pi--> I1 -> 0.                         (5)

Use the ordinary derived objects X_R=Tt(Z)[-1], X_V=M[-2]. Their bounded
injective representatives are

    J_R: I0 in degree1 --(-pi)--> I1 in degree2,
    J_V: M in degree2.                                        (6)

The minus sign comes from the shift [-1]. Bounded injective complexes
compute derived mapping complexes including their actual compositions.
We are changing a model for ordinary source objects, not extending the
native-duality theorem to arbitrary injective objects.

### Required native realization, with its full source guard

The completely read pinned source
`../poly-assist/sources/arxiv/2403.08472v3/source/general_solid.tex`,
lines38-54, supplies a fully faithful CONTRAVARIANT native duality on
bounded complexes of projectives of arbitrary rank, with compact image.
Its SHA256 is
`ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c`.

The source objects Tt(Z) and M satisfy this guard. Explicitly Tt(Z) has
the two-term free resolution with generators g_j, relations
t*g_0=0 and t*g_j-g_(j-1)=0. The relation map is injective by the greatest
nonzero finite index. Tensor with the analogous free resolution for
Z[1/2]/Z, using 2 in place of t, to resolve M in three degrees; Tt(Z) is
Z-free, so the ordinary tensor has no extra Tor. These are the same guarded
objects used in Theory282, not a newly assumed unrestricted duality.

Theory282 identifies the actual native E_t and U with D_B(X_R), D_B(X_V),
including shifts and bonding maps. Full faithfulness retains the enriched
mapping objects AND composition. Thus the dg-opposite of the full
subcategory on the injective models (6) models their native two-object
subcategory. In a dg opposite, homogeneous composition reverses with the
Koszul factor (-1)^(pq). This is part of the model, not a forgotten sign.

Both native objects are compact before t-inversion. Localization adjunction
and compactness identify the mapping complexes between the actual
R=E_t[1/t], V=U[1/t] with those dg-opposite complexes localized termwise at t.
We do NOT t-localize the ordinary source objects Tt(Z), M (that would kill
them). Products and filtered colimits of coefficient complexes are not
silently exchanged.

## 3. The strict two-object mapping table

Write C_ij=Hom(i,j), i,j in {R,V}, after that t-localization. The entire
strict table, before central fraction localization, is

    C_RV = D0[0],        C_VV = D0[0],
    C_VR = [D0 --inclusion--> H] in degrees0,1,                (7)
    C_RR = [Q((t)) direct_sum Zhat[[t]][1/t]
                       --(a,b)|->b-a--> Af[[t]][1/t]]
                                                   in degrees0,1.

Here Zhat=product_p Z_p and Af is the finite adele group of Q. These are
ordinary coefficient groups used to compute maps. Every localization at t
has a common lower bound, including across primes. A coefficient of an
Af series is integral at almost all primes; the exceptional finite prime
set may depend on that coefficient. No uniform prime support is asserted.

Here is a direct check of the less familiar entries. End_B(I0)=Q[[t]],
End_B(I1)=product_p Z_p[[t]], and Hom_B(I1,I0)=0. A homomorphism
Q->Q/Z is specified by its p-primary maps Q->Q_p/Z_p. These correspond to
x_p in Q_p by q |-> q*x_p mod Z_p. Its image lands in the direct sum for
every rational q exactly when x_p is integral for almost all p. Therefore
Hom_Z(Q,Q/Z)=Af, and t-compatible finite kernels give the power-series
version. Likewise Hom_B(I0,M)=Q2[[t]], while maps M<->I1 are given by
Z2[[t]] and the canonical 2-primary inclusion/projection. This proves (7).

The differential in C_RR is b-a because d_(J_R)=-pi. In C_VR it is
positive inclusion, since d(f)= -f*d_(J_R) for degree-zero f:I1->M.
The ordinary coefficient identity Af=Q+Zhat holds by choosing a rational
representative of the finite tuple of principal parts. Coefficientwise it
gives surjectivity in C_RR, whose kernel is C. Thus H^0 C_RR=C and H^1=0,
as required by the actual unit R. H^1 C_VR=H/D0=N0, agreeing with Theory282.

For x in H let l_x in C_VR^1 be its indicated cochain; for b in D0 let
r_b in C_RV^0 be the 2-primary inclusion multiplied by b, and c_b in
C_VR^0 the 2-primary projection multiplied by b. Strict composition gives

    d c_b=l_b,       r_b l_x=0,
    r_b c_d=bd in C_VV^0,
    l_x r_b=(adele with 2-component bx, all others zero).       (8)

The product r_b l_x is zero ON COCHAINS: in the ordinary opposite model
the inclusion lands in I1 and l_x is supported on I0. This vanishing was
not available from the old cohomology table alone.

The integral power-series action of C is STRICTLY central in this table.
On every ordinary t-power-torsion source it is a locally finite sum of
powers of t, which commutes with every B-map. After t-localization it
therefore commutes with every cochain, not just every cohomology class.

## 4. Native quotient realization and an actual cochain Phi

First perform the central localization S=C\{0}; Section5 proves that
S^-1 D0=L, S^-1 G=T, S^-1 H=H. The small dg category in (7) consequently
becomes a k-linear dg category C_k, with

    (C_k)_RV=L[0], (C_k)_VV=L[0], (C_k)_VR=[L->H].             (9)

This is the actual native scalar localization: S lies in the center,
both sources were compact, and localizing its actual counit yields

    R_k tensor_k L -> V_k -> W.                              (10)

The last term remains W because Theory281 already proves every element of
S acts invertibly on W. Nothing here localizes E at a noncentral element
of L. We localize the native category at the central ring C first.

Model the quotient killing R_k by adjoining a degree -1 endomorphism e of
R_k with de=1_R. Its V,V corner has finite sums of words

    r e a_1 e ... e a_m e l,

with the evident endpoints; composition is concatenation and d is the
graded Leibniz differential. All tensor products in the word model are
over the field k, so no flatness assumption is suppressed.

Why this is the ACTUAL endomorphism model: the word-length filtration
identifies its V,V complex with the cone of the bar evaluation

    C_RV tensor^L_(C_RR) C_VR -> C_VV.                        (11)

The bar differential collapses consecutive arrows using their actual
compositions; de=1 supplies its augmentation. The same cone results by
applying Hom(V_k,-) to the actual counit (10): R_k is compact and the
cellular functor sends a k-module to its copower of R_k. Alternatively the
adjoined contraction has exactly the universal property of killing R_k;
its map to the native localization is compatible with (11) and with
concatenation. The map is a quasi-isomorphism by the counit triangle, not
merely an agreement of H^0 groups. Hence its H^0 algebra is the actual E.
Taking H^0 in (11) recovers (1) with the same counit boundary.

Define the specified actual endomorphism

    Phi(x)=[r_1 e l_x] in H^0, x in H.                       (12)

It is closed by (8). For ell in L the cochain identity

    d(r_1 e c_ell)=ell-r_1 e l_ell

proves Phi(ell)=ell. Moreover strict right multiplication gives

    Phi(x)ell=Phi(x*ell),
    partial(Phi(x))=bar(x) tensor 1.                          (13)

The map Phi is k-linear, specified relative to the canonical injective
model and native duality. It is not claimed multiplicative on all of H.

For g in G, the R,R degree-zero cochain

    k_g=(a=-g; b_2=0, b_p=-g for p odd)

is well-defined: every dyadic coefficient is integral at odd primes. Its
differential is precisely l_g r_1. For y in H, the graded identity

    d(r_1 e k_g e l_y)
       = r_1 k_g e l_y - r_1 e (d k_g)e l_y
                                  - r_1 e k_g l_y

has r_1 k_g=0 and k_g l_y=l_(-gy). Consequently

    Phi(g)Phi(y)=Phi(gy), g in G, y in H.                     (14)

In particular Phi|G is multiplicative. Central localization extends it
to a unital field map T->E; it is injective because a nonzero unital map
from a field has zero kernel. The unit is the actual identity of W.
Equation (14) also extends to g in T using central denominators.

## 5. Central cofinality, including the two different denominator regimes

The elementary coefficient decompositions are

    H=D0+G,       D0 intersect G=C.                           (15)

For each coefficient x in Q2 choose its finite negative 2-adic principal
part a in Z[1/2]; then x-a is in Z2. Apply coefficientwise to a Laurent
series with its fixed finite lower bound. Conversely a dyadic rational
which is 2-integral is an integer. This proves both statements in (15).

For D0, reproduce the cofinality argument rather than infer it from native
invertibility. After removing a t-power, let f0=2^v u, u in Z2^times. Set
q0=u^-1, c0=2^v. Given previous q_i in Z2, put

    s_n=sum_{i=1}^n f_i q_(n-i),
    c_n the representative of s_n mod 2^v in {0,...,2^v-1},
    q_n=(c_n-s_n)/f0.

Then q is a Z2[[t]] unit and fq=c in Z[[t]], c nonzero. Thus
1/f=q/c belongs to S^-1D0. For the hostile f=2-alpha*t with alpha any
transcendental 2-adic unit, this explicitly gives q0=1, c0=2,
c_n congruent to -alpha*q_(n-1) mod2, and
q_n=(c_n+alpha*q_(n-1))/2. No finite numerical oracle for alpha is claimed.
This proves

    S^-1 D0=Frac(D0)=L.                                     (16)

For G, remove the t-order and multiply by a power of 2 so that g0=m is a
nonzero odd integer. Set q0=1. At stage n choose a dyadic rational q_n so

    m*q_n + sum_{i=1}^n g_i q_(n-i) belongs to Z.

Such a choice exists because multiplication by odd m is a bijection of
Z[1/2]/Z. The resulting q is a unit of Z[1/2][[t]] and gq is a nonzero
integral series. This proves

    S^-1 G=Frac(G)=T.                                       (17)

These are central cofinality statements about ordinary coefficient rings.
They are strictly stronger premises than merely knowing that nonzero
elements of D0 act invertibly on W.

Now localize the sum and intersection in (15). Since H is a field already,
S^-1H=H. Hence H=L+T. For completeness, if d/s=g/u belongs to both L and T,
with d in D0, g in G and s,u in S, then ud=sg belongs to D0 intersect G=C.
Thus the common fraction is in k. Conversely k lies in both. Therefore

    H=L+T,          L intersect T=k.                         (18)

The factor field T is not asserted equal to Q((t)), and no interchange of
2-completion with t-localization has entered the proof.

## 6. The full actual normal-order product

The exact sequence of ordinary k-vector spaces 0->k->T->H/L->0 follows
from (18). Tensor with L and compare its exact sequence with (1), using
partial(ell Phi(u))=bar(u) tensor ell. Its left map is the identity on L,
and its right map is the indicated isomorphism. Thus eta in (3) is an
isomorphism, with no dimension/cardinality inference or arbitrary model.

For u in T and m in L, (13) and k-linearity give

    Phi(u)m=Phi(um)=b+Phi(a)  when um=b+a in L+T.

Then multiplicativity on T proves (4). Changing b,a to b+c,a-c changes
the right side by ell*c tensor v-ell tensor c*v=0, precisely because
c belongs to L intersect T=k. Associativity and the unit follow from the
strict native quotient construction. This formula computes every finite
sum of native products; it does not pretend coefficient splitting of an
arbitrary infinite input is a finite terminating numerical operation.

Multiplication of the ordinary coefficients gives a linear map chi from
the normal form to H. Formula (4) proves it is multiplicative, since
ell*b*v+ell*a*v=ell*u*m*v. It is surjective because H=L+T. In particular
chi Phi=id_H as k-linear maps. This does NOT make Phi an algebra section.

## 7. Canonical commutator products and nonscalar units

Let Q=P tensor_k L and mu:Q->P, p tensor ell |->ell*p. Equation (13) and
the normal form give

    chi(f) mod L = mu(partial f).                            (19)

All scalar commutators lie in ker chi because H is commutative. Theory283
identifies their linear span with j(J), J=ker mu. Conversely for f in
ker chi, (19) gives partial f in J. The element f-j(partial f) lies in L
and has chi zero, so is zero. Therefore

    ker chi=j(J),  and  E/j(J)=H as algebras.                 (20)

This proves actual ideal closure, not merely the absence of a known
counterexample. Products of canonical nonscalars can be computed by (4)
and their boundary; their scalar remainder is then forced to zero after
subtracting the canonical j-lift because chi vanishes on the product.
In particular, if n=j(q), m=j(r), their product is exactly

    n*m=j(partial(n*m)),  with partial(n*m) in J,             (21)

where (4), NOT the old bimodule data alone, evaluates that boundary.
The old rank-one hostile has mu(partial(n^2))=2 in its displayed example,
so it cannot be this native algebra. The old square-zero hostile is not
identified with the actual algebra; whether this ideal has additional
nilpotence properties is a separate question.

The explicit h(t)=sum 2^(-n^2)t^n belongs to G, has constant term1, and
has inverse in Z[1/2][[t]] by the ordinary formal inverse recurrence.
Theory282 proves h not in L: fractions of integral 2-adic series have an
affine lower valuation bound, which this coefficient sequence violates.
Thus Phi(h) is a unit by the T embedding and is nonscalar, since chi on L
is the given inclusion while chi(Phi(h))=h. This constructs actual
nonscalar units, not just units in an ordinary hostile algebra.

For transcendental tau in Z2, the canonical map

    n=[Phi(h),tau]=Phi(h*tau)-tau*Phi(h)

is nonzero by the admitted centralizer theorem. It belongs to the ideal
(20), whereas Phi(h) itself does not. Its square is to be read from (4);
no unsupported square-zero or idempotent relation is imposed.

## 8. The supplied F-linear algebra: what carries over, and what does not

Write E1=H^0 RHom_(K_F)(W,W), k1=k(omega), omega^2-omega+4=0, exactly as
in Theory282. E1 is the omega centralizer in E. Restricting chi to E1 is
still surjective: apply the admitted separability projector

    e=(omega_left+omega_right-1)/(2*omega_right-1)

to any lift of x in H. It lands in E1 and chi(e f)=chi(f), because both
scalar actions become multiplication by omega after chi. The same proof
as (19)-(20), now using Theory283's boundary over k1, proves

    ker(chi|E1)=j1(J1),    E1/j1(J1)=H,
    J1=ker((H/L) tensor_(k1) L -> H/L).                       (22)

This is actual ideal closure in the supplied coefficient receiver too.
One may compute products in E1 by its inclusion into the full normal
model (4), retaining the separability condition. The new field T does
NOT automatically commute with omega; no field embedding T->E1 or
F-linear nonscalar unit is inferred from Phi(h). Those stronger claims
require a separate calculation. No equality of field intersections after
adjoining omega is assumed.

## 9. Source correction, failed alternatives, and verification boundary

The conditioned exact-source read of 2002.04901v5 is retained as a durable
correction to wave38-track7-rollup.md:69-73 and188-190. Its main.tex
Theorem at1201-1218 (also329-342) identifies idealistic and sequential
derived completion for the SAME ring, ideal and module complex when that
ideal is weakly proregular. It does not commute localization with completion.
Its principal-ideal criterion is bounded torsion in the ring, at1543-1549.
SHA256: `28410cab9a3df3ffe755d7ca95d751a44e0e3571ce1b674d9fe6c5da46562b4a`.

The inherited native map (Rlim E_t/2^n)[1/t] -> Rlim^N R/2^n is still not
an equivalence: sum 2^j t^-j separates its section rings (Theory280
solid228-272). Both observed derived limits are degree-zero, so higher
derived correction does not erase that mismatch. Neither completion order
is used to produce the new T action; the actual quotient composition is.

The first attack retained a generic quotient/Toda formula with unspecified
primitives. For closed r_i of degree0 and l_i of degree1, choose h_i with
dh_i=r_i l_i, and k with dk=l_1 r_2. Then f_i=r_i e l_i-h_i are closed and
their product is cohomologous to

    (r_1 k-h_1 r_2)e l_2 - r_1 e(k l_2+l_1 h_2)+h_1 h_2.     (23)

This is an honest generic reduction, but by itself does not evaluate any
native product. The injective model supplies the missing strict fact
r_i l_i=0, permits h_i=0, and supplies the explicit adelic primitive k_g.
Thus (23) is retained as the alternate route, not promoted as a substitute
for Sections2-6. Replacing the native E by either old hostile algebra was
rejected. Replacing G by a uniformly-denominator-bounded localization
would erase the new field and is rejected.

Finite exact companions check dg Leibniz signs and (23), coefficient
splittings, both central-cofinality recurrences, formal inverse recurrences,
and malformed bounded inputs. They do not execute native categories,
infinite adeles, arbitrary transcendental 2-adics, or the infinite unit h.
All fixtures form one mathematical family. There is no new learned search,
no automatic promotion, no geometric/perfectoid realization, and no
standing benchmark discharge. Independent reconstruction of the strict
native model and signs is required before any main admission.
