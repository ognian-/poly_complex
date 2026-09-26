# Theory281 — compact chamber representatives and the corner-intersection receiver

ADVISORY mathematical construction for independent review and main admission.
Baseline `72ab2b6acf701e90971006dad333dd08e0cc8ddf`.
`automatic_promotions=0`. The four-client blind packet was frozen before
frontier/source exposure. All varieties, the actual cycle K=K_+, the rational
projector e, and the product-open map p_+ remain those of Theories277–280.

The new result is an explicit pair of compact rational four-cycles whose
integration currents represent a basis of A_c=eH_c^4(X,Q), certified by
direct, nonzero ambient residue periods. The remaining actual-cycle trace is
reduced to two integer intersection numbers on these specified cycles.
Their intersections with K occur on explicit nontransverse chamber corners;
no numerical value of either intersection or product trace is asserted.

## 1. A compact chamber on the actual affine fourfold

Write F=a^2+(b^4-d^4)^2-q^8-h^8+1, X={F=0}, and zeta=exp(2*pi*i/8).
Consider the oriented compact four-manifold with corners

    Delta={A,B,D,Q,H >= 0:
           A^2+(B^4+D^4)^2+Q^8+H^8=1},
    (a,b,d,q,h)=(i*A, exp(pi*i/8)*B, exp(-pi*i/8)*D, Q, H).   (1)

Equation(1) lands in X because b^4-d^4=i(B^4+D^4). The positive polynomial
has nonzero gradient on its level1, and every coordinate face meets this
level transversely whenever that face is nonempty. Compactness follows from
0<=A,B,D,Q,H<=1. Give Delta the orientation dB dD dQ dH on A>0.

Let s_a change the sign of a; s_b,s_d multiply b,d respectively by i; and
let rho_q,rho_h multiply q,h by zeta. These five commuting algebraic
automorphisms preserve X. Define the finite singular/semialgebraic chain

    Gamma=(1-s_a*)(1-s_b*)(1-s_d*)(1-rho_q*)(1-rho_h*) Delta.   (2)

There are32 signed chamber terms before consolidation. Each automorphism
fixes pointwise the facet where its corresponding coordinate is zero.
Every boundary facet of Delta therefore cancels in(2), including its corner
incidences: partial Gamma=0. This is a compact integral singular cycle,
not an invocation of a Fermat homology basis for a different variety.
An equivariant triangulation of the finitely many semialgebraic chambers
turns(2) into an ordinary finite singular chain without changing the formula.

Let e_* be the SAME rational group-algebra projector acting by pushforward
on compact homology, and put

    Gamma_0=e_* Gamma,             Gamma_1=rho_q* Gamma_0.       (3)

The inverse-stability of e proved in Theory280 makes this the projector
adjoint to the actual compact-support projector, not a new choice. The
finite companion expands Gamma_0 into2048 nonzero rational chamber terms;
Gamma_1 is the literal q-rotation of those terms. It checks exact facet
cancellation, G-invariance, idempotence and rho_q^2 Gamma_0=-Gamma_0.
The expansion is a chain certificate, not an independent mathematical family.

## 2. Direct native periods certify independence

Let Omega=Res_X(da db dd dq dh/F), with residue convention

    Omega=db dd dq dh/(2a) on a!=0.

This is a globally regular algebraic four-form on the smooth hypersurface;
the displayed denominator is only one coordinate expression. Define

    omega_+=b^2 d^2 q h Omega,
    omega_-=q^5 h^5 Omega.                                  (4)

For a phase map (a,b,d,q,h)->((-1)^A a,zeta^B b,zeta^D d,
zeta^Q q,zeta^H h), the character of
omega_(r,s,j,k)=b^(r-1)d^(s-1)q^(j-1)h^(k-1) Omega is

    4A+rB+sD+jQ+kH mod8.                                   (5)

For (r,s,j,k)=(3,3,2,2) and(1,1,6,6), the relation defining G,
2(Q+H)-B-D=0 mod8, makes(5) zero, since B+D is even.
Both are tau_q-odd. Thus e omega_+=omega_+ and e omega_-=omega_-;
rho_q acts by i and -i respectively. This checks actual forms on X, not
just abstract character labels imported from a Thom–Sebastiani tensor.

