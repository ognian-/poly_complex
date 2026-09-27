# Theory293 — a faithfully detected native quadratic skew-series subalgebra

Advisory written proof at baseline
`1b1ef28e29de58fc6d965c86274361dd31107352`; root adjudicates,
`automatic_promotions=0`. All inherited native guards of Theory286 and
Theory291--292 remain. This is an ordinary I-adic theorem, NOT a solid upgrade.
No source ingestion is required for these algebraic arguments.

## 1. A second specified commutator inside the same native algebra

Retain the ACTUAL fields F=L intersect T, H=L+T, native A with normal form
L tensor_F T and augmentation ideal I, and its one-sided Psi laws. Retain
the actual Theory286 theta in L satisfying

    theta^2-theta+pi=0,
    E=F(theta), [E:F]=2, tau(theta)=1-theta.             (1)

Irreducibility and theta notin F are the inherited constant-coefficient
argument with discriminant norm 61, not a claim inferred from a matrix model.
Retain the old actual h in T and s in L and the SAME fixed alpha,beta used
in the compatible receiver family; alpha(h)!=h and beta(s)!=s.
Theory286 has s in T(theta). Therefore beta MUST move theta, since it fixes
T and moves s. Equation (1) forces beta(theta)=1-theta. Also alpha fixes
theta because theta belongs to L. No new choices at finite levels occur.

To distinguish the two native elements explicitly, write

    c=[Psi(h),s]                (the old infinite-series commutator),
    d=[Psi(h),theta]            (the new quadratic-coefficient commutator).

The result below enlarges F[[d]], not by assertion the old F[[c]]. Both live
inside the SAME Ahat_I and are detected by the SAME compatible receiver.

## 2. The commutation relation is proved NATIVELY

Writing X=Psi(h), the quadratic relation in ACTUAL L gives

    d theta+theta d = [X,theta^2] = [X,theta-pi] = d.

Here pi is in the common central coefficient field F. Hence

    d e=tau(e)d                  for EVERY e in E.       (2)

Every e is a+b theta with a,b in F, so this follows immediately from the
displayed identity, including all inverses since E is a quadratic field.
This is a native relation established before using any receiver. It is NOT
the inference of a native relation from a gap relation in B_infinity.

Consequently evaluation defines an algebra homomorphism

    E[t;tau] --> A,    sum_j e_j t^j |-> sum_j e_j d^j,                (3)

where coefficients are on the LEFT and t e=tau(e)t. For the inherited
sigma_i, Theory291's same two-step formula gives

    rho_n(d)_(2j,2j+2)
      =sigma_(2j)(1-2theta)*sigma_(2j+1)(alpha(h)-h) !=0.             (4)

All images of I still advance at least two matrix indices. Thus at n=r,

    rho_r(d^r)_(0,2r)
      =prod_(j=0..r-1)
           sigma_(2j)(1-2theta)*sigma_(2j+1)(alpha(h)-h) !=0,         (5)

and rho_r(I^(r+1))=0. If a nonzero polynomial in (3) has first nonzero
coefficient e_r, all lower terms are absent and all higher terms vanish
at receiver level r. Left multiplication by e_r is the actual diagonal
matrix D(e_r), so its (0,2r) entry is e_r times the nonzero product (5).
For r=0 the augmentation reads e_0. This proves BOTH

    E[t;tau] injects into A,
    preimage of I^r = t^r E[t;tau].                    (6)

For the second assertion, if the first exponent is j<r, rho_j rejects
membership in I^r subset I^(j+1). The opposite inclusion follows from d in I.
Thus there are no additional native relations on this generated subalgebra.

## 3. The faithful ordinary skew-series completion

The actual product of series is

    (sum_i e_i t^i)(sum_j f_j t^j)
      =sum_n (sum_(i+j=n) e_i tau^i(f_j)) t^n.          (7)

Every coefficient is a finite sum. Reduction modulo t^r and then (3)
constructs a continuous F-algebra map

    E[[t;tau]] --> Ahat_I --> B_infinity,
                    t |-> d.                          (8)

It is injective by the exact same first-nonzero-coefficient argument (5),
now applied to finite representatives at level r. Its restricted ordinary
I-adic filtration is precisely the t-adic filtration. Neither continuity
of alpha,beta in any analytic topology nor I-adic separation of all A is
needed. Both ordinary receiver topologies of Theory292 accept the map.

This is a strictly larger native subalgebra than F[[d]]: theta is in (8)
but cannot be an F-series in d, since augmentation would put theta in F.
It is genuinely noncommutative, since

    d theta-theta d=(1-2theta)d !=0

by (5) and the nonzero coefficient. With z=d^2, tau^2=id gives the useful
normal form

    E[[d;tau]]=E[[z]] direct_sum E[[z]]d,
    d e=tau(e)d, d^2=z.                                (9)

It is free of rank four over its center F[[z]], with basis 1,theta,d,theta d.
For the center assertion, commuting a(z)+b(z)d with theta forces b=0
(the coefficient (1-2theta) is nonzero); commuting a(z) with d then forces
tau(a)=a, coefficient by coefficient. Conversely F[[z]] is central.
This complete relation table is NATIVE on the specified subalgebra only.

## 4. The original c: a stronger separated module but no algebra overclaim

For the old c, the same leading-entry proof gives an injective left-module
map (and, with the obvious right convention, a right-module map)

    product_(j>=0) L c^j --> Ahat_I --> B_infinity,
       (ell_j) |-> sum_j ell_j c^j.                    (10)

Its first nonzero coefficient ell_r multiplies the old nonzero (0,2r)
entry. This is a precise improvement over F-series separation as a MODULE.
No closure under multiplication is asserted for (10): moving c past an
arbitrary ell in L requires native commutation information not supplied
by a receiver coefficient relation.

Thus (8) is a new faithful quadratic skew-series algebra in the same native
completion, while (10) addresses the old c directly. We do NOT claim (8)
contains the old F[[c]], and do not claim that the subalgebra generated by
old c and theta is separated. No nonzero common kernel of the entire family
has been produced. These are explicit residuals, not replaced by an
unlicensed inference from B_infinity's gap algebra.

## 5. Validation and remaining completion debt

`apoly/theory293_solid.py` checks the quadratic conjugate diagonal pattern,
the exact native-derived commutation identity in matrices, leading entries
and twisted coefficient multiplication through order four. The written
native quadratic argument and arbitrary-order path argument prove (2)--(10).
Independent rational assignments to symbolic entries are not actual L,T,H.

All-A separatedness, the common kernel of rhohat, the algebra generated by
old c and E, full native conormal relations, and higher Tor/Ext remain open.
A solid/analytic upgrade still needs continuous ACTUAL coefficient
embeddings and a comparison/universal property for the inherited completion;
neither ordinary topology supplies them. Reopen under changed quadratic
field, native product, characteristic, fixed automorphism pair, or actual
continuity/comparison data. No solid cast is admitted.
