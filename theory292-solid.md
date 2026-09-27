# Theory292 — an ordinary compatible tower and its honest completion boundary

Advisory written proof; baseline `396544ed7a16d16c1f3ea611f6314e70f5ce98fa`.
The inherited native hypotheses, fields, automorphism lemma and representations
are exactly those of `theory291-solid.md`. Their source digest is pinned in
`theory292-baseline.json`. No external theorem is needed for the new algebra.
Root adjudicates; `automatic_promotions=0`.

## 1. Actual transition maps, with one choice for the entire tower

Fix once and for all the ACTUAL automorphisms alpha,beta supplied by
Theory291, and put sigma_(2j)=(beta alpha)^j and
sigma_(2j+1)=(beta alpha)^j beta for every j>=0. They are not chosen anew at
each finite level. Retain S_n(h), D_n(ell), rho_n:A->Mat_(2n+1)(Omega)
with the literal entries of Theory291. For m>=n the upper-left projection
on upper triangular matrices is a unital algebra homomorphism: the (i,j)
entry of a product only uses indices i<=k<=j<=2n. Therefore

    p_mn S_m(h)=S_n(h),  p_mn D_m(ell)=D_n(ell),
    p_mn rho_m(a)=rho_n(a).                            (1)

The triangular guard matters: upper-left projection on FULL matrix algebras
is not multiplicative (E_04 E_40 has a nonzero retained entry). Since
rho_n(I^(n+1))=0, (1) also gives a commuting system from A/I^(n+1).
All maps are ordinary F-algebra maps with actual Omega coefficients. There
is no central-L representation and no continuity assertion for alpha,beta.

## 2. Complete higher relation table in the receiver, not in native gr_I A

For 0<=a<b<=n define

    v_0b=E_(0,2b),
    v_ab=E_(2a-1,2b)+E_(2a,2b)  (a>0),
    K_n=direct_sum_(a<b) Omega*v_ab,
    B_n=S_n(H)+K_n.                                  (2)

The direct-sum decomposition in (2) is F-linear; diagonal entry zero reads
the unique h in H. Its multiplication is given by the following entire
table, writing h_i=sigma_i(h), Delta_b h=h_(2b)-h_(2b-1):

    v_ab v_cd = delta_(b,c) v_ad,
    S(h)v_ab = h_(2a)v_ab + Delta_a h * sum_(r<a)v_rb,
    v_ab S(h) = h_(2b)v_ab + sum_(d>b) Delta_d h*v_ad,
    S(h)S(k)-S(hk)
       = sum_(a<b) [sum_(r=a..b-1)(h_(2r)-h_(2r+1))]
                    *Delta_b k*v_ab.                 (3)

The extra left sum is absent for a=0. Direct matrix multiplication proves
(3): in a grouped row pair the even-column off-diagonal term changes
h_(2a-1) into h_(2a); all earlier grouped rows acquire Delta_a h. For the
last formula, the raw entry is
`(h_i-h_(2b-1)+sum_(i<2r<2b)Delta_r h)*Delta_b k`;
its telescoping form is the displayed coefficient for both grouped rows.
This proves closure and associativity without omitting mixed corrections.
The native image lands in B_n by the inherited formula for kappa(ell,u),
whose row pair agrees because the two embeddings agree on L.

Consequently

    K_n^r = span{v_ab : b-a>=r},
    dim_Omega(K_n^r/K_n^(r+1))=n+1-r (1<=r<=n).        (4)

Inclusion follows by multiplying composable paths; the reverse inclusion
factors v_ab into r consecutive positive-length intervals. Thus the graded
receiver is the path algebra of the linearly oriented A_(n+1) chain in
positive degrees, with a separate twisted H degree-zero action. In degree
r, h acts on v_(a,a+r) by h_(2a) on the left and h_(2a+2r) on the right;
the other action terms of (3) lie in the next filtration step. These are
all higher relations in THIS enlarged Omega receiver. They do not compute
dimensions, kernels, surjectivity or relations of native I^r/I^(r+1).
Neither scalar extension nor a faithful native conormal map is assumed.

## 3. The pro-receiver and two distinct ordinary topologies

