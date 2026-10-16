# Theory426 integral and historical reopening derivations

Advisory, awaiting root adjudication. The frozen prospective question and search
packet precedes these constructions. The integral-history role owns only this
folder. Authority is written receiver-local proof plus exact computations and
outward-rounded interval checks where specified; no automatic promotion, no new
Lean proof, and no full parent commitment closure. Historical results cited below
are inputs, not newly earned execution credit.

## 1. Unit cancellation on the actual signed22 strand

Let C_i and d_i be the pinned original signed22 PBW/Moore strand matrices.
Their dimensions in degrees0 through4 are 879,2391,2310,1206,768. The source
2609.19560v1, main_arxiv.tex:448–491, cancels an invertible differential edge;
its field setting alone would not prove integral exactness here. Instead use the
following integral argument. For a pivot a_ij=p=±1, subtract a_kj p times row i
from row k, then clear the remaining entries of row i by integral column
operations. Both changes are unimodular, and the remaining block is the Schur
complement a_kl−a_kj p a_il. Repeat, retaining every operation. Thus an entirely
zero remaining block proves the original matrix equivalent over Z to diag(I_r,0).

`unit_elimination_v1.py` records complete cancellations for d1,d2,d3,d4 and d3^T,
with ranks879,1512,798,408,798. Residual blocks are zero; intermediate coefficients
need at most1,4,6,6,6 bits respectively. These are deterministic exact integral
operations, not a floating rank or rational-only contraction. The inherited
chain identities, together with 879+1512=2391,1512+798=2310 and798+408=1206,
prove exactness in degrees0,1,2,3. Indeed every image is primitive; a same-rank
primitive subgroup of the saturated kernel is the full kernel. This says nothing
about the inherited degree4 torsion or other module strands.

Back substitution gives an integral Z-linear section S_i:im(d_i)→C_i for each
positive degree i≤4. Define h0=S1 and h_k=S_(k+1)(1−h_(k−1)d_k) for k=1,2,3.
The input of S_(k+1) is a cycle by induction. Hence

    d_(k+1) h_k + h_(k−1) d_k = 1,   k=0,1,2,3,

where h_−1=0. Twelve changed vectors check these identities directly. This is a
degree-compatible integral contraction of this finite strand through degree3.
It is not yet a module-linear contraction uniformly across all PBW degrees,
a diagonal/cup comparison, or a geometric attaching map.

There is also a stronger source2610.02987 adapter than the previous supplied-
primitive interface. Let f∈Q^1206 have integral d4^T f. Modulo Z it is a cocycle
in degree3. Since H3=0 on this strand and Q/Z is injective, H³(C;Q/Z)=0.
Thus d3^T h=−f modulo Z. The recorded unit cancellation of d3^T solves this
congruence directly, without a supplied primitive or a guessed cocycle. During
back substitution choose each h-coordinate in [−1/2,1/2); integer matrix
coefficients make this reduction harmless modulo Z. Then

    f_tilde=f+d3^T h ∈ Z^1206,
    d4^T f_tilde=d4^T f,
    ||f_tilde−f||∞ ≤ (max_j sum_i |(d3)_ij|)/2 = 36.

The source lifting-volume term is zero here because the closed rational class
is zero. The source proposition at chainext.tex:956–1029 is used through this
literal cochain computation, retaining its coefficient and lifting hypotheses.
` signed22_source_adapter_v1.py ` accepts bounded integer H1/H2 cycles or
canonical rational cochains; it pins the actual differential and cancellation
bytes and postchecks every boundary/integrality/bound identity. Fourteen actual
CLI runs include changed cycles, denominators7/11/19 and malformed/noncycle/
nonintegral-coboundary refusals. The separate uniform affine receiver and original
source-action I7 completion remain pending.

## 2. The next Work2 phase and a transverse actual input

Use the original85×324 period matrix A, weights w_i=1+(i mod3)/5, and scaled
variables u_i=x_i/w_i. At the previous endpoint, release the3-negative bound.
The retained primary dual has coefficient0 there, while the18-negative bound
has coefficient−5/49 and stays forced. On the new closed rational interval
whose exact endpoints are in `work2-next-v1.json`, approximately

    0.4393818292607059 ≤ s ≤ 0.443489102026286,

radius is5s/49. The full affine324-vector obeys all85 equations; its secondary
energy has exact KKT multipliers. The coordinate interval boxes enumerate all81
possible integer-period sectors. The winner has the displayed radius dual.
For each of the other80 sectors use the unconstrained weighted-energy lower
bound r^T(BB^T)^−1 r, with B the full-row-rank weighted period matrix and r the
actual residual. Subtract the winner's quadratic energy and check both endpoints
and any internal quadratic minimum. All80 gaps are strictly positive. This
bound is independent of whether a competing sector attains the winner radius,
so it does not repeat the obsolete small-radius gap shortcut. At the next
endpoint the dual event is0-positive/18-negative; no new primal contact occurs.