The following positive integral evaluates their periods directly. For the
two selected modes r=s, the phase b^(r-1)d^(s-1) cancels. On Delta use

    x=B^4, y=D^4, t=x+y, v=x/t, z=t^2, w=Q^8, u=H^8.

The v integral is Beta(r/4,s/4); the remaining three-simplex integral is
Dirichlet. All exponents are positive. Including 1/(2iA), the two fourth-root
Jacobians, t->z and the two eighth-root Jacobians gives exactly

    I_(r,s,j,k):=integral_Delta omega_(r,s,j,k)
      = Beta(r/4,s/4)
        Gamma((r+s)/8) Gamma(j/8) Gamma(k/8) Gamma(1/2)
        / [4096 i Gamma(1/2+(r+s+j+k)/8)].                    (6)

The four factors in4096 are 2 * 16 * 2 * 64. The apparent a=0 singularity
is integrable, and the global residue is regular there; the limit of the
chamber integral gives(6). Positivity of all real Gamma arguments proves
I_+ and I_- are nonzero without numerical approximation.

The closing multiplier from(2) is

    2(1-i^r)(1-i^s)(1-zeta^j)(1-zeta^k)=8                  (7)

for BOTH modes. Hence P_+=8I_+ and P_-=8I_- are actual nonzero periods.
The matrix with forms as rows and cycles Gamma_0,Gamma_1 as columns is

                  [ P_+      i P_+ ]
                  [ P_-     -i P_- ].                       (8)

Its determinant is -2i P_+ P_- !=0. The inherited rank-two identification
of A=eH^4(X,Q) then shows that these forms span A_C and the two explicit
compact cycles span its rational dual. No gamma scalar from an abstract
TS comparison is discarded: (6) is an independent integral on THIS X and
THIS chain. It is an ambient period, NOT a period of the algebraic cycle K.

## 3. Explicit compact-support representatives and their exact limitation

The integration current delta_(Gamma_j), of real degree4 on the oriented
real eight-manifold X, is compactly supported and closed. For a test four-form
omega it acts by integral_(Gamma_j) omega. These currents are explicit
cocycles in the compactly supported de Rham current complex, representing

    eta_j=PD_X(Gamma_j) in A_c, j=0,1.                       (9)

Their rational structures are the finite rational chains(3), not the complex
numbers in(6). They form a basis by(8) and Poincare duality. Smooth compactly
supported representatives exist by regularization of currents (equivalently,
finite dual-cell representatives after triangulation), but neither an actual
regularization nor a triangulation matrix has been executed here.

Crucially, a nontransverse pullback of delta_(Gamma_j) to N or P is not defined
merely by writing nu^* or p_+^* on distributions. One must first regularize or
construct a transverse intersection representative. The proper pullback of
the COHOMOLOGY CLASS eta_j is defined and is exactly the inherited receiver.
This separates a concrete compact-support cocycle from a falsely evaluated
pullback of that cocycle.

The two numbers to determine are now unambiguously

    n_j=Tr_N(nu^* eta_j)= [K] dot Gamma_j.                    (10)

Use the orientation-normalized Betti generator of Q(-2) for these numbers.
Since cl(K) is e-invariant and e commutes with rho_q, they also equal

    n_0=[K] dot Gamma,       n_1=[K] dot rho_q*Gamma.          (11)

Both are INTEGERS: (11) pairs the integral Borel–Moore class of the same K
with a compact integral cycle on the smooth oriented X. This does not assert
that Gamma_0,Gamma_1 form an integral lattice basis. Their e coefficients
have rational denominators, which disappear in this particular pairing by
the already-proved e-invariance of cl(K). The next two translates have values
-n_0,-n_1. No integer value is supplied by the positive ambient periods(6).

## 4. The actual intersection is forced onto chamber corners

This is a receiver-local obstruction, not a failed bounded search. Every
sheet of(2) has a=i*(-1)^epsilon*A, b=i^m*exp(pi*i/8)*B,
d=i^n*exp(-pi*i/8)*D, q=zeta^r Q, h=zeta^s H.
Choose k=(1+i)i^ell, covering every fixed branch k^4=-4.
The necessary actual-cycle equation q^2h^2=kbd compares a real nonnegative
amplitude with a phase whose zeta exponent is odd. Consequently

    Q H=0,                    B D=0.                       (12)

