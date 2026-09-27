# Theory285 — one-prime native units and a nonzero commutator-ideal square

Advisory receiver-local proof at baseline
`4363af2c3b90c30877ca7ac03c3569b37d6d3961`, with the pre-execution scope in
`theory285-solid-design.json`. Main alone adjudicates authority;
`automatic_promotions=0`. The actual native model, composition convention,
and counit are those independently reconstructed in Theory284. No ordinary
hostile algebra is substituted for the native endomorphism algebra.

## 1. Receiver and conclusions

Retain

    k=Frac(Z[[t]][1/t]), L=Frac(Z2[[t]][1/t]), H=Q2((t)),
    G=Z[1/2][[t]][1/t], T=Frac(G), E=End_K(W),
    chi:E -> H, I=ker chi=j(J).

Theory284 gives the actual vector-space normal form `L tensor_k T`, its
noncommutative normal-order product, and the specified k-linear Phi:H->E:

    Phi(x) ell=Phi(x ell),
    Phi(u) Phi(y)=Phi(u y)             (ell in L, u in T, y in H),
    Phi(ell)=ell, chi(Phi(x))=x.

Let omega=2 beta be the SUPPLIED unit root in Z2 of
`omega^2-omega+4=0`; set

    pi=1-omega, d=omega-pi=2omega-1, k1=k(omega),
    O=Z[omega], C1=O[[t]][1/t],
    G_pi=O[1/pi][[t]][1/t], T_pi=Frac(G_pi).

Here `v2(omega)=0`, `v2(pi)=2`, `omega*pi=4`, and d is a 2-adic unit.
The coefficientwise denominators in G_pi are NOT uniformly bounded. The
actual supplied coefficient algebra is `E1=Cent_E(omega)`. The new results
are:

1. The specified separability average `Psi(x)=e(Phi(x))` restricts to an
   actual field embedding `T_pi -> E1`, and gives the native normal form
   `L tensor_(k1) T_pi` with the same one-step normal-order rule.
2. `g=sum_(n>=0) pi^(-n^2)t^n` supplies the specified F-linear nonscalar
   unit `Psi(g)`, inverse `Psi(g^-1)`.
3. For `s=sum_(n>=0) omega^(-n^2)t^n in D0`, the specified commutator
   `w=[Psi(g),s]` is NONZERO and belongs to `I^2`. Thus the actual native
   commutator ideal is not square-zero.
4. Averaging is not multiplicative on the entire old field T: there are
   explicit a,b in G whose averaged images do not commute.

No general classification of units or of the powers I^n is claimed.
Nonzero I^2 alone does not prove that I is idempotent, nonnilpotent, or
contains a nonzero idempotent. The square of the supplied-receiver ideal
`I1=I intersect E1` is not computed here: the factors of w used below are
off-diagonal underlying maps, not F-linear maps.

## 2. Elementary one-prime coefficient algebra

In the free Z-basis `(1,omega)` the multiplication matrix for omega is

    A = [[0,-4],[1,1]],

and multiplication by pi is `1-A`, of determinant 4. For each N>=0,
the map `O/(pi^N) -> Z2/(pi^N)` is an isomorphism: the source has order
`4^N` by its determinant, and the map is surjective because its target is
`Z2/(2^(2N))` up to a unit and already the integers surject. Consequently

    O[1/pi]/O = Q2/Z2,
    Z2 intersect O[1/pi]=O.

The first equality means the induced additive quotient isomorphism in
the fixed embedding O->Z2. Applying the finite principal-part lift to
each coefficient, with one common lower t-bound, gives

    H=D0+G_pi,              D0 intersect G_pi=C1.             (1)

Since O is finite free of rank two over Z, `C1=C direct_sum omega C`
and `Frac(C1)=k1`. The irreducibility over k is inherited from the
Theory282 coefficient-row argument.

Let `S1=C1 minus {0}`. Theory284's D0 cofinality, with `C subset C1`,
already gives `S1^-1 D0=L`. Here is the separate G_pi cofinality proof.
For nonzero f in G_pi remove its t-order and multiply by a power of pi
so that its constant coefficient lies in O and is nonzero. Set q0=1.
At stage n choose `q_n in O[1/pi]` such that

    f0 q_n + sum_(i=1..n) f_i q_(n-i) belongs to O.

