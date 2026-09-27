# Theory290 — full rank24 connection, seven-dimensional residue module, and E11 audit

Advisory receiver-local proof and exact algebra, baseline
`f54ddfebdbcc52645b670939c9494a1799220f86`, `automatic_promotions=0`.
Design: `theory290-hodge-design.md`; native cycle proofs:
`theory290-native-cycles.md`. Inherit the ACTUAL Theory287–289 nearby
plane W and its complex smooth `W intersect F^2=0`. No attempt is made
to algebraize W or replace it by another plane of the same rank.

The new result is the full rational Gauss–Manin connection on its
rank24 global e-receiver, not only its two visible periods. The smallest
differential modules containing w+ and w− have ranks4 and3. Their direct
sum has rank7; its intersection with the actual local period kernel has
rank5 analytically. We also construct a full logarithmic lattice at T=2
and its residue spectrum. It is explicitly NOT the canonical extension.
The bounded E11 audit remains on the actual SEPTIC and does not turn
its564-dimensional Ext capacity into a computed global Atiyah map.

## 1. Receiver, field, and source-scoped geometric input

Use the literal octic F_T from Theory289 and its inherited marking:

    F_T=x0^8+x1^8+T*x0^4*x1^4+x3^8+x4^8
          -T*x3^4*x4^4-x2^8-x5^8,
    R^8=1-T^2/4, T(0)=2,
    w+=Res(x1^4*x3^2*x4^2*x2*x5*Omega/F_T^2),
    w-=Res(x2^5*x5^5*Omega/F_T^2).

The smooth family is defined for T^2!=4: all partials can vanish only
when each binary block is at its origin unless T=±2, while the last two
pure eighth powers force x2=x5=0. Work over K=Q(T). The particular
Jacobian chart below additionally inverts T; T=0 is smooth but requires
a different basis, not a geometric singularity.

The global symmetry group, projector, actual compact transports Gamma0,
Gamma1=rho_q Gamma0, and their pairing with W are exactly those proved
in Theory289. Its two nonzero periods have rows `(p+,i p+)` and
`(p-,-i p-)`, with `p+=R^-2 u+`, `p-=R^2 u-` and nonvanishing units u±.
Those facts are inherited actual integrals, not recomputed from a rank.

Geometric input used here is the smooth-projective Griffiths residue
identification and pole filtration, from the pinned primary source
Heal–Kulkarni–Sertoz, arXiv2007.13786, `source/gauss.tex`, lines163–185:
the degree `8k-6` Jacobian quotient represents the graded piece of
`F^(5-k) H^4_prim`. Its SHA256 is
`3d3710c047c820138dbab1cabdd552b8c32cf082f367b4baecc51af1a7c04333`.
Lines226–228 describe Griffiths–Dwork reduction. The source uses grevlex
for its preferred basis; we instead use the explicit lex basis below.
The residue theorem is unchanged by that basis choice. The matrix and
all consequences below are derived on this receiver, not quoted from
that source. No singular-central residue theorem is used.

## 2. Complete Jacobian algebra with certificates

For a binary block P=u^8+v^8+tau*u^4*v^4, put Delta_tau=tau^2-4.
Against its ACTUAL derivatives P_u,P_v, the lex Groebner basis and its
certificates are as follows (tau*Delta_tau!=0):

| basis polynomial | coefficient of P_u | coefficient of P_v |
| --- | --- | --- |
| u^7+(tau/2)u^3v^4 | 1/8 | 0 |
| u^4v^3+(2/tau)v^7 | 0 | 1/(4tau) |
| u^3v^7 | tau*v^3/(4Delta_tau) | -u^3/(2Delta_tau) |
| v^11 | -tau^2*u*v^3/(8Delta_tau) | v^4/8+tau*u^4/(4Delta_tau) |

Multiplication verifies each row exactly. For completeness the six
S-polynomials reduce respectively to

    (Delta_tau/(2tau))*g3, (tau/2)*u^3*g4,
    (tau/2)*u^3*v^4*g4, (2/tau)*g4,
    (2/tau)*v^4*g4, 0,

