# Theory324 — projected K3 degeneration and equivariant product splitting

Baseline `2788d9a7daa350fe35cee007c260806c3a6a4238`. This conditioned
construction began after `theory324-blind-halo.json` was frozen. It advances
the two explicit questions in the frozen plan; the blind geometry packet had
independently proposed the specialization-quotient question. Root alone
adjudicates authority. `automatic_promotions = 0`.

## 1. Which divisor quotient sees the actual boundary?

Use the actual smooth Kummer family and functions of Theory323, without
changing their normalization. Write `epsilon=a+1`. The localization boundary
of `xi_(a,m)` is `m beta`, where, in cyclic order,

    (E_old,C_plus,E_new,C_minus),   beta=C_plus-C_minus.

The central I4 intersection matrix has diagonal -2 and adjacent entries 1.
In particular `beta^2=-4`. The task here is to compute its image modulo
**specialized nearby divisors**, not merely repeat its nonzero square.

Let F be the elliptic fibre class and O the section `(x,y)=(1,0)`. The two
nearby I2 fibres at `t=1` and `t=a^2` give the following actual specializations
of their nonidentity components:

    d := sp(D_(t=1)) = C_plus+E_new+C_minus = F-E_old,
    n := sp(E_(t=a^2)) = E_new.                         (1)

For the first formula, resolve the conic surface at its ordinary double
point as in Theory323. The base function epsilon has order one on its
exceptional conic (the blowup has homogeneous coordinates `(z,r,epsilon)`),
so the central fibre of the strict conic surface includes `E_new` with
multiplicity one, as well as both strict lines. Omitting `E_new` would give
square -4, whereas the moving rational component has square -2. For the
second formula the moving-node blowup ideal
`(y,x-a,t-a^2)` specializes to the resolution of the central node at x=-1;
its exceptional curve is precisely `E_new`. The total K3 family remains
smooth. The original exceptional curve at x=1 specializes to `E_old`.

The section meets `E_old`, not either C component. Indeed at t=1 its
blowup tangent direction is `[Xi:Y:T]=[0:0:1]`; the parameterization
`[1:i(a-1)v:1-v^2]` attains this at `v=infinity`. This point differs from
both attachments v=+/-1, including at a=-1. Hence `O.beta=0`.

All components at t=0, infinity and t=a specialize to fibres disjoint from
the t=1 fibre and pair zero with beta. The remaining calculations are

    beta.E_old=beta.E_new=beta.F=beta.d=0,
    d^2=n^2=-2, d.n=0, beta^2=-4.                       (2)

Thus beta is orthogonal to the entire specialized nearby fibre/section
lattice N. Asakura's explicitly identified fibres give, away from a=-1,
the rank-19 nondegenerate trivial lattice

    <F,O> orthogonal-sum D6(-1)^2 orthogonal-sum
                  A3(-1) orthogonal-sum A1(-1)^2.      (3)

Here `<F,O>` has matrix `[[0,1],[1,-2]]`; in each singular fibre choose
the components missed by O. These are actual geometric generators, not a
nineteen-dimensional abstract subspace selected to make beta orthogonal.
The fibre classification and equality `NF_Q=NS_Q` at non-CM a!=-1 retain
source-scoped authority. The elementary intersection/specialization
calculation (1)-(2) is independently reconstructed here.

In particular, in the geometric generic fibre, N is the full rational
Néron–Severi space. Smooth proper specialization is injective on these
divisor classes. Their span is nondegenerate, so `beta notin N` follows
already from (2): membership would imply `beta^2=0`. The orthogonal
projection of beta away from N is therefore **beta itself**. Parameter-unit
corrections to the supplied cycle add boundaries in N; they do not change
this projected class. This applies to divisors defined over the nearby
generic family (and their rational span), not arbitrary divisors existing
only on the special fibre.

The central surface has Picard rank 20. Since beta is an algebraic divisor
there, projection modulo the **full central NS** kills it. That is a
different quotient and must not be substituted for nearby specialization.
At an exceptional nearby CM parameter, N may likewise be smaller than NS;
the N-quotient assertion remains true, but the full indecomposable-regulator
inference needs its additional NS guard.

For a central fibre combination `w=x0 E_old+x+ C_plus+xn E_new+x- C_minus`,
the exact local decomposition is

    b=(x+-x-)/2, d0=(x++x-)/2,
    w=x0 E_old+d0*d+(xn-d0)*n+b*beta.                   (4)