For a genuine transverse original input take the rational interval midpoint
s0 and add epsilon*w3*A_column3, epsilon=10^−8, to the full85 period vector.
The new perturbation and the ray derivative have rank2. Recompute the secondary
least-norm solution on the retained free coordinates, solve exact rational PPL
KKT feasibility, enumerate all81 integer sectors anew, and check all80 strict
unconstrained-energy gaps. `work2-transverse-output-v1.json` retains all85
coordinates,324 variables and each sector certificate. This proves one point
off the old ray, not an84-dimensional phase fan or a neighborhood theorem.
The original geometric metric, cup and clock comparisons are still absent.

## 3. Q8 complementary choices give an actual metric transport

On the original rank-eight integral Q8 module let P be the retained primitive
rank-four projection and E_c=E0+c Delta its integral sections. The completed
input has P Delta=0 and a fixed complementary basis T. Put K=Delta P and
S_cd=I+(d−c)K. Then K²=0, S_cd^−1=S_dc, det S_cd=1,
S_de S_cd=S_ce, P S_cd=P and S_cd E_c=E_d. The exact original eight Q8 action
matrices commute with S_cd. These are actual integral lattice maps and hence
maps of the associated compact rank-eight torus. Their pullbacks on cohomology
are exterior powers; exterior multiplication is preserved in all degrees.

For W_c=[E_c|T], define G_c=W_c^−T W_c^−1 and
H_c=sum_(g in Q8) rho_g^T G_c rho_g. Since S_cd W_c=W_d and S commutes with
rho, S_cd^T H_d S_cd=H_c. Thus the retained metric family, not a fixed Euclidean
metric, is transported isometrically. The hostile Euclidean comparison gives
S_cd^T S_cd≠I for the nontrivial tested choices despite det S_cd=1.
For each n-simplex its Cayley–Menger determinant is
(−1)^(n+1) 2^n det Gram; both sides are preserved by the actual transported
metric. Twelve cases use dimensions2,4,8 and changed choices(0,1),(1,2),
(−2,3),(4,−1). Public changed vertices and wrong metric/receiver/degenerate
controls are checked in `auxiliary-cli-checks-v1.json`.

The complementary-projector source2610.01948, lines228–284, is instantiated
with the literal P,E_c,T, retaining the choice fibre rather than erasing it.
This supplies a concrete Jacobian/metric/cup/fold relation on the associated
lattice torus. It does not construct the original22-generator31-relator
arithmetic4-cells, original V attachments, Work2 polar metric, or C49 H1 map.

## 4. Minimum retained-choice entropy for every compact profile

The receiver is the native324 integral3-cochains with all81 puncture periods
zero and compact periods m=(m0,m1,m2,m3)∈Z4. The deck translation group
G=(Z/3)^4 has81 elements. Put g=gcd(27,m0,m1,m2,m3). Among G-invariant
probability distributions on actual integral cochains with this period profile,

    min Shannon entropy = log(27/g).

This extends the completed single-ray result; it does not reopen the completed
deterministic equivariant-selector obstruction. Zero puncture means the cochain
is closed on the full torus. If its stabilizer H≤G has dimension r, the cochain
descends to the quotient torus T4/H. The character lattice of that quotient
inside Z4 has r Smith factors3 and4−r factors1. Its third exterior image
therefore has all coordinates divisible by3^max(0,r−1). A nonzero prescribed m
forces r≤min(4,1+v3(gcd(m))); the zero profile admits r=4. Hence its orbit has
at least3^(4−r)=27/g elements.

For attainment, an integral unimodular compact-coordinate change sends m to
its gcd ray. The action of GL4(Z) on Lambda³ Z4 is itself onto GL4(Z): under
orientation duality it is A↦det(A)A^−T, whose inverse has the same formula.
Thus an actual torus automorphism carries the known ray-attaining subgroup and
cohomology class back to m. Integral quotient cellular cohomology supplies an
H-invariant native cubical cocycle in that class. Alternatively the executable
enumerates the212 subspaces of F3^4, constructs the character lattice
3Z4+H^perp, checks membership in its Lambda³ image, and solves all85 native
period equations on quotient cell orbits by Smith normal form. This latter
construction is performed for seven non-ray/divisible/zero profiles; actual
orbit sizes are27,27,9,3,1,1,9. Each orbit has the prescribed85 periods and
averages to the invariant cochain whose direction-I coefficient is m_I/27.
A deliberately wrong one-dimensional stabilizer fails integral descent.

