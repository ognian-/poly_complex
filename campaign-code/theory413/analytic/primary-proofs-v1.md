# Theory413 analytic receiver derivations

This packet is advisory. Its baseline is the actually closed and pushed
Theory412 commit `68e71f243d6690684fee9d886e5c0594790f048a`. The operative
Theory412 mathematical adjudication is revision2, including its CM wording,
current-producer precedence and source/peer qualifications. Completed
constructions are inputs and receive no new proof credit. All claims below
retain their receiver, coefficient, branch, domain, variance and native
realization guards. No whole compound parent is closed; automatic promotions
are zero. The frozen prospective questions and saved current atlas/corpus
queries preceded local constructor selection.

## Actual Eplus second-kind comparison and torsion conventions

Use the completed degree-eight map to Eplus, in coordinates

    V² = Q(U) = (4/3)U³ + 9U² − 6U + 1,
    omega = dU/V, eta = U dU/V.

The holomorphic omega and second-kind eta supply an actual two-dimensional
de Rham comparison. Eta has only a double pole at infinity, with residue zero.
At infinity put U=z^(-2) and choose V=sqrt(4/3)z^(-3) times the power series
square root with constant term1. If

    f(z)=(1+(27/4)z²−(9/2)z⁴+(3/4)z⁶)^(-1/2),

then omega=−2f(z)dz/sqrt(4/3), eta=−2z^(-2)f(z)dz/sqrt(4/3).
The residue of (a local primitive of omega) eta is 4/(4/3)=3.
In particular eta is not globally exact modulo omega: the cup matrix in this
ordered de Rham pair is nonzero. No quasiperiodic primitive is being called
a global meromorphic function.

The completed branch tree has e1 real, e2 upper and e3 lower. The two cycles
are double lifts of e1→e2 and e1→e3. For a→b with remaining root d, the
periods of U^j dU/V, j=0,1, are

    4/(i sqrt(4/3)) integral_0^(pi/2)
        (a+(b−a)sin²theta)^j / sqrt(a+(b−a)sin²theta−d) dtheta.

The remaining-root difference stays in an open half-plane; principal square
roots are analytic there. The code enforces this condition on analytic
quadrature boxes. Both second periods are reversed together when needed for
positive omega-period area. Segment subdivision gives outward balls and

    (omega1 eta2 − omega2 eta1)/(2 pi i) = +3.

This matches the residue normalization. The completed integral 2×20 matrix M
then gives all twenty eta pullback periods. Since the algebraic map has
degree8, the pulled-back residue cup is24. Source cycles can be moved off the
finite preimage of infinity: the residues are zero, so their periods depend
only on their compact homology classes. This is a genuine fixed-curve
de Rham operand, not a full original134/Work2 cochain ring or higher-residue
comparison. Its period integral and local residue are independent checks.

For root's mixed two-primary comparison, the branch convention independently
fixes half-cycle labels: half of e1→e2 is T_upper−T_real=T_lower, and half of
e1→e3 is T_lower−T_real=T_upper. Negating a cycle does not change its two-torsion
point. For Eomega, the completed basis is (Omega,zeta6 Omega), with Omega the
positive double real-ray period from1 to infinity. The Abel integral from the
origin at infinity to (1,0) is −Omega/2, hence Omega/2 modulo periods. The
zeta3 rotation gives the point (zeta3,0) at zeta3 Omega/2. As zeta6=1+zeta3,
the labels10,01,11 are respectively (1,0),(zeta3²,0),(zeta3,0). Root's actual
adjoint/kernel calculation remains a separate producer and is consumed with
zero duplicate execution credit.

## Higher-order subtraction for the original selected normalizer

Retain b=3/4, m=u/2, Y exponential with mean1, and

    Psi(z)=1/2 E log(1+bz/Y²), L_u(z)=exp(−u Psi(z)),
    K=b^(−m)exp(−u gamma).

The completed decomposition on Re(z)>0 is
L_u(z)=K z^(−m) F(1/z), where

    F(w)=exp(−m E log(1+Y²w/b)).