Thus the orthogonal residual modulo the specialized local span is b beta.
On the nonidentity A3 root lattice the columns `(d,n,beta)` have determinant
-2; the index is two. In particular C_plus projects to beta/2. This is an
index assertion for the displayed fibre-root sublattice, not a computation
of the saturation of the full integral K3 Néron–Severi lattice.

## 2. A universal lower bound for the Hodge-projected residue

Choose a simply connected small disk around a=-1 inside the smooth K3 base,
and flatly extend beta. The disk need not have a numerically certified
radius. Extend N by its nearby divisor local system. All its classes remain
of type (1,1). Let Ω_a be a nonzero holomorphic K3 form and write `( , )`
for the real cup-product form, complex-bilinearly extended. Then

    (Ω,Ω)=0, D=(Ω,bar Ω)>0,
    v_a=P_a^(1,1) beta
       =beta-[(beta,bar Ω) Ω+(beta,Ω) bar Ω]/D.         (5)

This is the ordinary real Hodge projection, not a declaration that flat
beta remains algebraic. It remains orthogonal to N, since Ω and beta do.
Define on the real (1,1) receiver modulo N

    ell_a(w)=-(beta,w)/4.

It is well defined because beta is orthogonal to N. Formula (5) gives the
exact coefficient identity

    c(a)=ell_a(v_a)
        =1+|(beta,Ω_a)|^2/(2(Ω_a,bar Ω_a)) >= 1.       (6)

At a=-1 the second term vanishes, so c(-1)=1. Both the inequality and
normalization are invariant under rescaling Ω. In particular v_a cannot
vanish anywhere on this chosen smooth marking disk. This proves a residue
lower bound `c0=1` without evaluating a period or accepting a user-asserted
numerical bound. The proof uses positivity of the K3 Hodge plane; a finite
rational companion checks its algebraic formula, not Hodge theory itself.

Apply the source's admissible-normal-function expansion to the actual
cycle modulo N. Its residue is m beta by Section 1. Verticalization changes
only divisor-times-unit terms; their image is killed by this quotient and
by ell. In the real regulator normalization used in Asakura's Step 3, the
scalar projection consequently has the shape

    b_m(a)=m*c(a)*log|epsilon|/pi + r_m(a),             (7)

where r_m is bounded on a sufficiently small disk. One may take r_m=m*r_1
for the literal cycles xi_(a,m)=m xi_(a,1), by regulator linearity. Source
admissibility and the bounded remainder remain source-scoped; (6) is the
new receiver-local estimate, not a new proof of admissibility. The Hodge
projection and ell are smooth and bounded on a smaller closed disk, so a
bounded vector remainder indeed gives a bounded scalar remainder.

If an independently proved bound `|r_m|<=M_m` and a certified domain radius
rho are supplied by a future analytic construction, the sufficient test is

    0<|epsilon|<min(rho,1),
    |m|*|log|epsilon|| > pi*M_m.                        (8)

For m!=0 this implies b_m(a)!=0 in the real N-quotient. Under `NS_Q=N`
it gives a nonzero indecomposable real regulator, hence also rational
regulator indecomposability. No such numerical M_m or rho is constructed
here. The precise residual has therefore shrunk from
`(positive projected residue lower bound, remainder bound, neighborhood)`
to **`(remainder bound, effective neighborhood)`**. Merely entering M or rho
into a fixture cannot certify (8). No assertion at a=3 follows. For m=0
the cycle, boundary and regulator are all zero.

The branch-fixed KLM membrane formula is a separate route. Changing its
membrane by a closed integral two-cycle changes a raw complex integral by
a period. Nonzero raw value, even with a certified numerical enclosure,
does not decide the rational period/decomposable quotient. This work does
not evaluate that membrane, its lattice quotient, or its transcendental
periods. Equation (7) works in the real quotient with its displayed source
normalization; it must not be conflated with an unquotiented holomorphic
membrane integral.

## 3. All retractions on the marked quadric middle lattice

Keep the actual split quadric Q and planes A,B; write eta=A-B. Its integral
middle Chow pairing is the identity on `(A,B)`. On `Y=S x Q`, for every
higher degree n and codimension p for which these groups are defined,

    I: CH^p(S,n) -> CH^(p+2)(Y,n), xi |-> p^*xi*q^*eta,
    R_k(z)=p_*(z*q^*(k A+(k-1) B)), k in Z.             (9)