in pair order (1,2),(1,3),(1,4),(2,3),(2,4),(3,4).
This proves Buchberger's criterion. The49 standard binary monomials are

    u^a v^b, 0<=a<=6, 0<=b<=10,
    not(a>=4 and b>=3), not(a>=3 and b>=7).          (1)

Use this basis for (x0,x1,tau=T) and (x3,x4,tau=-T), adjoining x2^7,x5^7
to the leading ideal. Different blocks have coprime leading monomials,
so their union is a Groebner basis. No quotient dimension is guessed.

Let a=(a0,a1,a3,a4) consist of one standard pair from each block and let
e be1 or5. A basis element is

    b(k,e,a)=Res(x0^a0*x1^a1*x3^a3*x4^a4*x2^e*x5^e
                    *Omega/F_T^k),  sum(a)+2e=8k-6. (2)

Retain exactly the tuples whose last-four character
`(a3+1,a4+1,e+1,e+1) mod8` belongs to
`{n*(-1,-1,2,2) mod8:n=0,...,7}`. The first condition is G-invariance;
e=1,5 supplies tau-oddness. Conversely every standard monomial in the
e-sector has this form: the annihilator of G forces the equal last
characters2 or6, and those exponents lie in0,...,6. Thus the enumeration
is exhaustive for the ACTUAL projector, not a selected subvariation.

Sorting these tuples lexicographically by (k,e,a) gives the24 basis
entries listed in `theory290-hodge-gm.json`. Their pole counts for
k=1,2,3,4 are `(0,6,12,6)`. Inherited rational conjugation rules out the
opposite outer Hodge part as well. This reconstructs the full rank24
receiver and its `(h31,h22,h13)=(6,12,6)` from its Jacobian ideal.

## 3. Full connection: exact reduction and independent reconstruction

Write H=partial_T F=x0^4*x1^4-x3^4*x4^4. Differentiate each basis residue:

    nabla_T b(k,e,a)=Res(-k*x^a*x2^e*x5^e*H*Omega/F^(k+1)). (3)

The certificates above give, by polynomial division, an exact identity
`P=P_standard+sum_i Q_i partial_i F`. Homogeneous exterior
differentiation on the complement, followed by residue, gives

    Res(P*Omega/F^k)
      =Res(P_standard*Omega/F^k)
       +1/(k-1) Res((sum_i partial_i Q_i)*Omega/F^(k-1)). (4)

The four-variable implementation leaves x2^e*x5^e untouched. Their
derivative coefficients are zero, so no terms are omitted. Repeating
(4) decreases pole order and terminates. Degrees and character are
preserved, making every standard remainder one of the24 entries in(2).
Equations(1)–(4) therefore compute the FULL Gauss–Manin matrix M over
Q(T), with column convention `nabla b_j=sum_i M_ij b_i`.

The exact64 nonzero entries and full zero pattern are in the machine
receipt. `apoly/theory290_hodge_gm.py` retains all division certificates,
not numerical period fits. The independent SymPy Groebner routine
reconstructs the whole leading basis and checks, at every pole-reduction
stage of every one of the24 derivatives, BOTH the remainder and the
identity `P-P_standard-sum Q_i partial_i F=0`. The source-scoped residue
theorem plus these rational identities supplies the mathematical
connection claim. Python assertions are exact companion evidence, not
a formalized Lean theorem or an analytic period evaluation.

Three global commuting symmetries x0->i*x0, x1->i*x1 and rho_q split
this matrix by character `((a0+1) mod4,(a1+1) mod4,e+1 mod8)`:

| character | basis indices (zero-based) |
| --- | --- |
| (0,2,2) | 3,10 |
| (0,2,6) | 16,22 |
| (1,1,2) | 0,4,6,11 |
| (1,1,6) | 5,12,13,19 |
| (2,0,2) | 1,7 |
| (2,0,6) | 14,20 |
| (3,3,2) | 2,8,9,18 |
| (3,3,6) | 15,17,21,23 |

This complete symmetry splitting is defined after adjoining i; the
displayed rational blocks and connection are already over Q(T).

## 4. Exact cyclic modules and scalar period equations

Set Delta=T^2-4 and D=nabla_T. The index0 element is precisely w+;
index5 is precisely w−. The rational columns
`b, Db, D^2b,...` are computed by `v_next=partial_T(v)+M*v`.

