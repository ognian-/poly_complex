# Theory336 — geometric cup gauges and native three-map coherence

Baseline: `3ce7f0e559c0edfaf59bebc8e2f060825c047b4e` (Theory335 closure).
The immutable necessary native dependency is `apoly/theory335_overlap.py`,
SHA-256 `b8d5465bc86f6c2b93bf0bbdf9449b05357001f89c6aabefee17df946c5b1e34`;
its companion `theory335-overlap.md` has SHA-256
`db7f17f30b18ad4855accc73dfe2538a2295232d84dce6574cf49d2f349a22b4`.
Fresh discovery preceded corpus reading. The blind halo packet was frozen as
`theory336-blind-halo.json`, SHA-256
`fbe3c00aa5c31da3bafb32866fce3a637c6236c98c721b7d116643bfbb984a98`.
This constructor/attacker packet remains advisory to root adjudication;
`automatic_promotions=0`.

The new construction is not an additional cohomology-rank receipt. It changes
the actual native binary comparison gauge, using signed AW integrals on the
retained lifted edge paths. In this geometric gauge the binary composition
comparison is identically zero. Its integral zero-period normalization carries
a generally nonzero harmonic defect, an explicit native zero-cochain remainder,
and a proved three-map compatibility law. The retained native composition
homotopies themselves satisfy a strict three-map identity before projection.

## 1. Carriers, guards and inherited obligations

Use the actual oriented diagonally triangulated torus K_N of Theory334, with
N≥3, ordered quotient vertices, signed face incidences, integer covering-grid
lifts, fundamental chain z, native period loops h,v, and winding cocycles
alpha,beta. Both coefficient and native filler coefficient are Z. Put

    h(r) = r[0]*alpha + r[1]*beta,  r in Z^2.

Write F_A for Theory335's actual lifted Manhattan/winding chain map realizing
f_A([x])=[Ax] up to its explicit PL homotopy, and P_A=F_A* for its integral
cochain pullback. The orientation is fixed dx wedge dy; products use globally
ordered front/back AW. For A then B the matrix product is BA, and

    F_B F_A - F_BA = d J_A,B + J_A,B d,   J0=J2=0.           (1)

All ordered reverse edge occurrences use reversals of the retained path,
not a fresh Manhattan choice. No division by N, determinant, sheet count,
or 2 occurs in this construction. Singular and negative-determinant maps
are included as genuine maps, not relabeled positive finite coverings.

The inherited constructive integral cohomology statement is necessary:
every closed native one-cochain c has a unique decomposition

    c = h(periods(c)) + delta f,     f(0)=0.                 (2)

Existence is the explicit path potential in Theory334; uniqueness follows
from connectedness. The theorem here holds for arbitrary integral A,B,C and
arbitrary integral closed a,b. Finite execution intentionally bounds N and
input entries separately, as stated below.

## 2. A native geometric primitive, not a fitted incidence solution

For a closed native a let p,q and f be its actual decomposition (2). On the
covering-grid vertices define

    V_a(x,y) = f((x mod N,y mod N)) + p*floor(x/N)
                                           + q*floor(y/N). (3)

For every actual lifted ordered edge p0→p1,
V_a(p1)-V_a(p0)=a(edge). This is exactly (2) plus the entered winding
displacement, not an assumption about cohomology ranks. Hence V_a is a
primitive of a on the actual triangulated plane. A deck shift N*k adds
the constant (p,q) dot k. Changing V_a by a constant is harmless below.

For the retained image path P_A(e) of the source ordered edge e=[u,v], let
I_a,b(P_A(e)) be its signed AW integral of V_a cup b. In a directed unit step
p0→p1 with quotient vertices u0,u1, the contribution is

    +V_a(p0)*b([u0,u1])                   if u0<u1,
    -V_a(p1)*b([u1,u0])                   if u1<u0.         (4)

Thus on a reverse edge the AW initial vertex is the lifted endpoint p1,
not the path's start. This orientation detail is essential at periodic seams.
Define the native integer one-cochain

    Qg_A(a,b)(e) = I_a,b(P_A(e))
                  - V_a(A*lift(u))*(P_A b)(e).             (5)

Every term is an explicit integer on an entered edge occurrence. A common
deck shift changes the integral by the same constant times the integral
of b as the second term, so (5) descends to the quotient. The same calculation
proves independence from the additive constant in V_a. The construction is
bilinear in a,b because (2),(3), signed path integration and period evaluation
are integral linear operations.

Proof of its differential. On the plane set c=V_a cup b. The AW Leibniz rule
and delta b=0 give delta c=a cup b. On source lifted vertices put
W(u)=V_a(Au). Integration of closed a along a retained path gives
delta W=P_A a. Therefore delta(W cup P_A b)=P_A a cup P_A b.
The integral of c on the mapped boundary of a source triangle equals
the evaluation of delta c on its retained winding filling F_A2(t), by the
actual chain boundary identity. Subtracting the two identities proves

    delta Qg_A(a,b) = P_A(a cup b) - P_A a cup P_A b.       (6)

This proof uses the native signed cells, including orientation reversal,
collapsed paths and self-overlapping fillings. It does not infer a native
primitive merely from vanishing top period.