Then `R_k I=id` integrally, since
`eta.(k A+(k-1) B)=[point]`. Conversely every retraction obtained by a
middle integral Q-cycle has this form: its row `(u,v)` must satisfy u-v=1.
The marked A and signed marked B choices are k=1 and k=0 respectively.
Their projectors are integral, idempotent, and generally non-self-adjoint.

Let tau exchange A and B. Eta transforms by -1. Equivariance of I and R
therefore uses the **sign action on the source**, not the trivial action.
For a row `(u,v)`, `R tau=-R` forces v=-u, while RI=1 forces 2u=1.
There is a unique rational equivariant retraction

    R_sym=(1/2,-1/2)=(R_1+R_0)/2,
    P_sym=(1/2)[[1,-1],[-1,1]].                         (10)

No integral retraction in this middle-factor correspondence class satisfies
that equivariance. Conjugating `P_k=I R_k` by tau sends it to `P_(1-k)`;
in particular tau exchanges the two marked projectors. The invariant
projector (10) is also self-adjoint. Its denominator-two obstruction is
exactly the index-two lattice `Z(A+B)+Z(A-B)` inside `ZA+ZB`.
These scoped statements do not deny marked integral splittings, nor make
an absolute claim about all possible additional correspondences or torsion
quotients on arbitrary varieties.

## 4. Specialization, localization and decomposable quotients

Take the product of the same smooth K3 family over the local base with the
constant marked Q. Every cycle defining I and R_k extends over that base.
Flat pullback, intersection with these extending Q-cycles and proper
pushforward therefore commute with specialization and with the localization
boundary. For the actual higher cycle this gives the literal commuting
square

    partial I(xi_(a,m)) = m beta x eta,
    R_k(partial I(xi_(a,m))) = m beta.                  (11)

The support-level proof is also direct: multiply each of the two function
cycles by A and B with opposite signs; the vertical valuations remain
`m,0,-m` on their resolved specializations and intersection with the dual
Q-cycle has total degree one. Ordinary specializations of nearby d,n are
exactly (1) in each marked Q component. No mere equality of ranks is used.
The sixfold boundary has square `beta^2*eta^2=-8`; it remains nonzero modulo
the external product of specialized nearby N with the Q middle lattice,
because applying R_k would otherwise put beta in N.

Define integrally

    Dec^p(T,1)=image(CH^(p-1)(T) tensor C^* -> CH^p(T,1)).

Both I and R_k preserve this specified decomposable subgroup:

    I(D.u)=(p^*D*q^*eta).u,
    R_k(Z.u)=p_*(Z*q^*(k A+(k-1)B)).u.                 (12)

Consequently (9) descends to a split injection of the integral quotients.
After tensoring Q, (10) supplies the canonical plane-symmetric split.
Regulator product/proper-map compatibility supplies the analogous split
transport after taking the corresponding decomposable regulator images;
that compatibility retains source authority and does not generate a
nonzero source regulator. This quotient is not silently enlarged to all
products involving other higher cycles.

Equations (11)-(12) are compatible: parameter-unit boundary corrections
from nearby divisors stay in the specialized nearby divisor image after
transport. This does not mean every central decomposable class lifts, or
that the full central NS quotient should replace the nearby quotient.
No correspondence to the old octic or Weil receiver is supplied.

## 5. Executable boundaries and retained authority

`apoly/theory324_hodge.py` exposes `fixture(mode)`, strict `analysis(spec)`,
`receive_packet(spec)` and `evidence()`. It checks actual fixed I4/root
matrices, specialization columns, all local residual coefficients, the
rank-19 fibre-lattice Gram determinant, marked/equivariant product identities,
and the tensor specialization/retraction square. The detector reports (6)
symbolically and never estimates an analytic period or remainder. Literal
coefficient, field, family, orientation, quotient and grading labels are
validated; malformed rationals, booleans as multiplicities, changed
components, central-NS substitution and injected analytic certificates
reject. Integral coefficients are permitted for marked splitting but not
for the symmetry-invariant retraction.

The all-parameter assertions rest on the written formulas and geometric
arguments, with exact finite companions. No kernel-checked theorem about
K3 geometry, Hodge projection or normal functions is claimed. Asakura's
fibre/rank and admissibility inputs, and KLM regulator functoriality, retain
their pinned versions and source scope in `theory324-corpus-hodge.md/json`.
All standing same-receiver Hodge/Kähler hard gates remain open.