All powers use the principal logarithm. The segment from0 to w stays in the
closed right half-plane. There, |1+Y²w/b|>=1 and |F(w)|<=1. Differentiating
the exponent j times gives an absolute bound

    kappa_j = m (j−1)! (2j)! / b^j.

Faà di Bruno, or induction on the derivative of an exponential, bounds
|F^(n)(w)| by the positive complete Bell polynomial mu_n defined by

    mu_0=1,
    mu_n=sum_(j=1)^n binomial(n−1,j−1) kappa_j mu_(n−j).

At zero F^(n)(0)=(−1)^n mu_n. All differentiations are justified by the
finite exponential moments E(Y^(2j))=(2j)!; no moment of the heavy-tailed
original X_u is used. Taylor's integral remainder along the complex segment
therefore proves, for every integer p>=0 and every u>0,

    |L_u(z) − K sum_(j=0)^p (−1)^j mu_j z^(−m−j)/j!|
      <= K mu_(p+1)|z|^(−m−p−1)/(p+1)!.

This is an all-order estimate, not an assertion that the full asymptotic
series converges. For the implemented p=2,

    mu1=u/b,
    mu2=(u²+12u)/b²,
    mu3=(u³+36u²+720u)/b³.

The normalized Gamma survival Q(a,x) has the completed transform
Qhat_a(s)=[1−(1+s)^(-a)]/s. The elementary Gamma integral gives the exact
survival mass of each subtracted power,

    B_j=K (−1)^j mu_j Gamma(a+m+j)
             /[j! Gamma(a) Gamma(m+j+1)].

Subtract these finite exponentially weighted signed measures in the completed
Fejér/Laplace argument. At s=−1/8+it, z=−s, the new representation is

    Z_a(u)=1−sum_(j=0)^p B_j
      −(1/pi) Re integral_0^infty Qhat_a(s)
             [L_u(z)−K sum_(j=0)^p (−1)^j mu_j z^(−m−j)/j!] dt.

All u,a>0 are allowed in this written theorem. The omitted tail beyond T is

    K mu_(p+1)/[(p+1)! pi]
       [T^(−m−p−1)/(m+p+1)
          +T^(−m−a−p−1)/(m+a+p+1)].

The supplied bounded CLI uses p=2, canonical rational strings,
1/64<=u<=12, 0<a<=8, error in[10^(-7),10^(-2)], and cutoff<=4096. Its strict
schema rejects boolean order, duplicate/extra keys, noncanonical fractions,
wrong receivers and out-of-bound requests. Valid inputs can still be refused
for work or unresolved quadrature/positivity. Failed development outputs are
retained and not admitted as certificates. The successful u=1/64,a=3/2 input
is below the old1/4 lower bound. Integer a=1 and2 controls simplify Qhat
algebraically; they do not substitute a different clock. A separate identity
Z_1(u)=1−L_u(1) checks the contour numerically with intervals. No native
registration, arbitrary precision guarantee, unrestricted density/score strip
or finite Fox-H representation follows. DLMF8.2 and5.12 supply the precise
Gamma/Beta conventions; the higher-order receiver argument is derived here.

## A quantitative k2 observer chart

Consume the completed sixteen-entry interval Jacobian at
(alpha,b,k,r)=(5/2,3/4,2,2), in coordinates
(A,B,k,r)=(logalpha,logb+gamma r,k,r), at nodes1/4,1/2,1,2.
Its infinity-norm inverse is less than16623. This is a necessary input to a
new proof, not a replay of the k2 local-existence result.

For |coordinate−center|<=1/4, alpha<4, 7/4<=k<=9/4 and7/4<=r<=9/4.
Write t=log y+gamma, q=B+lognode−rt, ell=log(1+exp(q)), g=exp(q)/(1+exp(q)).
The observer is −alpha E_k ell. Its second derivatives follow by differentiating
alpha, ell and the Gamma density. In particular the kk entry is

    −alpha E_k [((log y−psi(k))²−psi1(k)) ell],

