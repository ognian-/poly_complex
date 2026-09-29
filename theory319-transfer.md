# Theory319 — commutative higher projection and metric-independent F comparison

Receiver-local written proofs; exact finite companions are separate from the
analytic premises. Continue the actual Theory317/318 coefficient CDGA and
projective bundle, not the noncommutative S,T receiver.

## 1. The terminating projection is C-infinity

Let A=Q[x]/(x³) tensor Lambda(y), |x|=2, |y|=1, dy=x, and
H=Lambda(v), |v|=5. Theory318 proved the complete A-infinity equations for
p1 retaining1,x²y and p2(x,x²)=p2(x²,x)=v, with every other p2 value and
every pn for n>=3 zero. Its strict inclusion i(v)=x²y is multiplicative.

Use the desuspension s:A→A[1] of degree-1, and define
bar(p2)(sa,sb)=(-1)^|a| s p2(a,b). The suspended shuffle condition is

 bar(p2)(sa,sb)+(-1)^((|a|-1)(|b|-1)) bar(p2)(sb,sa)=0.       (1)

Both nonzero inputs have even degree, so their suspended degrees are odd.
Consequently (1) is p2(a,b)-p2(b,a)=0. In every other basis pair both
terms vanish. Bilinearity proves all two-input shuffles; all higher
shuffles vanish because pn=0. Together with the inherited, independently
checked A-infinity equations this proves that p is a strictly unital
C-infinity quasi-isomorphism. The strict i is also C-infinity and p i=id.
No explicit full C-infinity homotopy i p~id is supplied here.

The suspended minus sign is essential: treating the shifted x,x² as even
would produce2v instead of zero. Replacing p2 by k p2 preserves shuffles
for every k but violates the A-infinity equation on(y,x²) unless k=1.
Thus commutative symmetry alone does not certify a higher morphism.

## 2. A new geometric positive receiver: two complex F-filtered endpoints

Retain Z=P_quot(O+O(1))/CP² and its free model
K=Q[X,C] tensor Lambda(a,b), da=X³, db=C²-XC, with
F(X)=F(C)=1,F(a)=3,F(b)=2. Keep X represented by the fixed pullback
Fubini–Study curvature omega. Choose two smooth Hermitian metrics on
O_Z(1), giving real(1,1) forms eta0,eta1 in the same class c. Let fj be
the actual complex F-filtered maps of Theory317, with fj(a)=0 and
fj(b)=betaj of type(2,1), d betaj=etaj²-omega etaj.

There is an F-filtered polynomial-interval CDGA homotopy between f0,f1,
with F(dt)=0. This is stronger than the unfiltered comparison of Theory318,
but deliberately has two complex F-filtered endpoints rather than its
incompatible strict real endpoint.

Proof. On the compact Kähler Z the Hodge-to-de Rham spectral sequence
degenerates and H(F^r Omega*)→H(Omega*) is injective with image F^r H.
This is a source-scoped standard compact-Kähler premise, not inferred from
a finite matrix. The exact(1,1) difference delta=eta1-eta0 consequently
has a primitive kappa∈F¹ Omega¹. It can also be chosen from the logarithm
of the metric ratio by the ddbar formula. Set

 H(X)=omega, H(C)=eta0+t delta-kappa dt, H(a)=0.             (2)

With coefficient-first dt, D H(C)=delta dt-d kappa dt=0.
Write H(C)²-omega H(C)=R(t)+U(t)dt; then
R=eta_t²-omega eta_t and U=(omega-2eta_t)kappa, and dU=-R'.
Each R coefficient is exact in F²: its class is c²-xc=0 for every t.
Choose a polynomial beta(t)∈F² Omega³ with d beta=R. Correct its endpoints
by closed F² forms to impose beta(0)=beta0,beta(1)=beta1.
Now U+beta' is closed in F² Omega³. Since H³(Z)=0, injectivity implies
H³(F² Omega*)=0. Choose polynomial xi(t)∈F² Omega² with

 d xi=U+beta'.

Then H(b)=beta+xi dt obeys D H(b)=R+U dt. The assignments preserve F and
all relations, so freeness extends them to the required CDGA homotopy.
All choices, supports and analytic premises are retained. Neither a rational
primitive nor a real F² degree-three primitive is asserted.

## 3. What this changes and what it does not

The complex F-filtered map is now independent, up to a constructed filtered
homotopy, of the chosen quotient metric. This gives a genuine geometric
transport law across degree2 curvature, degree3 relation primitive and
degree2 homotopy correction. It is not merely matching Hodge numbers.

The inherited strict-real obstruction remains: a real degree3 F² form is
zero, whereas the fixed curvature relation need not vanish. The rational
PL arrow has no supplied compatible geometric weight diagram; this new
complex endpoint comparison does not silently complete it. Full W/F/DB,
support-relative compatibility and an executed global primitive solver
remain future inputs. No categorical-Kähler conjecture is discharged.

## 4. Finite interface

The executable receiver checks all36 suspended shuffles and the inherited
arity2..4 equations with the all-arity support proof. It also returns the
precise typed endpoint of the written filtered homotopy, but does not
execute an unspecified geometric solver. Wrong coefficients, signs,
receivers or extra fields reject. automatic_promotions=0.