This is possible because multiplication by nonzero f0 is surjective on
`O[1/pi]/O=Q2/Z2`. The formal series q has constant coefficient 1,
so q and q^-1 belong to O[1/pi][[t]], and `fq in O[[t]]` is nonzero.
Thus `1/f=q/(fq)` after undoing the harmless t,pi factors, proving
`S1^-1 G_pi=T_pi`. No global ideal-principality theorem is used.

Localizing (1) and clearing its central denominators now proves

    H=L+T_pi,              L intersect T_pi=k1.              (2)

These are coefficient algebra statements, not consequences inferred
from native invertibility. In particular they do not identify T_pi
with T(omega). That larger field has a strictly larger intersection
with L, as Section 6 also exhibits.

## 3. The actual coefficient-linear two-object model

Use the complete, admitted strict model of Theory284. Its R_k has
endomorphism cohomology k; V has endomorphism field L before killing R_k;
the actual counit is `R_k tensor_k L -> V -> W`. All the named arrows
below are cochains in that model, not formal variables standing in for
unrealized native arrows.

Pass to the supplied finite separable coefficient receiver. The induced
cellular generator is `R_F=R_k direct_sum R_k`, with strict k1 action A.
V has its existing strict omega action. The k1-linear cellular counit

    R_F tensor_(k1) L -> V -> W

has the SAME underlying counit: induced/free restriction identifies its
first term with `R_k tensor_k L`. End_(k1)(R_F) has cohomology k1 and
the same finite-separability retract used in Theory282 computes the
coefficient-linear maps. Compactness follows from finite induction and
the separability retract of induced V. Thus the actual bar/counit
comparison of Theory284 and its compactness addendum applies unchanged.
No new native duality or interchange with completion is required.

Write r_b,c_b,l_x for the strict Theory284 arrows. Define the row and
columns

    r=(r_1,r_omega),
    c_x^F=(c_((omega-1)x/d), c_(x/d))^tr,
    l_x^F=(l_((omega-1)x/d), l_(x/d))^tr.

The c-column is used for x in L, and l for x in H. Direct matrix
multiplication checks `omega r=r A` and `A l_x^F=l_x^F omega`, and
the same equality for c. The strict differential and compositions are

    d c_x^F=l_x^F,          r c_x^F=x,          r l_x^F=0.

The last zero is the same endpoint-supported cochain zero as Theory284.
With the induced contraction e_R on R_F, define the ACTUAL class

    Psi(x)=[r e_R l_x^F].                                  (3)

Expanding the row-column expression gives

    Psi(x)=(omega-1) Phi(x/d)+Phi(omega x/d)
          =e(Phi(x)),
    e(f)=(omega f+f omega-f)/(2omega-1)_right.              (4)

Thus this is the inherited separability average, not a newly selected
linear section. It lies in E1, is k1-linear, restricts to the identity
on L, satisfies `Psi(x) ell=Psi(x ell)` for ell in L, and has chi(Psi(x))=x.
Its actual counit boundary is `bar(x) tensor 1` over k1.

### The new primitive and exactly where its guard matters

For g in G_pi let M_g be coefficientwise multiplication by g in the
two-dimensional Q-basis `(1,omega)`. Its entries belong to Q((t)), with
one lower bound; indeed `pi^-1=omega/4`, so all its coefficients are
dyadic rational matrices. At 2 let

    P_omega=(A-pi I)/d,       P_pi=I-P_omega.

These are integral Z2 matrices: d is a unit. They are the two eigenbranch
projectors. The conjugate series sigma(g), with omega and pi exchanged,
has integral 2-adic coefficients, because its denominators are powers
of omega. At odd primes M_g is integral since det(1-A)=4 is a unit.

The following is therefore a genuine degree-zero R_F,R_F cochain in
the Theory284 rational/adelic mapping table:

    rational component a=-M_g,
    integral component b_2=-sigma(g) P_pi,
    integral component b_p=-M_g for p odd.                 (5)

It commutes with A. Its differential `b-a` is supported at 2 and equals
`g P_omega`. But the outer product `l_g^F r` is exactly this matrix,
because its coefficient matrix is

    g [[(omega-1)/d, omega(omega-1)/d], [1/d,omega/d]]
      =g P_omega.