For w+, columns through D^3 have determinant

    det_[0,4,6,11](w+,Dw+,D^2w+,D^3w+)
                      = -4/(T^2*Delta^3) !=0.      (5)

They fill its4-dimensional symmetry block. Its next derivative satisfies

    D^4 w+ + (12T/Delta)D^3 w+
      + ((38T^2-47)/Delta^2)D^2 w+
      + (T(32T^2-113)/Delta^3)D w+
      + ((16T^2-43)/(4Delta^3))w+ =0.              (6)

For w−, the invariant3-dimensional subspace is explicitly

    span_K(b5, b12+b13, b19).

The minor on rows(5,12,19) of `(w−,Dw−,D^2w−)` is `192/T^3!=0`, and

    D^3 w− + (9T/(2Delta))D^2 w−
      + ((13T^2-28)/(4Delta^2))D w−
      + (T/(8Delta^2))w− =0.                      (7)

All coefficients and identities in(5)–(7) are independently checked
as rational matrix equations. Their nonzero minors show that these are
the minimal orders for annihilating the RESIDUE CLASSES over Q(T).
They do not prove the minimal scalar order of any ONE chosen period,
which could have additional annihilators. Every flat-cycle period of
the classes obeys the corresponding scalar differential equation.

The complementary line in the minus block is explicit:

    l=b12-b13,  D l=-(T^2+8)/(2TDelta) l.           (8)

This line is not generated by w−. It is NOT asserted to have zero period
on the actual W. Differential complements, cohomological orthogonals,
and geometric cycle complements are distinct notions.

The two cyclic modules V+,V− are disjoint by rho_q eigencharacters i,-i,
so their sum V has rank7. This is the smallest differential submodule
containing the two named residue classes. The rank-two restricted-period
quotient of Theory289 must not be relabeled as this global module.

There is nevertheless new information about the actual period kernel.
Over a sufficiently small punctured R-disk let `Pi:H_e->W^vee` be the
ACTUAL flat pairing map from Theory289 and A=ker Pi. On V+ every period
row is proportional to(1,i), and on V− every row to(1,-i), by the global
rho_q action and the marked Gamma pair. Their respective maps have
rank1 because they contain the nonzero p+ and p−. Consequently

    rank(A intersect V+)=3, rank(A intersect V−)=2,
    rank(A intersect V)=5,  rank(Pi|V)=2.           (9)

These are equalities of local analytic flat subbundles after pullback,
not rational-function bases of the kernel. Full A still has rank22.
The matrix alone does not compute initial values for the other22
independent directions or identify a rational generator of A. It does
not imply that V or A is a Hodge subvariation. W's smooth F2 exclusion
and the inherited failure to be a Hodge substructure remain unchanged.

## 5. Full logarithmic lattice, without a canonical-extension shortcut

Let x=T-2. The free rank24 lattice over C[[x]] generated by our entire
basis has logarithmic connection: every entry of x*M is regular at x=0.
This statement concerns all24 directions, not a rescaled visible period.
Its residue `Res_(T=2) M dT` is diagonalizable, with

| eigenvalue | 0 | -1/4 | -3/4 | -5/4 | -3/2 | -5/2 |
| --- | --- | --- | --- | --- | --- | --- |
| multiplicity | 4 | 3 | 6 | 3 | 7 | 1 |

The code checks both algebraic and geometric multiplicities. Pullback by
`R^8=1-T^2/4`, T(0)=2, has `T-2=-R^8+O(R^16)`, so the residue of this
full pulled-back logarithmic lattice has eigenvalues
`0,-2,-6,-10,-12,-20` with the same multiplicities.

This is not yet the canonical Deligne lattice. Integer shifts and their
resonant coupling terms have not been eliminated. Even diagonalizable
integral residue does NOT justify trivial monodromy: the elementary
system `y'=[[0,1],[0,-1/x]]y` has that residue but the solution
`(log x,1/x)`, while the system with the off-diagonal1 removed has no
such logarithm. The exact hostile checks this solution. Thus exponentiating
the displayed residue without a resonant normalization would be invalid.
We do not infer limiting F2 or limiting Tate structure from this lattice.
The full canonical extension and limiting filtration remain a concrete
24-dimensional regular-singular normalization problem, now with its
actual rational connection supplied rather than an unknown producer.