## 3. The geometric binary composition identity is strict

For closed a,b on the final target, put c=a cup b. Then

    Qg_A(P_B a,P_B b) + P_A Qg_B(a,b)
                = Qg_BA(a,b) + J_A,B* c.                  (7)

This is equality of full native integer one-cochain arrays, not equality
modulo periods or an existence claim about an unspecified zero-cochain.

Proof by lifted path substitution. A potential for P_B a on the stage-B
source plane is V_a composed with B, since integration along B's actual
edge paths equals the difference of V_a at their endpoints. It differs
from the reduced potential used by (3) only by a constant, so (5) may use it.
Expanding the left side of (7) on a source edge makes the initial terms on
each A-path occurrence cancel, with the globally ordered reverse-step signs
of (4). What remains is I_a,b on the path obtained by replacing each actual
A-path step by its retained B-path, minus V_a(BAu) times the integral of b
on this composed path. The direct term uses the direct BA-path. The two
b-integrals agree because b is closed and the difference of the two lifted
paths is the boundary of the actual J_A,B filling. Their difference of
I_a,b integrals is, by native Stokes,

    (delta(V_a cup b))(J_A,B(e)) = (a cup b)(J_A,B(e)).

This proves (7), including all reverse occurrences. Theory335's raw tree-gauge
period obstruction therefore does not imply universal incoherence. An actual
changed native gauge, not just an abstract possibility, repairs it here.

## 4. Zero-period normalization and its precise selected-gauge obstruction

Define the actual cycle evaluations and the normalized primitive by

    kappa_A(a,b) = periods(Qg_A(a,b)),
    Q0_A(a,b) = Qg_A(a,b) - h(kappa_A(a,b)).                 (8)

Although Qg need not be closed, these evaluations on the two entered cycles
are literal integers. They are gauge data, not the cohomology class of Qg.
Since alpha,beta are closed and have identity period matrix, Q0 has the
same differential (6) and both periods zero. All zero-period primitives
of (6) differ by a native delta f with f(0)=0, by (2).

The normalized binary residual is

    R_A,B(a,b) = Q0_A(P_B a,P_B b) + P_A Q0_B(a,b)
                 - Q0_BA(a,b) - J_A,B*(a cup b)
              = h(kappa_BA-kappa_A(P_B a,P_B b))
                                      - P_A h(kappa_B).    (9)

The last equality follows by subtracting (7), so it retains the actual
gauge change, not only its period vector. The residual is closed. Put

    rho_A,B = kappa_BA-kappa_A(P_B a,P_B b)-A^T*kappa_B,
    delta u_A(r) = P_A h(r)-h(A^T*r),     u_A(r)(0)=0.

The actual F1 cycle images prove P_A h(r) has periods A^T*r;
therefore (2) constructively gives the displayed u_A. Equation (9) becomes

    R_A,B = h(rho_A,B) + delta U_A,B,
    U_A,B = -u_A(kappa_B(a,b)),          U_A,B(0)=0.        (10)

The literal receiver emits both normalized fillers, R, rho, h(rho), U and
the complete harmonic-corrected direct filler. Thus it constructs an actual
native zero-cochain comparison after the retained harmonic correction.
Without that correction a native zero-cochain exists exactly when rho=0.
This condition is intrinsic to the zero-period Q gauge and the selected J:
adding exact changes to any Q0 changes R only by an exact cochain.

For the default N=4, A=((2,1),(0,1)), B=((1,0),(1,1)), and the actual inherited
target a,b, kappa_A=(-2,2), while rho_A,B=(-1,-1). The geometric residual
in (7) is identically zero. The normalized residual is not exact.
The former Theory335 selected tree comparison had periods (3,9); both old
evidence and its proper selected-gauge authority remain unchanged.

An exact-input hostile control is stronger: with f(i,j)=7i-5j on quotient
vertices, a=delta f and b=beta, the actual top cup period is zero, but the
default normalized residual has rho=(-28,15). Thus zero top cup class is
not sufficient for normalized binary exactness. Moreover, changing J while
keeping its native chain-homotopy equations and the guards J0=J2=0 cannot repair this control:
the difference of two such J has cycle-valued columns, so it is z times
a closed one-cochain lambda. Its pairing with a cup b is
(a cup b)(z)*lambda=0 in this control. This is an exact obstruction within
the fixed zero-period Q class, not an impossibility for other Q gauges;
the constructive Qg already supplies the strict repair. No assertion about
unrestricted homotopies with a nonzero J0 component is made.

## 5. Three-map coherence of the native J is strict before quotienting

For sequential A,B,C the retained homotopies satisfy

    F_C2 J_A,B + J_BA,C = J_B,C F_A1 + J_A,CB.              (11)

Here both sides are actual C1→C2 matrices in the entered cell bases. Let K
be their difference. The module emits both sides, every K column, K* on
the actual target cup, its two periods and the zero residual.