Moreover `r k_g=0` on the selected integral branch, while the rational
component gives `k_g l_y^F=-l_(gy)^F`. The same signed Leibniz expansion
as Theory284 consequently gives

    d(r e_R k_g e_R l_y^F)=-Psi(g)Psi(y)+Psi(gy).

Hence

    Psi(g)Psi(y)=Psi(gy),       g in G_pi, y in H.          (6)

The primitive (5) is exactly why G_pi works. For a general old dyadic
series in G the conjugate branch need not be integral, so (5) is not
an available integral adelic cochain. Dropping that branch guard would
make a false multiplication inference; Section 6 proves it is false.

## 4. Field, normal product, and the specified F-linear unit

Central cofinality in Section 2 extends (6) to g in T_pi. The map
`Psi:T_pi -> E1` is unital and injective: W is nonzero and a nonzero
unital map from a field is injective. Comparing the actual boundary
sequence over k1 with the tensor of `0->k1->T_pi->H/L->0` proves

    eta1:L tensor_(k1) T_pi -> E1,
         ell tensor u |-> ell Psi(u)

is a vector-space isomorphism. For `um=b+a` with `b in L, a in T_pi`,
the actual composition is

    (ell tensor u)(m tensor v)=ell*b tensor v+ell tensor a*v. (7)

Splitting changes lie in `L intersect T_pi=k1` and cancel by balancing.
This is a noncommutative native normal product, not the usual commutative
tensor-product multiplication. Its quotient to H has the inherited
kernel `I1=j1(J1)`. It is not an embedding of H as scalars.

The series

    g=sum_(n>=0) pi^(-n^2)t^n

belongs to G_pi, has constant coefficient 1, and its formal inverse
belongs to O[1/pi][[t]] by the coefficient recurrence. Thus Psi(g) is
an actual F-linear unit with the specified inverse Psi(g^-1). Its
coefficients have valuations `-2n^2`, so the inherited affine bound
for elements of L gives `g notin L`. Since chi fixes scalar L,
Psi(g) is nonscalar. It consequently does not normalize L, by the
inherited unit-normalizer theorem; F-linearity is not L-linearity.

## 5. A reusable algebraic-root valuation bound

We require a stronger fact to produce a provably transcendental scalar
without pretending to numerically sample a transcendental 2-adic.

**Lemma.** Every x in H algebraic over L has an affine lower bound on
the 2-adic valuations of its Laurent coefficients.

Proof. Remove a finite t-pole of x, clear the polynomial equation's
L-denominators, then remove a finite t-pole of its coefficients. We have
`P(t,x)=0` with P a polynomial in y over Z2[[t]]. Characteristic zero
allows a separable minimal equation, so `P_y(t,x)` is nonzero. Let its
t-order be r>=0. Choose N>=r+2, and let a be the polynomial consisting
of the coefficients of x below t^N. Put `x=a+t^N z`. Taylor expansion,
divided by `t^(N+r)`, gives

    0=A0(t)+B(t)z+sum_(i>=2) t^(N(i-1)-r) C_i(t) z^i,
    B(0) != 0.                                            (8)

Here A0,B,all C_i have a common uniform lower valuation bound: P had
integral coefficients, a has finitely many Q2 coefficients, and the
division removes only finitely many t-powers. The constant term of
P(t,a) has the necessary t-order N+r by Taylor expansion around x.
Also `ord_t P_y(t,a)=r`, since N>r. Write `e_i=N(i-1)-r`; our choice
ensures `e_i>=i` for every i>=2.

Take C>=0 bounding the negative valuations of all coefficients in (8)
and the absolute valuation of B(0). Choose M>=2C, also large enough
for `v2(z0)>=-M`. Inductively suppose `v2(z_j)>=-M(j+1)` for j<n.
In the equation for z_n, a term B_j z_(n-j), j>=1, after division by
B(0), has valuation at least `-2C-Mn >=-M(n+1)`. A nonlinear term of
degree n, with coefficient t-order at least e_i>=i and i factors z,
has index sum at most n-e_i; its valuation after division is at least
`-2C-M(n-e_i+i) >=-M(n+1)`. All such indices are smaller than n.
The remaining A0 coefficient has the same bound. Thus the recurrence
proves `v2(z_n)>=-M(n+1)` for every n. Restoring a and the finite shifts
proves the lemma. This proof uses no convergence theorem or source import.