## 6. Bounded E11 reopening on the correct septic receiver

The inherited E11 is built on `sum x_j^7=0`, roots r_i^7=-1, from eight
planes and the nonsplit Cech/MF edge cocycle; it is NOT this octic.
Its alternating twist is O_P on even vertices and O_P(-11)[1] on odd
vertices. The12 noncomposable even-to-odd edges use the actual central
class `c=u^-5 v^-5` in `H^1(P1,O(-10))`, tensored with the inherited odd
cross-root matrix `phi=[[0,Q_s],[-L_r,0]]` satisfying
`D_s phi+phi D_r=0`. Its strict q^2=0 does not make split projectors
closed for D=d0+q.

Audit of `apoly/theory130_twisted_object.py` distinguishes its exact
hyper-Ext census and incidence/product ranks from cocycle matrices:
its stored dimensions `[1,101,564,78,6]` do not enumerate564 projectively
graded closed matrices on which a global Atiyah supertrace was executed.
Theory262 already supplies the curved identity
`D[d,D]+[d,D]D=dF*I`, and its local triangular chart retains `dc*phi`.
It explicitly leaves the global realization open. We neither retract
its established object nor silently substitute a split object.

There is now an explicit projective transition obstruction even for the
named edge coefficient. On the two usual P1 charts put z=u/v and use
frames `e0=v^-10`, `e1=u^-10=z^-10 e0`. The same coefficient is

    c=z^-5 e0=z^5 e1.

Differentiating its two coefficient expressions with zero local
connection forms gives, in the e0 frame,

    d(z^5)*z^-10 - d(z^-5) = 10*z^-6 dz !=0.        (10)

The compatible connection transformation is instead

    A1-A0=dlog(z^-10)=-10 dz/z,
    (d(z^5)-10*z^5 dz/z)*z^-10=d(z^-5).            (11)

There is no global regular algebraic connection on O(-10) that erases
this transition: regular one-forms on the two affine charts give, in z,
Laurent powers >=0 and <=-2. Their Cech difference cannot have a z^-1
term, whereas(11) has residue−10. This directly displays its Atiyah
obstruction. It is a statement about the literal edge line bundle,
not a computation of the E11 trace or a proof that the total object's
Atiyah class cannot have cancellations.

Thus a valid global E11 computation must include projective connection
transitions in addition to dc*phi, a graded sheaf/Cech realization of
the full differential and its564 Ext2 cocycles, and the fixed period
projection. Merely adjoining Laurent derivatives to a local MF does
not fill those producers. The inherited residual0..21 is unchanged;
neither injectivity nor a nonzero global kernel is newly asserted.
This is a bounded exact reopening with a nonzero transition witness,
not another capacity calculation advertised as a solution.

## 7. Verification and authority boundary

Run without `-O`, with the audited absolute launcher (which resets cwd):

    /home/ogi-agent/.local/bin/glibc-local-run \
      /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python \
      /home/ogi-agent/github/poly_complex/tests/test_theory290_hodge.py

The first test run found only a structural-expression equality mismatch
between `(T^2-3)/...` and `-(3-T^2)/...` in the wrong-sign hostile. The
assertion was corrected to compare their exact cancelled difference;
no connection formula changed. The final suite and receipts retain
positive reductions, negative derivative sign, missing minus mode,
resonant logarithm, native cycle/edge controls, and the nonzero Cech
transition. The final run is recorded in `theory290-hodge.json`.

First origin: full reduction/cyclic module and cycle/edge proposals were
designed internally against inherited actual receivers; corpus context
was consumed only after root's blind freeze. The general residue theorem
is source-scoped; the displayed matrices, minors, explicit native cycles,
divisors, and transition identities are receiver-local proofs with exact
computational companions. There is no broad Hodge solution, no automatic
promotion, no source-created native map, and no rank-only replacement.

Strong successors are the full resonant normalization and initial values
for missing periods, mixing-factor cycles escaping eta, native Work2
two-cube fillers, and the actual global E11 Cech/Atiyah model. They are
distinct remaining tasks; progress on one does not discharge the others.