and the rr entry is −alpha E_k[t²g(1−g)]. Mixed entries have the corresponding
score, t, g or g(1−g) factors. On this box |psi(k)|<=2 and psi1(k)<=2:
monotonicity and the digamma recurrence bracket psi between psi(1) andpsi(3),
and psi1(k)<=psi1(1)=pi²/6<2. Also Gamma(k)>=integral_1^3 exp(−y)dy>1/4.
For y<1, ell<=4+3|logy|; for y>=1, ell<=4. Every Hessian integrand excluding
the density is bounded by400(1+|logy|³). For example the largest displayed
polynomial is 12t³+64t²+136t+96 with t=|logy|, bounded by400(1+t³).
The density is at most4y^(3/4) below1 and4y²exp(−y) above1. Consequently each
Hessian entry is bounded by

    1600[4/7+6(4/7)^4+2!+5!] = 473328000/2401 < 200000.

Take rho=10^(-12). The induced infinity-norm Jacobian variation is at most
16*200000*rho, so preconditioning by the center inverse gives
q<=16*16623*200000*rho<1/2. For two points in the cube, integrate the derivative
along their connecting segment after preconditioning; the result differs
from their displacement by at most q times its norm. This proves injectivity
and inverse Lipschitz constant33246. The contraction
x↦x−J0^(-1)(F(x)−y) maps the cube to itself when
||y−F(center)||_infinity<=rho/(2*16623), and gives a unique inverse there.
This conservative new radius belongs to k2. The old k1 radius is explicitly
rejected by the new majorant, without asserting its impossibility for k2.
Arbitrary k,r centers, effective compact chart selection, a fixed global
inverse and Fisher/RKHS/native-law maps remain.

## Differential entropy of the original GEM approximants

The blind countable-alphabet Shannon separator is a different receiver. The
original continuous law retains its completed Theory365 total-variation
approximation. Put alpha=u/2, V_j~Beta(1,alpha), X_j~Exp(1),
Y_j=b/X_j², P_j=V_j product_(i<j)(1−V_i), M_n=sum_(j<=n)P_jY_j, and
Z_n=G M_n with independent G~Gamma(alpha,1). The limiting Z=GM has the
original clock law. Let f_n and f denote their Lebesgue densities.

Choose0<delta<1 and alpha(1+delta)−delta>0, set q=1+delta, and choose0<p<1/2.
The Gamma(alpha,scale m) density g_m satisfies

    integral g_m^q dx =
       Gamma(q(alpha−1)+1)/[Gamma(alpha)^q q^(q(alpha−1)+1)] * m^(−delta).

Jensen applies to the mixture, while M_n>=V1Y1 and M>=V1Y1. Thus every n,
including the limit, has the common L^q bound

    integral f_n^q <= C(alpha,delta)
      Gamma(1−delta)Gamma(alpha+1)/Gamma(alpha+1−delta)
      * b^(−delta)Gamma(1+2delta).

All parameter guards are necessary for the displayed integrals: delta<1
controls the Beta endpoint; alpha q−delta>0 controls the Gamma density near0.
For alpha<1 it says delta<alpha/(1−alpha). The completed positive-sum fractional
moment estimate gives the uniform actual-law bound

    E Z_n^p <= E Z^p <= alpha Gamma(p)b^p Gamma(1−2p).

Neither bound assumes a first moment. The code checks changed alpha1/8,5/2,
1/128 and rejects three sharp domain mistakes.

Here is the complete entropy convergence argument. Write B for the common
L^q integral bound and M_p for the moment bound. For0<epsilon<p/(1+p),
the inequality −s log s<=s^(1−epsilon)/(e epsilon), 0<s<=1, and Hölder give

    integral_(x>R,f_n<1) |f_n log f_n|
     <= M_p^(1−epsilon)/(e epsilon)
        [p(1−epsilon)/epsilon−1]^(-epsilon)
        R^(−p(1−epsilon)+epsilon).

