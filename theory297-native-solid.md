# Theory297 — the native commutator law and an infinite conormal family

Advisory proof at baseline `2f35de45688e7b3626891f539dc7034583c61316`.
Retain the actual native algebra, fields and one-sided Psi of Theory296.
No source intake is needed. Coefficients are characteristic zero and
`automatic_promotions=0`.

## 1. The commutator is not zero

Write B=Psi(b), u=1-2theta, delta=u^2 in F^*,
sigma=Ad_u, D=(sigma(B)-B)/2, P0=(B+sigma(B))/2, P=P0u.
Thus uD=-Du and uP0=P0u. Direct NONCOMMUTATIVE expansion gives

    [P,D]=-(P0D+DP0)u
           =-(sigma(B)^2-B^2)u/2
           =(B^2u-uB^2)/2
           =[theta,B^2]=[theta,Psi(b^2)].                 (1)

This is an exact native identity. It introduces a specified second field
power, not an unsupported Ore/PBW relation between P and D alone.

Put p=h-2s=bu=g-s. The inherited construction proves p transcendental over
L. For each nonzero lambda in F, choose an automorphism alpha_lambda of the
fixed algebraic closure Omega fixing L and sending h to h+lambda. Such an
automorphism exists because h is transcendental over L: define it on L(h),
extend after a transcendence basis, then to the algebraic closure. Keep beta
fixing T with beta(theta)=1-theta, beta(s)=g and beta(h)=h. These are ACTUAL
field automorphisms, not numeric replacements for the native fields.

The Theory291 receiver construction works for each such pair. At level one,
it kills the whole ideal I^2, while

    rho_lambda(D)_(0,2)=lambda/u,
    rho_lambda(P)_(0,0)=p,
    rho_lambda(P)_(2,2)=lambda-p,
    rho_lambda([P,D])_(0,2)=lambda(2p-lambda)/u !=0.        (2)

For the last computation only the diagonal entries of P can contribute,
because D has only its (0,2) ideal entry. Thus `[P,D]` has exact I-adic
order one, in the actual algebra and after ordinary completion. It does not
vanish. A different valid receiver family is being used for a new separator;
no old evidence from the earlier fixed family is overwritten.

## 2. The proposed conservation law has a genuine second-layer defect

The inherited identities `[s,D]=-PD` and `[s,P]=delta D^2` imply

    [s,P^2+delta D^2]=delta D[D,P].                        (3)

At level two use lambda=1. The automorphism q=beta alpha sends
`p -> 1-p`, `u -> -u`, hence fixes `(2p-1)/u`. The unique two-step ideal
path from index 0 to 4 gives

    rho_2(delta D[D,P])_(0,4)=1-2p !=0.

Since rho_2 kills I^3, (3) has EXACT order two. In particular
P^2+delta D^2 is not conserved by ad_s. This is a native obstruction with a
specified first nonzero layer, not just a failed finite matrix search.
The same unique-path argument shows `[P,D]^n` has exact order n: its
(0,2n) entry is `((2p-1)/u)^n`, nonzero for every n>=1.

## 3. An explicit countable independent joint conormal family

For m>=1 define native elements `k_m=[theta,Psi(b^m)]`. Multiplicativity
on T gives Psi(b^m)=B^m. They satisfy the exact derivation recursion

    k_(m+n)=k_m B^n+B^m k_n,
    u k_m=-k_m u,  k_1=u^(-1)d,  k_2=[P,D].              (4)

The same first receiver has

    rho_lambda(k_m)_(0,2)
        =-u[(b-lambda/u)^m-b^m].                         (5)

Indeed sigma_1(b)=b and sigma_2(b)=b-lambda/u; theta_0-theta_2=-u.
The right side is a degree-m polynomial in lambda whose leading coefficient
is `(-1)^(m+1)u^(1-m)`, a nonzero element of L.

Suppose a FINITE left-L linear combination `sum_(m=1)^M ell_m k_m` lies in
I^2. Apply rho_lambda for every nonzero lambda in the infinite field F.
The resulting polynomial over Omega is zero at infinitely many points.
Its top coefficient forces ell_M=0; descending induction forces every
coefficient zero. Therefore the classes of all k_m are left-L linearly
independent in the ACTUAL I/I^2.

The old `c=[Psi(h),s]` may be included too. Its entry is p lambda. In a
relation `ell_0 c+sum ell_m k_m in I^2`, coefficients of lambda^m for m>=2
first kill all ell_m with m>=2. The remaining coefficient is
`ell_0 p+ell_1=0`, since rho_lambda(k_1)=lambda. Transcendence of p over L
forces ell_0=ell_1=0. Hence

    L[c] direct_sum bigoplus_(m>=1) L[k_m]  -> I/I^2

is injective. These are left modules; L is not silently central. Each
assertion about an infinite family means its finite linear relations.
Continuity of the finite receivers gives the same separation in the
ordinary completed conormal layer.

This proves an explicit infinite joint hierarchy generated from the actual
unit B and theta. It does NOT prove that the displayed family spans I/I^2,
that the joint algebra has no other relations, or that B,theta,L have a
finite Ore presentation. A proposed finite left-L conormal table containing
this whole family is ruled out by (5).

## 4. Topology and the remaining receiver question

All receivers above use the ordinary I-adic filtration and source-automorphism
coefficient fields, with their inherited ordinary finite-quotient topology.
The first nonzero-layer tests do not require injectivity of all A into its
completion. They supply neither a continuous embedding of the actual
2-adic coefficient fields into a proposed analytic/solid receiver nor a
universal property in a solid category. Adjoining the unrelated central
cochain parameter h and identifying its filtration with I would not repair
that missing topology.

The successor is now sharper: a faithful completed joint presentation must
account for (4) and the independent conormal classes (5), together with their
noncentral L actions. Any continuous/solid receiver must retain those
classes and specify its actual coefficient maps and topology. No such
receiver or whole-algebra faithfulness is claimed here.