Restriction takes v_ab to the same v_ab if b<=n and to zero otherwise, so
B_m->B_n is surjective. The inverse limit is explicitly

    B_infty={S_infty(h)+sum_(0<=a<b) x_ab v_ab:
                                      h in H, x_ab in Omega},
    K_infty=product_(a<b) Omega*v_ab.                  (5)

All matrix entries and each product coefficient are finite sums. Thus (5)
is an honest algebra, not a divergent summation prescription. The h in a
compatible tuple is constant because entry(0,0) is h. The common native map
rho_infty:A->B_infty has every rho_n as its truncation.

With finite B_n given the discrete topology, (5) has its pro-discrete
topology: a basic neighborhood kills only a fixed upper-left block. This
is NOT the K_infty-adic topology. The latter requires an entire infinite
strip of short gaps to vanish:

    K_infty^r={x_ab=0 whenever b-a<r}.                 (6)

To prove equality with the algebraic ideal power, let
J=sum_(a>=0)v_(a,a+1). A matrix X with gap>=r can be factored
X=J^(r-1)Y where Y_(a+r-1,b)=X_ab and the initial unused rows of Y are
zero. This uses unrestricted product coefficients in K_infty, not finite
support. It proves (6). Every short-gap truncation determines the limit
coefficients, so B_infty is also separated and complete for this stronger
K_infty-adic topology. For example v_(N,N+1)->0 in the pro-discrete topology
as N->infty, but never lies in K_infty^2: the topologies genuinely differ.
Neither topology here is the inherited solid or analytic topology on A.

## 4. Native ideal-adic completion and a faithful ONE-VARIABLE subalgebra

Define the ordinary completion Ahat_I=lim_r A/I^r. Compatibility (1)
constructs a unital F-algebra map

    rhohat:Ahat_I -> B_infty,
    rhohat(a)_n=rho_n(a mod I^(n+1)).                  (7)

This formula is well-defined independently of representatives. In either
ordinary topology it is continuous: the kernel of Ahat_I->A/I^r maps into
the gap>=r part of (6). This assertion uses an actual finite representative
at each level; it does not identify kernels with powers of an unproved
completion ideal. A->Ahat_I need not be injective. Its kernel is exactly
intersection_r I^r, still uncomputed, and rhohat need not be faithful.

There IS a sharply delimited positive faithfulness statement. Retain the
same native c=[Psi(h),s] as Theory291. Formal summation gives

    F[[t]] -> Ahat_I -> B_infty,  sum a_j t^j |-> sum a_j c^j.          (8)

The maps in (8) are injective. If a_d is the first nonzero coefficient,
d=0 is read on the diagonal. For d>0, in level n=d every higher power
vanishes and the (0,2d) entry is

    a_d product_(j=0..d-1)
       sigma_(2j)(beta(s)-s)*sigma_(2j+1)(alpha(h)-h),                (9)

which is nonzero in the actual field Omega. Products and sums of series
are defined modulo each I^r using finite truncations, so this is an
F-algebra embedding, not only a linear injection. This also proves that
the polynomial algebra F[c] inside A is free on its one generator and
that its restricted I-adic order is the t-adic order. Nothing here asserts
free noncommutative generators, separation of all A, or native gr_I A
being a tensor algebra.

## 5. Exact checks, continuity debt and reopening

`apoly/theory292_solid.py` checks (1)--(4) at orders1--4, the full-table
corrections, and the first-coefficient mechanism of (9). The written
arguments, not finite extrapolation, establish the all-order statements.
`tests/test_theory292_solid.py` rejects changing automorphisms, Q coefficient
tables, nontriangular truncation and unsupported solid casts. The frozen
JSON receipt retains these authority boundaries.

A solid/topological realization would additionally require a specified
topology/condensed structure on Omega and B_infty, continuous or suitably
bounded actual embeddings, continuity of the inherited native product and
Psi into this receiver, and a proved comparison/universal property with
the inherited completion. None is supplied by the ordinary automorphism
extension lemma. The unknown native kernels, separation, higher Tor/Ext,
and full conormal relations remain open. Reopen under changed native
fields/identities, coefficient category, chosen automorphism pair, or a
genuine continuity/comparison input; do not cast this ordinary completion.