Proof at the native covering-plane level. Regard each F and J as its
deck-equivariant lifted finite chain construction, translating actual target
triangle occurrences as required by the retained lifts. The first side of
(11) fills the difference between the fully substituted C-after-B-after-A
edge path and the direct CBA path: first replace the B-after-A path, then
replace C-after-BA. The other side fills the same difference: first replace
C-after-B on each signed A-step, then replace CB-after-A. All endpoint
and reverse-step conventions agree, so both boundaries are identical
as actual lifted one-chains. Their difference is a compactly supported
two-cycle in the diagonal triangulation of the plane. A two-cycle has equal
oriented triangle coefficients across each shared edge. The dual graph
is connected, so every coefficient is the same; finite support forces it
to be zero. Thus the two fillings agree before projection, proving (11).

The quotient-level equations dK=Kd=0 alone would only allow K=z times
a closed one-cochain, which can have nonzero periods. The lifted finite
support proof is the additional mathematical reason that K=0 here.
No native degree-three filler is asserted or needed for this zero associator.

## 6. Three-map laws for harmonic corrections and native potentials

Evaluate the four actual pair residuals on the indicated full cochains:

    R_A,B(P_C a,P_C b) + R_BA,C(a,b)
                 = P_A R_B,C(a,b) + R_A,CB(a,b).           (12)

Proof by expansion. All Q0 terms cancel except
(P_BA-P_A P_B)Q0_C. The homotopy identity (1) on degree-one cochains gives
this term as -J_A,B* delta Q0_C. Substituting (6) then cancels the remaining
cup terms by the strict J identity (11). This proves (12) as an equality of
the actual native integer one-cochains, not merely as a period equation.
Taking periods gives the guarded harmonic cocycle law

    rho_A,B(P_C a,P_C b) + rho_BA,C(a,b)
                 = A^T*rho_B,C(a,b) + rho_A,CB(a,b).       (13)

Decompose (12) by (10). Its harmonic parts agree by (13); its exact parts
therefore give

    U_A,B(P_C a,P_C b) + U_BA,C(a,b)
       = P_A0 U_B,C(a,b) + U_A,CB(a,b) + u_A(rho_B,C).     (14)

Equality of differentials initially determines the two sides up to a
constant. Every integral linear torus map fixes the entered base vertex0;
all potentials in (2),(10) vanish there. Consequently the constant is zero,
and (14) is a strict equality of the full native vertex arrays. The extra
u_A term is indispensable: canonical harmonic representatives are natural
only up to this explicit zero-cochain, not strictly under F_A1.

The receiver emits all four pair packets, both native sides of (12), both
period sides of (13), the full harmonic pullback difference and its u_A,
both native sides of (14), and the identically zero vertex residual.
For the default third matrix C=((0,1),(1,0)), the common period side of (13)
is (7,4). J's associator and its cup periods are zero, and every vertex
entry of (14)'s residual is zero.

## 7. Execution, hostile validation and authority boundary

The bounded literal interface is
`NativeCoherentTorusGaugeInput-v1 -> NativeCoherentTorusGauge`.
Public entry points are
`fixture(mode,m=4,n=4,matrix=None,second_matrix=None,third_matrix=None)`,
`analyze`, `receive_packet`, `execute`, `certificate`, and `_certificate`.
Modes are `period-normalized`, `binary-composition`, `triple-coherence`.
The receiver requires the common actual square grid m=n in {3,4,5}, each
of three input matrices with entries in [-2,2], and closed integral target
one-cochains with native edge values in [-64,64]. Derived matrices and
derived cochains are not incorrectly reparsed under these input bounds.

Boolean/float lookalikes, changed lifts, carriers, signed incidences, winding,
source/target mismatch, orientation, ordering, coefficient, chosen gauge,
basepoint, nonclosed cochains, unknown fields, and promoted authority are
rejected. Literal inputs are copied; emitted output cannot alias callers.
The implementation retains unique actual F geometries and native J edge
fillings, avoiding duplicated full Theory335 analyses.

Independent tests integrate a along axis paths from the covering-grid origin
without using period reduction, reconstruct all actual signed product path
integrals, check native incidence differentials, verify all81 matrices with
entries in {-1,0,1} for the primitive construction, and test bilinearity.
Three-map controls cover N=3,4,5, negative determinant, rank-one singular,
constant maps, arbitrary exact components, the zero-top-class obstruction,
and derived coefficients exceeding input bounds. The certificate retains
twelve matrix/grid controls in addition to the three mode receipts.

This is written constructive native mathematical proof with an exact bounded
computational companion, pending independent reconstruction/root adjudication.
It is not a Lean-kernel proof, arbitrary-triangulation functor, all-arity
A-infinity map on all degrees/nonclosed inputs, cover transfer or Gysin
cochain map, algebraic-cycle/Chow adapter, or discharge of a standing hard gate.
In particular, real two-tori and their AW cochains are not algebraic
varieties with modulus merely because a corpus source has proper-map and
product formulae. The separate corpus packet preserves that mismatch.

The strongest successor is an all-degree/nonclosed-input extension of the
actual lifted path-integral comparison with controlled higher operations,
or a genuinely native cover-transfer construction. The proved low-degree
coherence is a reusable input, not evidence that those missing producers
already exist. Existing Theory335 evidence remains immutable.