Every invariant probability is a mixture of uniform distributions on finite
G-orbits. The entropy identity H(mu)=H(orbit weights)+sum p_O log|O| gives the
lower bound even for countably many orbits (infinite entropy is allowed).
Equality requires exactly one orbit of minimum size. Its actual finite
commutative von Neumann algebra ell-infinity(O), uniform faithful normal state,
and group-average conditional expectation provide an honest state receiver.
They do not identify an original PF/diffuse state, physical clock or Gibbs law.
Nonzero puncture profiles, weighted Work2 optimizer constraints and general
84-parameter entropy remain pending.

## 5. Correct full cable moments and retained memory

A concrete failure signal requires a current qualification of Theory425.
The original definition in theory413/analytic/primary-proofs-v1.md:288–310 has
**degree-one Hilbert space directsum edge L2**, and

    Hplus = dd* + W(s),     W(s)=1/4−1/[4(1+s)^2].

Its form domain is directsum H1; the endpoint functional is
v_a(f)=sum_in f(ell)−sum_out f(0), and the operator domain satisfies
−f'_e(0)=v_start and−f'_e(ell)=v_end. Degree-one functions are not constrained
by the degree-zero continuity condition, and vertex masses do not add vertex
Hilbert coordinates in degree one. Theory425's alpha/beta formulas are exact
for unperturbed dd* but omitted W when describing them as full Hplus moments.
The old evidence is preserved; `cable-qualification-v1.json` identifies current
consumers requiring this qualification.