The same odd-phase argument holds for every G or tau translate appearing
in Gamma_0,Gamma_1, as checked exactly by the companion.

For H>0 this forces Q=0 and B=0 or D=0. On the base chamber and its a-sign
copy, the remaining actual K equations give two explicit arcs, with t=H^8:

    D=0: B^8=t(1-t), A=1-t, a=+i A;
    B=0: D^8=t(1-t), A=1-t, a=-i A;       0<t<1.           (13)

On all other chamber sheets the corresponding phase transforms are retained.
Equation(13) follows from a h^8=i(d^8-b^8) and
h^16-h^8-(b^4+d^4)^2=0; it also satisfies the ambient chamber equation.
At H=0, the full normalization result is essential: K intersect {h=0}
has b=d=0, not merely bd=0. Thus the remaining compact intersection is

    B=D=H=0,                   A^2+Q^8=1,                  (14)

with the chamber a/q phases. This is an arc of the actual image curve T.
It includes q=0 at a=±i, so the two full-center boundary charts from
Theory280 cannot be omitted. The t=1 endpoint of(13) is the inherited A1
point b=d=q=a=0,h^8=1. These are not fictitious extra cycle components.

All intersections are therefore on positive-dimensional chamber corners,
not transverse interior points. Counting interior solutions gives zero
but DOES NOT compute(10). Pulling back the current without a transversality
argument is equally invalid. The sharper next task is to calculate the
oriented local intersection contributions of the glued compact chain at
(13),(14), with the eight-sheet normalization and A1 endpoints retained.

## 5. Passage to the product-open quotient keeps the mixed boundary

Retain exactly the inherited sequence

    0 -> B_boundary -> eH_c^4(U) -> A_c ->0,
    rank B_boundary=2, pure weight3; A_c pure weight4.       (15)

The representatives(9) live on full X. They are not blindly restricted to U.
An actual cochain lift can be produced after triangulation by solving the
compact boundary primitive problem on each removed divisor, then subtracting
its extended coboundary. For a smooth divisor chart with tubular projection
pi and homotopy K, if i^*alpha=d beta, one uses

    alpha_U=alpha-d[chi*(pi^* beta+K alpha)]                 (16)

with chi=1 near the compact boundary support and compact tubular support.
Equation(16) is a recipe with a required primitive beta, not a computed
choice. The h and d cuts are e-acyclic; on D' the inherited H_c^4 vanishes,
so a primitive exists, but its ambiguity is exactly the nonzero H_c^3
channel in(15). No splitting of mixed Hodge structures is claimed.

For any legitimate lifts tilde_eta_j, Theory280's SAME proper map p_+:P->U
gives

    (1/4) Tr_P(p_+^* tilde_eta_j)=n_j,
    <cl(j_support*c),eta_j>=-n_j.                           (17)

Thus in the orientation-normalized Betti lattice the product trace is 4n_j,
not an arbitrary guessed scalar. The weight-three boundary is killed, but it
is not claimed to be the whole kernel. Properness into X is still false/not
asserted for p_+. The finite nu:N->X is the proper full-affine receiver.

## 6. Source challenge, tests and retained debt

The source packet independently reads Steenbrink's relative-cup theorem and
the historical Fermat/Pham period mechanism. The latter motivates the
chamber closing but is NOT applied as a theorem identifying X with a Fermat
variety. All closing and period equations above are receiver-local derivations.
A fresh weighted-Fermat source's finite-map normalization is rejected on an
explicit degree test; it supplies no authority for our degree-four trace.

The standard-library companion verifies ten finite conditions, expands the
2048-term compact chain, and records nonzero-period diagnostics. It does not
execute topology, cochain regularization, the primitive in(16), intersection
numbers, mixed Hodge functors, rational equivalence, or projective transport.

New bounded construction: native compact-support current basis and direct
ambient periods. New exact obstruction: all same-K chamber intersections lie
on specified nontransverse corners. Remaining: evaluate n_0,n_1 (or construct
and integrate explicit smooth U lifts), decide Chow beyond homology, full
support-pushforward kernel, specified projective endpoint/infinity, and
second-block transport. A nonzero n_j proves this affine cycle nonzero in
Chow; two zeros prove only homological triviality. All fifteen standing hard
gates remain open. No source match, code receipt or advisory agreement promotes
any of these claims without main-agent receiver-local adjudication.
