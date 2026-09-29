# Theory319 — rank-changing metric certificates and exact loss of rigidity

Use the actual marked-ruler constraints F1,F2,F3 of Theory318, not a new
polynomial with a relabelled receiver. For e>=0 define

 E_e(X,Y,s)=(e² F1²+e² F2²+F3²)/2.                       (1)

The geometry and all three constraints are unchanged; the measurement
metric degenerates at e=0. This tests when a certificate really controls
the geometry rather than merely a surviving observation.

## 1. Sharp weighted quartic jet

Near(1,0,1) put s=1+t, X=1+a t², Y=t+b t². The leading constraint
coefficients are f=(-a+b+1,-a-3b-1,2a+1). With mu=e²,

 min_(a,b) (mu f1²+mu f2²+f3²)/2 = 4mu/(5+2mu),           (2)

for mu>0, uniquely at

 a=(2mu-5)/(4mu+10), b=-(2mu+3)/(4mu+10).

A denominator-free proof uses 3f1+f2+2f3=4 and the identity

 (5+2mu)Ejet-4mu
 = [mu(f1-3f2)²+(2mu f1-3f3)²+(2mu f2-f3)²]/4.           (3)

All terms are nonnegative for mu>=0; the displayed minimizer realizes
equality. At mu=0 equality requires a=-1/2 and leaves b arbitrary.
The transverse Gram is [[2mu+4,2mu],[2mu,10mu]], determinant
8mu(2mu+5). Its rank drops from2 to1. The native Jacobian's third row is
already dependent at the stop; pretending all measured constraints are
independent would miss this change of kernel and the quartic obstruction.

## 2. An all-points local bound, not only a jet

Keep the Theory318 box radius0<d<=1/4 and its exact elimination
g(s)=F3-c1 F1-c2 F2=(s²-1)²/(2s²). Let C1(d),C2(d) be its proved
uniform bounds on |c1|,|c2|, and L(d) its lower bound for g/(s-1)².
Weighted Cauchy–Schwarz gives, for every point in the box and e>0,

 E_e >= L(d)² (s-1)^4 / (2(1+(C1(d)²+C2(d)²)/e²)).       (4)

As d→0 the coefficient tends4e²/(5+2e²), matching(2); the polynomial
curve above proves sharpness. Zero energy for e>0 forces all original
constraints zero and reconstructs precisely(1,0,1) in this box, with
the original marked geometry. The estimate is uniform on e>=e_min>0.

At e=0 the energy is F3²/2. The entire circle X²+Y²=1, with s free,
has zero energy. Thus neither a positive quartic modulus nor equality
reconstruction survives that stratum. For example(1,0,1+delta) with
0<delta<=d has zero E0 but is not the marked stop. This is a native
counterexample, not a failure of a numerical optimizer.

## 3. A rank-changing coefficient repair with an explicit dependent row

Independently of(1), observe binary Gram G through v_e=(e u,v):

 C_e(G)=(e²G11,2eG12,G22,e²G11+G22).                     (5)

The fourth row is the first plus the third. Its rank is3 for e>0 and1
at e=0. The target is C_e([[3,1],[1,5]]), inherited from Theory318.
For e>0 a compatible coefficient error has the exact right inverse
(r1/e²,r2/(2e),r3); the fourth error must equal r1+r3. Its norm cannot
be uniform as e→0. At e=0 only G22 is observed: repair that entry and
retain the other two, explicitly reporting the two-dimensional kernel.

If the proposed Gram has an exact strict floor m and the symmetric
correction has row norm delta<m, the repaired Gram retains floor m-delta.
The physical quadratic form in(u,v) only retains floor
(m-delta)min(e²,1), which vanishes at the rank-jump. Strict positivity in
the latent Gram must not be mistaken for strict positivity after a singular
measurement. This is a coefficient-geometry comparison, not equality of
the Gram(5) with the ruler energy(1).

## 4. Integer boundary comparison at the singular stratum

The inherited two-boundary metric extends to
D_e=[[48e²,-16e],[-16e,20]], det D_e=704e². For positive integer e,
its Smith factors are4 gcd(e,5) and176e²/gcd(e,5): the first is the gcd
of all entries, the second is the determinant divided by it. At e=0 the
cokernel is Z⊕Z/20, not a finite residual with a limiting cardinality.

For E(u,b)=u^T D0 u+2u^T b+b^T b on Z², b1!=0 makes the energy
unbounded below along u1. If b1=0, all u1 minimize once u2 is nearest
to-b2/20; all ties are retained. Thus a singular Schur/integer fold requires
compatibility with the null direction, not just dropping an eigenvalue.
No assertion identifies this integral energy with the geometric ruler metric.

Authority: written rational identities and all-points inequalities, exact
finite companions and selected Lean algebra. automatic_promotions=0.
