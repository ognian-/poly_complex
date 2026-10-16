# Original NS cover: an elliptic presentation and all holomorphic forms

Candidate receiver-local proof for independent review, not an atlas promotion.
The operative computation is ns-elliptic-rr-output-v2.json. Version1 printed
one hostile order incorrectly; v2 includes the ramification term and changes
that order from -3 to -1, without changing any basis or rejection.

## The original field, rather than an auxiliary curve

Keep the original complex place and the Theory421 connected cover:

    p^3=s^3+2, a=s^3+1, u_j=s^4(zeta3^j p^2-s^2)/a,
    t_j^2=u_j, t_0t_1t_2=-2s^6/a, y=t_0+t_1+t_2,
    r^2=a, h^2=r/y.

Write b=s^6/a. Then sum(u_j)=-3b and the original quartic is
y^4+6by^2+16by-3b^2=0. Set t=1/s^3, v=ry/s^3 and
w=8v(2t+1)/(v^2+1). The quartic gives

    Q=v^4+6v^2-3, Q^2+64v^2=(v^2+1)^3(v^2+9),
    E0: w^2=(v^2+1)(v^2+9),
    t=((v^2+1)w-8v)/(16v),  t(t+1)=Q^2/(256v^2).

Conversely r=-Q/(16vt), y=v/(tr), s^3=1/t,
p^3=(2t+1)/t and h^2=q=(t+1)/v. The sign of r follows from
the original quartic, not a newly chosen square root. Exact function-field
substitution checks r^2=1+1/t, r/y=q and the original quartic.

All three original radicals are rationally recoverable:

    t_j=(2y u_j-4b)/(y^2+2u_j+3b).

Indeed for any three variables x_j, Y=sum(x_j), U=sum(x_j^2),
T=product(x_j),

    x_j (Y^2+2x_j^2-U)=2Yx_j^2+2T,
    Y^2+2x_j^2-U=2(x_j+x_l)(x_j+x_m).

Here no denominator is identically zero: t_j+t_l=0 would force
u_j=u_l, contradicted by their explicit nonzero difference. Thus the original
function field equals C(E0)(h,s,p), not merely a subfield of that field.
These rational identities determine maps on smooth projective normalizations;
the displayed affine denominators do not remove their compact points.

## Compact divisor calculation and connectedness

E0 is smooth of genus1: its quartic has four distinct roots. Its differential
omega=dv/w is everywhere nonzero. The complete relevant place table is:

| Place on E0 | Number | ord(t) | ord(2t+1) | ord(q)/2 | C3^2 ramification |
|---|---:|---:|---:|---:|---:|
| A: Q=0,t=-1 | 4 | 0 | 0 | 1 | 1 |
| B: Q=0,t=0 | 4 | 2 | 0 | 0 | 3 |
| P: v=0,w=+/-3 | 2 | -1 | -1 | -1 | 3 |
| I: the two infinity points | 2 | -3 | -3 | -1 | 1 |
| J1: v=+/-i,w=0 | 2 | 0 | 3 | 0 | 1 |
| J3: v=+/-3i,w=0 | 2 | 0 | 1 | 0 | 3 |

The roots of Q are simple and disjoint from 0 and the quartic roots.
The identity t(t+1)=Q^2/(256v^2) proves the orders at A and B;
the opposite w signs distinguish the two sets. At P the numerator of t has
nonzero limit, giving its simple pole. At I use v^-1 as uniformizer and
w~+/-v^2. Finally 2t+1=(v^2+1)w/(8v); at a simple quartic branch point w
is a uniformizer and v-v0 has order2. This proves both J rows. The degrees
of each zero/pole divisor balance, so no omitted zero or pole remains.

The double cover Eprime=E0(h), h^2=q is unramified because div(q) is even.
It is connected. A hypothetical square root would make the degree-zero
space of f with div(f)>=P+I-A nonzero (take f=1/sqrt(q)). Such a function
has Qf=A(v)+B(v)w, deg(A)<=3, deg(B)<=1, with A(0)=B(0)=0 and
A+B*8v/(v^2+1)=0 mod Q. Write A=v(a2*v^2+a1*v+a0), B=b1*v.
After multiplication by v^2+1 and reduction mod Q the coefficients give
3a1=0, 3a2+a0=0, -5a2+a0=0, -5a1+8b1=0. All coefficients vanish.
This argument is over C as well as Q. Thus Eprime is a connected genus1
curve. It need not have a rational point over Q; its Jacobian and a chosen
complex origin must not be conflated with a specified rational elliptic model.

The classes 1/t and (2t+1)/t are independent modulo cubes on Eprime.
At a point over J3, the valuation of their product with exponents (a,b)
is b; hence a cube requires b=0 mod3. At a point over B it is -2(a+b),
then forcing a=0 mod3. Thus the further extension has degree9 and deck
group C3^2. The eight ramified E0 points B,P,J3 split into16 Eprime points,
each with e=3. Riemann--Hurwitz gives 2g(C49)-2=16*6=96.