For b(x)=x^p(1−x)^p, x=s/ell, p≥2, N=integral b², define
alpha=integral(b')²/N, beta=integral(b'')²/N and d=ell^−2. Write
I_j=integral b²/(1+ell*x)^j/N and J2=integral b''b/(1+ell*x)^2/N.
The normalized vector f(s)=b(s/ell)/sqrt(ell*N) has b=b'=0 at both ends;
therefore every v_a and endpoint derivative is zero and f belongs to the
actual operator domain. Direct expansion of Hplus f gives

    A = <Hplus f,f> = alpha*d+1/4−I2/4,
    M2 = ||Hplus f||²
       = beta*d²+alpha*d/2+1/16+d*J2/2−I2/8+I4/16.

The cross term uses integral b''b=−integral(b')². Every integral above equals
an explicit rational plus rational*log(1+ell), obtained by y=1+ell*x and
binomial expansion. No numerical quadrature is used. Exact coefficients and
224-bit outward-rounded Arb balls certify positive internal variance M2−A²
for all nine(p,ell) cases p=2,3,4 and ell=1,25/36,25/49. For example p2,
ell25/49 has mean46.188681146… instead of unperturbed46.0992.

Compose the actual rank3/rank5 positive-port rows q with the actual four edge
slots at each native vertex. Orthogonal environment labels eliminate cross
terms. The full defect is

    E_q(M2)−E_q(A)² = E_q(M2−A²)+Var_q(A)>0.

All96 port/power/output/slot cases have positive interval-certified defect.
This is the source2609.22685v1 Stinespring variance mechanism at main.tex:115–149,
with its actual unbounded-domain hypotheses checked locally. The changed-input
CLI accepts only the original potential scale1 and rejects0 or2, wrong degree,
and Boolean labels. Those guards prevent repeating the omitted-potential claim.

For the finite-range isometry W into D(Hplus tensor I), P=WW*, and
C=(1−P)Hplus W, C is bounded because its source is finite-dimensional.
Subtracting the bounded off-diagonal C+C* leaves a selfadjoint block-diagonal
operator, so the complementary D is selfadjoint. Eliminating detail produces
exactly the retained convolution memory kernel C*exp(−tD)C and the initial-detail
term. Positive defect equals C*C on the saved vectors and proves nonzero
coupling. The finite amplification, domain argument and retained-memory
conclusion survive; the numerical moments and any claimed spectral/metric
values must use the corrected full operator. No unrestricted original state,
PF/core, physical observer or initialized clock intertwiner is constructed.

## 6. Quantitative normality loss on the original projective boundary

Let mu0 be normalized PGL3(Z2)-invariant Haar probability on P²(Q2) and
mu_n=(diag(2^n,2^n,1))*mu0. Each finite n is normal relative to mu0. In a
primitive homogeneous representative the density is

    r_n([x:y:z])=2^(2n)/max(2^n|x|_2,2^n|y|_2,|z|_2)^3.

This follows directly from the projective affine-chart density
const*max(1,|u|_2,|v|_2)^−3 du dv and the literal diagonal Haar Jacobian.
For k=min(v2(x),v2(y))−v2(z), the six non-central reduction classes have
mu0(k≤0)=6/7 and density2^−n. For1≤k<n, mass is3/(7*4^k) and density2^(−n+3k).
The tail k≥n has mass4/(7*4^n), density4^n, hence pushed mass4/7. Summing the
finite geometric series gives

    ||r_n||²_L2(mu0)=(3*4^n+2*4^−n)/5,
    D(mu_n||mu0)=[2n−(18/7)(1−2^−n)] log2.

The balls B_n={k≥n} have mu0(B_n)→0 and mu_n(B_n)=4/7; uniform integrability
fails quantitatively, despite automatic tightness on this compact boundary.
Seven exact rational instances and changed public inputs n4,n11 validate the
formulas; wrong-action inputs are rejected. Source2610.01460's amenable AF
construction is a different action/receiver. Its state/normality requirement
is tested here rather than imported as amenability or PF clock equivalence.
This strengthens the original unsuspended obstruction and does not identify
the separate suspended action or the finite depth6 coefficient carrier.

## 7. The actual first twisted Postnikov class

The completed Theory374 input already gives the original Laurent four-extension
class all81ones in Ext_R^4(Z,R81)=Z81, R=Z[Z4]. It was not absent. The remaining
identification here concerns the **same** retained cubical3-skeleton X of the
three-subdivided4-torus. Its universal cover is2-connected, and the inherited
injective d4 identifies pi3(X)=H3(Xtilde) with M=R81, retaining the nontrivial
deck action. The target3-type fits the twisted Postnikov fibration

    K(M,3) → P3X → B(Z4),

and its first obstruction class lies in H4(Z4;M). This is not a principal
trivial-action fibration. Brown–Higgins–Sivera's author-hosted2023-11-09 text,
Definition12.2.1 and Proposition12.2.6, pp398–401, retains the G-module in the
crossed-extension/cohomology construction; its exact version is pinned here.
The following receiver-local obstruction argument makes the actual identification.

Use the inherited signed geometric subdivision q0 through q3 from the minimal
torus3-skeleton to X, with the same positive-axis-order whiskers and increasing-
axis orientations as374. It induces the identity on pi1. On the minimal4-cell,
the obstruction to extending this partial lift is the class of its attaching
S3 in pi3(X). Hurewicz identifies that class with d4 q4 in ker(d3). Identifying
ker(d3) with M by the injective d4 gives q4 itself, namely sum of all81
oriented cube basis vectors. Thus, with the retained orientation convention,

    k_first(X)=[(1,...,1)] ∈ H4(Z4;M)=Z81,

primitive and nonzero. Altering a lift on the3-skeleton changes its obstruction
cochain by the corresponding group-cohomology coboundary, exactly the completed
374 choice-independence argument. The nontrivial coefficient action is retained
throughout. This is a scoped first-Postnikov identification, not a full tower,
Whitehead operation computation or a comparison to original V/C49/signed22.

There is a new literal naturality test. Reflection of the first circle sends
t0→t0^−1, fixes other deck generators, and sends a cubical cell(v,I) to origin
v0'=(−v0−[0 in I]) mod3, with deck exponent floor((−v0−[0 in I])/3) and
orientation sign−1 when0 is in I. `postnikov_reflection_v1.py` checks all1215
chain squares and1296 involution cells in the full comparison resolution;
its retained degrees≤3 are an actual cellular self-map of X. The comparison
q4 goes to−t0^−1 sum e_v, whose coinvariant representative is all−1, exactly
the orientation-reversed first k class. Erasing the Laurent seam factor fails
a literal wrapped-edge square. This exposes why downstairs periods alone cannot
supply the higher obstruction or its naturality.

## 8. Current cross-line applicability

The seven constructions above are separate mathematical families. Work2 phase
and transverse point share one family; the two signed22 source mechanisms share
one differential receiver. Generated per-consumer/reference expansions earn no
independent execution or source credit. The companion interface and per-test
files explicitly distinguish direct constructions, proved obstructions,
source-hypothesis failures, changed producer opportunities, and still missing
original maps. In particular Q8's associated torus, native cubical X, original
V, original arithmetic group, C49 curve, finite matrix states, original cable,
and suspended building are distinct carriers. New producers can reopen these
comparisons; similarity of rank, periods, entropy or metric volume cannot close
them. All eleven completed scoped operands in the frozen role view remain inputs.