This is the weighted small-density mechanism read in the pinned
2609.19217v1 source, with f=|u|² and2alpha there replaced by p here. Its
Schrödinger PDE hypotheses are not imported; the needed bound is reconstructed
directly for the actual Gamma mixtures. For positive entropy, split at K>1.
On f_n>K, log s<=2s^(delta/2)/(e delta) gives the uniform bound

    integral_(f_n>K) f_n log f_n
       <= 2B/(e delta) K^(−delta/2).

On x>R and1<=f_n<=K it is at most log(K) M_p R^(−p).
Hence both entropy tails are uniformly small after K then R are chosen.
On[0,R], completed L1 convergence implies convergence in measure. The L^q
bound makes the positive entropy integrands uniformly integrable; the negative
part is bounded by1/e. Vitali then gives convergence on[0,R]. Combining the
two steps proves that all differential entropies are finite and

    −integral f_n log f_n -> −integral f log f.

For Gamma selection w_a(z)=P(a,z), any a>0, take n>=n0 with A_n=Ew_a(Z_n)>=ell>0.
Such n0 exists by the completed TV theorem and A>0; certified normalizer and
TV bounds can supply an effective ell. The selected densities have the same
proof with B multiplied byell^(-q) and M_p byell^(-1). No restriction p<a
appears. This proves selected differential entropy convergence on the original
continuous receiver. It does not prove entropy convergence of arbitrary
finite digital samplers, whose laws are atomic, nor entropy continuity on an
arbitrary infinite quantum output algebra. A useful sharp numerical modulus
for this continuous-law entropy remains to be implemented.

## Actual infinite QMS: a dimension-free conditional entropy bound

Use the finite trace tau on the actual M81 head tensor the tracial binary UHF
factor. Write sigma for the faithful invariant density relative to tau; its
head entries are81 times the completed PF probabilities, hence
0<s_min I<=sigma<=s_max I. Suppose the initial density h obeys
delta sigma<=h<=M sigma. Every positive sigma-preserving predual map preserves
this order interval. In particular both the all-scale semigroup and every
truncation do so. For densities h,k in the interval, put
a=delta s_min, b=M s_max. Integrating the trace derivative of x logx along the
straight positive segment gives

    |D_tau(h||sigma)−D_tau(k||sigma)| <= C ||h−k||_1,
    C=max(|1+log a|,|1+log b|)+||log sigma||.

The trace derivative formula follows first for matrices from the resolvent
formula for log and tracial cyclicity; bounded spectra in[a,b] allow uniform
polynomial/resolvent approximation in the finite von Neumann algebra. This
argument does not demand commutation of h,k,sigma. The same bound follows by
approximating x logx with polynomials whose derivatives converge uniformly.
The actual cb semigroup tail8t2^(-N) therefore gives the relative-entropy error
C*8t2^(-N). The code computes C for delta=1/2,M=3/2 using the actual PF density
and verifies a genuinely noncommuting0,42 head-corner density in this interval.
The estimate is independent of the number of tracial tail bits. Arbitrary
ancillas need their own finite reference density bounds; typeIII ancillas
are not covered by this trace argument.