## All49 forms and their actual finite construction

Decompose by the two order3 decks and h parity. A general differential in
the (epsilon,j,k) block is h^epsilon s^j p^k f(v,w) omega, where epsilon is
0 or1 and 0<=j,k<3. At a row with n_t,n_u,d,e as above its order upstairs is

    e*ord(f) + e*epsilon*d + e*(-(j+k)*n_t+k*n_u)/3 + e-1.

It is regular exactly when

    ord(f)>=ceil(((j+k)*n_t-k*n_u)/3-(e-1)/e)-epsilon*d.

The source mechanism is the local-uniformizer pole calculation in the pinned
OpenAI Gale paper, paper.tex lines2191-2213. Its sphere-base signature theorem
is not applied to this elliptic base. The elliptic divisor calculation and
Riemann--Roch argument here supply that changed receiver explicitly.

The exact constructor uses f=(A+B*w)/D with

    D=Q^epsilon*v^max(0,-lower_P)
      *(v^2+1)^ceil(k/2)*(v^2+9)  when k>0,

omitting the last two factors for k=0. Multiplying by D clears every allowed
finite pole, so regularity on the smooth affine E0 implies A,B are polynomials.
The bounds at both infinity points are equivalent to deg(A)<=deg(D)-lower_I
and deg(B)<=deg(D)-lower_I-2. Cancellation at one infinity cannot improve
both bounds because the leading signs of w are opposite. At B the positive
branch w=8v/(v^2+1) is Hensel-lifted mod Q^m and the prescribed order is
imposed by exact polynomial divisibility. At P impose equal vanishing of
A,B. At J1,J3, their even/odd uniformizer orders give the recorded linear
constraints. These exhaust the table, and prove the ansatz is complete.

The exact nullspaces have dimensions, in j-major then k-major order:

    even: [1,4,2,4,4,2,2,2,4], total25;
    odd:  [0,4,2,4,4,2,2,2,4], total24.

Each positive-degree divisor space has dimension its degree on E0; the two
degree-zero cases were checked explicitly. Separate deck characters and
the exact coefficient nullspace bases prove independence. These are actual
holomorphic differentials on the original compact C49. In particular the
kappa-invariant odd block has dimension6. For the p deck, total H10
dimensions are (13,20,16), with odd dimensions (6,10,8); the two faithful
H1 eigenspaces both have dimension36, agreeing with the inherited result.

## Four explicit lower-genus quotients and a new elliptic factor

Over Eprime, the functions z=s,p,sp,sp^2 give the four degree3 cyclic
quotients, with z^3=t^-(a+b)(2t+1)^b for (a,b)=(1,0),(0,1),(1,1),(1,2).
Counting the nonzero valuations mod3 gives respectively genera13,13,17,9.
The maps from C49 are literal function-field inclusions. Let eG be the
average over the nine deck elements, and for each order3 kernel H set
e_H=(1/3)sum(H)-eG. Exact multiplication in Q[C3^2] verifies that eG and
the four e_H are orthogonal idempotents summing to1. Pullback/norm for the
actual curve maps realizes these correspondences algebraically. Consequently
the Jacobian is isogenous to Jac(Eprime) times the four connected norm-kernel
factors, of dimensions12,12,16,8. This is a rational isogeny decomposition,
not a computation of its integral gluing, degree or polarization matrix.

The E0 quartic branch cross-ratio is 1/4, giving j(E0)=35152/9. In contrast
the retained K3-source Eplus has j=-3472875/4. Different j values alone do
not exclude an isogeny. An exact stronger check uses good reduction at5:
the lambda=1/4 Legendre model has8 points and trace-2 (ordinary), whereas
the actual Eplus and Eomega models have6 points and trace0 (supersingular).
An isogeny over C between these algebraic elliptic curves descends to a
number field: its finite torsion kernel and quotient are algebraic. Both it
and its dual extend to the good-reduction Neron models; their compositions
remain multiplication by the degree. Reduction therefore remains an isogeny
over the algebraic residue field, which cannot change ordinary into
supersingular. Thus E0, and the isogenous Jac(Eprime), are not isogenous to
either original K3-source factor. The specialization input is Milne,
Abelian Varieties, section17 (Neron mapping property and good reduction).

This supplies actual quotient graph correspondences and a new elliptic
summand of the NS-cover Jacobian. It does not identify that summand with a
K3 transcendental factor or prove a general Hodge conjecture. The98 geometric
cycle integrals, actual tether/Borel--Moore realization, original18/84/134
marking, full144group descent, Prym projective equations, integral gluing,
polarizations and geometric Work2/cup/deRham comparisons remain open.