In particular the series g of Section 4 is transcendental over L.
Now put

    s=sigma(g)=sum_(n>=0) omega^(-n^2)t^n in Z2[[t]].        (9)

Each coefficient of g has a unique expression `a_n+omega b_n` with
`a_n,b_n in Z[1/2]`, so `g=a+omega b`, `s=a+pi b` for explicit a,b
in G. The extension T(omega)/T is quadratic: omega is in L but not
in T because `L intersect T=k` and omega is not in k. Its involution
sigma fixes T and preserves k1. If s were algebraic over k1, applying
sigma would make g algebraic over k1 and thus over L, a contradiction.
Therefore s is transcendental over k1 (and over k). Notice that
`s in L intersect T(omega)` but `s notin k1`. This also proves directly
that T(omega) is not the new one-prime field T_pi.

## 6. An explicit nonzero element of the ACTUAL I squared

The inherited centralizer proof applies to every scalar s in L
transcendental over k: multiplication by `s_source-s_target` on
`(H/L) tensor_k L` is injective. Thus `Cent_E(s)=L`. Since Psi(g) is
nonscalar, the specified native map

    w=[Psi(g),s] != 0.                                    (10)

We now locate it in I^2, not merely in I. Define actual native maps

    A0=e(Phi(a)), B0=e(Phi(b)),
    U=(1-e)(Phi(a)), V=(1-e)(Phi(b)),

with the a,b of Section 5. Diagonal maps commute with omega; off-diagonal
maps satisfy `omega U=U pi` and `omega V=V pi`. Products respect this
two-part grading. Applying chi to either off-diagonal equation proves
`U,V in I`, since d is nonzero in H.

The maps Phi(a),Phi(b) commute because a,b are in the actual field T.
Taking the diagonal part of their commutator gives

    [A0,B0]+[U,V]=0.                                      (11)

k1-linearity of Psi and its scalar restriction give

    Psi(g)=A0+omega B0,       s=Psi(s)=A0+pi B0.

Since omega,pi commute with A0,B0, equations (10)-(11) yield the exact
native identity

    boxed: w=[Psi(g),s]=d[U,V]=d(UV-VU) in I^2, w != 0.    (12)

This proves the actual ideal is not square-zero. In particular at least
one of the specified actual products UV,VU is nonzero; no choice of an
abstract rank-one product is involved. Equation (12) does not select
which product is nonzero or classify other ideal products.

It also proves `[A0,B0] != 0`. Thus the specified separability average
is not multiplicative on all of T, and does not embed T as a field in
E1. The one-prime guard in (5) is essential, not a cosmetic narrowing.
This says neither that every averaged old unit fails to be a unit nor
that a particular averaged Phi(h) is a nonunit. Those are separate tests.

## 7. Hostiles, finite companions, and authority boundary

A basic hostile shows why bare separability averaging never promises
unit preservation. In Mat_2(Q), take the same companion A and the matrix
`S=[[1,1],[0,-1]]` of the quadratic involution. Then S^2=1 and
`A S=S(1-A)`, so its separability average is zero. This is an ordinary
control, not a native nonunit witness. The native failure of multiplicativity
is instead proved by (10)-(12).

The independent finite companion checks rational quadratic arithmetic,
the two eigenprojectors and exact cochain matrix identities, the conjugate
coefficient split and valuations through degree 12, formal inverse
coefficients, and the diagonal/off-diagonal product identity on exact
matrix controls. Its matrix kernel uses rational arithmetic directly,
not the old dg companion. All finite cases form one mathematical family.
They do not execute native categories, infinite adeles, g, or the
transcendence argument, and cannot promote the written proof.

No new source read is required: the actual strict model and native
duality guard are inherited with the frozen pins. Mirror literature was
not read before the main released the blind halo; this native argument
adds no source theorem after release either. Main owns independent
reconstruction, recurrent halo/corpus/trajectory records, authoritative
admission and publication. Remaining debt includes the full ideal-power
filtration, I1 squared, broader unit structure, and geometric realization.