On a norm-C1 density orbit h(t), uniformly bounded above and below, the same
functional calculus gives the exact chain rule

    d/dt D_tau(h(t)||sigma)=tau(h'(t)(log h(t)−log sigma)).

Each bounded Lindblad perturbation term has L1 norm at most8*2^(-n) on a
normalized state. Thus its production contribution is absolutely summable,
with omitted tail at most8*2^(-N)||logh−logsigma||. This supplies a regular
domain result and a precise sufficient input for the full production limit.
It does not prove automatic positive-time norm regularization, an unrestricted
L1 chain rule, or a uniform Gross constant. Finite entropy alone does not give
the bounded-density guard. Original arbitrary normal-state and physical-clock
questions remain pending under their exact predicates.

## Cable degree, form domain and full modular covariance

There are two different cable Hilbert spaces. The completed dd* operator
used in the memory calculation acts on directsum L2(edge), with the81 unit
vertex masses appearing through d* and the signed endpoint functional
v_a(f)=sum_in f(ell)−sum_out f(0). Its closed form is

    sum_edges integral |f'|² + sum_vertices |v_a(f)|²,

plus the bounded potential V=−1/[4(1+s)²]. The shifted Hplus=H+1/4 is
nonnegative. Its form domain is the direct sum of edge H1 spaces. The
operator domain additionally requires the actual derivative/endpoint-flux
equations −f'(0)=v_start, −f'(ell)=v_end. These are not continuity equations
for degree-zero scalar functions.

For this actual degree-one edge receiver, impose zero values at the endpoints
and finitely many interior label cuts. Compactly supported smooth functions
in the resulting intervals are dense in edge L2. The restricted form is
closed, positive and densely defined, and its domain embeds in the original
form domain. Its resolvent tends strongly to I and commutes with phases
constant on each interval. Thus the completed faithful-state UCP correction
can be applied once the retained M81 representation is identified with these
labels. This is an actual form-domain route; it does not preserve the full
operator domain, since zero values do not force zero derivatives, and does
not commute with the original H. The memory producer is compatible with
retained fine edge detail and supplies no missing M81 label isomorphism.

For the distinct degree-zero space L2(edges) directsum C^81 with positive
atomic vertex masses and trace-compatible form domain, forcing zero at a
vertex kills a nonzero Hilbert coordinate. The restricted domain is not
dense; its closure is contained in the atomic-coordinate-zero subspace.
Cut resolvents there approach that projection, not I. This exact obstruction
must not be applied to the preceding edge Hilbert space. The affine edge17
test, with its actual length25/49 and unit vertex mass, illustrates the
trace mismatch after assigning different vertex/edge phases. It is not an
operator-domain test for dd*.

Head modular covariance also differs from full extension-state covariance.
The finite tensor control has S commuting with sigma_head tensor I but not
with sigma_head tensor rho_tail. A diagonal tail replacement repairs this
finite example; it does not prove infinite geometric regularity. For an
explicit hostile tail state, choose a normalized internal step function psi0
on a cell, outside H1, as a simple eigenvector of a faithful trace-class
rho_tail. Complete it to an orthonormal eigenbasis with positive distinct
summable eigenvalues. Any selfadjoint S commuting with rho_tail preserves
the line C psi0. If its range lies in H1, S psi0 must be zero. Such operators
cannot converge strongly to I. This rules out that commuting smoothing
construction for this admissible bad state, not all UCP approximations or
every previously unspecified extension state. Dense regular intersections
of the actual modular eigenspaces are a concrete reopening input.

## Marked AF factor adapter on a declared noncentral compression

The completed nine hyperfinite II1 ambient factors, their45 grade corners,
and Watatani index5 are inputs. Choose the five displayed actual stage3
prefixes in one endpoint block, one per grade−2,−1,0,1,2. Their indices are
1410,486,0,336,816. Let q_i be these matrix-unit projections, q=sum q_i and
v_i=e_(chosen_i,chosen_0). In the corresponding ambient factor M set
R=q_0 M q_0. The actual matrix units give

    Theta:qMq -> M5(R), Theta(x)_ij=v_i* x v_j,
    Theta^(-1)((x_ij))=sum_ij v_i x_ij v_j*.

The matrix-unit equations prove these are inverse unital *-homomorphisms.
Since each q_i lies in a different original grade, qNq becomes R^5 and the
compressed original expectation becomes diagonal pinching. This is a
concrete expectation-preserving factor adapter on qMq, which is still a
II1 factor. It does not identify the whole original inclusion with its
compression.

The completed PF density is scalar on each selected base-degree projection.
Thus normalized phi_q becomes sum_i s_i tau_R(x_ii), where the exact unequal
s_i are the original prefix weights divided by their five-term sum. Both
maps preserve that state and its modular action. Replacing s_i by1/5 fails
an actual diagonal state check. The target range has center C^5, so the
adapter supplies no Jones subfactor of index5. It also supplies neither
Suzuki's commuting free H-minimal/F2-amenable action nor an identification
with the graph expectation without a finite quasibasis. Those original
source-action and expectation clients remain separate.

## A genuine Witt Cech lift with its nonlinear carry

The completed regular root covers have x=t^(3^n), first Cech algebra
B1=F3[t,d]/d^(3^n), and second algebra
B2=F3[t,d1,d2]/(d1^(3^n),d2^(3^n)). At Witt length1 the additive d-cocycle
is the coboundary of t. At length2, the naive Teichmüller[d] is not additive.
The actual functorial lift is

    w(t0,t1)=[t1]−[t0],
    w(t,t+d)=(d,t²d+td²,...).

For every length L, its universal integral coordinate polynomials satisfy

    w0=b−a,
    wn=(b^(3^n)−a^(3^n)−sum_(j<n)3^j wj^(3^(n−j)))/3^n.

These are the standard Witt subtraction polynomials, derived recursively
from ghosts over the torsion-free universal polynomial ring. Their
integrality is checked explicitly through length4. At that universal level,
the ghost identities telescope and injectivity is valid; hence the resulting
integral polynomial identity descends to every characteristic-three ring.
No injectivity of ghosts over F3 is assumed. The exact identity is
w01+w12=w02. In contrast, the naive first-coordinate-only representatives
have second-coordinate defect d1²d2−d1d2², nonzero already in the actual
level1 ring. The code checks levels1,2,3 at length4, including the nonlinear
coordinates, normalization and coordinate-cube Frobenius transitions.

Naturality preserves restriction, Frobenius, Verschiebung and the V-adic
filtration. The diagonal map to F3[t]/t^(10*3^n) sends d to0, hence all w
coordinates to0, and sends[t] to the genuine target[t]. This is an actual
finite filtered Witt cochain arrow, but it is a coboundary, not a new
cohomology class. It is degree zero and does not manufacture an ordinary
positive-degree de Rham–Witt form. BMS's conjugate/Nygaard comparison concerns
the derived quasiregular-semiperfect receiver; finite Witt functoriality
does not prove its full filtered totalization or any solid tensor-limit
exchange. The original singular A is never declared regular.

The new integral peer's actual AS3 quotients are also consumed: on
v³−v=y⁴−y², w=v+y²+cy, z=y³−y, Z=z−c gives
Z²=w³−w+c² and pullback(dW/Z)=−dy. The trace-zero c=0 deck is
(y+1,v+y−1); the historical (y+1,v+y) is c=2, with trace−3. This changed
marking is a real input to future crystalline reconstruction. The completed
six-package polarized contradiction remains valid for its stated corrected
trace-zero operands. Neither the finite Witt cochain nor smooth CM data
supplies the missing actual integral rank6 F,V and polarization.

## New NPT tangent data and inherited physical/source producers

At the actual Theory412 improved rotation state, take all six independent
2×2 angular directions. With K=[[0,−1],[1,0]], the Cayley path has
dA=2[K,A] and dlogA=2[K,logA]. Differentiate both reset-coupled states:
the other state's contribution −p_other*dA must be retained. The script
computes six certified nonzero quotient derivatives. Taking small rational
Cayley steps against all six signs yields a strict quotient decrease of
approximately2.01919875427e−5. Each block spectrum, positivity and total
entropy are unchanged; the exact negative partial-transpose minor persists.
This is a new simultaneous descent and stationarity separator at a changed
state. It does not solve all54-state constrained stationarity or a global
optimum, and does not identify an original smooth metric/physical clock.

The integral peer's current original-force, cable-memory, finite-source,
digital-law, Work2, signed-resolution and topological constructions are
advisory producer joins. Their current exact references, literal predicates
and qualifications are preserved in the per-consumer packet, with zero
duplicate execution credit. In particular a finite digital law is atomic;
its weak/Wasserstein approximation cannot be silently called TV approximation
to an atomless clock. The two blind questions retain distinct canonical IDs
and the root's alias map. No scalar cable, state equality, finite arithmetic
history or completed additive chain inverse supplies the original common
physical clock or all higher native operations.
