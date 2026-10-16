# Theory424 geometry advisory derivations

This packet is a new receiver-local pass on all26 geometry tests in the frozen
opening. It does not close their broader questions. The six actual completed
same-W coordinates, all9472 mixed second syzygies, the1620-conic census and the
423 rank-existence theorems are inherited inputs, not discoveries here.
Authority is written argument plus exact computation unless stated otherwise;
there is no automatic promotion, formal verification, or new native grammar port.

## Arity six on the actual retained cellular receiver

`probe_moment_arity6_v2.py` imports the unchanged l1,l2,l3,l4,l5 and contraction
from421–423. In graded alternating Hom the arity-six obstruction K6 has odd
Hom degree -3. The contraction solution is

    l6 = -Alt(h K6 - ip K6 h_tensor).

The sign between the two terms follows from this odd Hom degree. The program
computes the Koszul signs before canonicalizing repeated inputs, retains every
nonzero canonical value, and checks the full ordered identity on6^6=46,656
inputs over Q(g). There are146 canonical input patterns,8,790 nonzero K6
values and8,538 nonzero l6 values. Setting l6=0 fails8,790 identities. The
coefficient and g=1 denominator lists are retained; this is not an integral
operation. The L-infinity source2609.23527 supplies the shuffle convention;
2609.34822 supplies the Hom-contraction mechanism, not its degree>=2 DGCA
existence theorem, whose hypotheses fail here. Arity7+, alternative lower
operations at g=0, divided/integral refinements and the actual ambient
Floer/brane/quilt/Novikov adapter remain. Early debug failures arose from
Python negative integer powers introducing floats; only the exact parity-based
v2 output is operative. No standalone arity-six public service is claimed.

## Same-W actual overlap and its dual

On each inherited completed A_m stalk, m=2 or3, write tr=u/r and tv=s/v on
D(r v). The two regular sequences are

    fr=v-tr^m, gr=s-v tr; fv=v-tv^m, gv=u-r tv.

With S=sum tv^(m-1-j)tr^j, the map from the v Koszul resolution to the r
resolution is

    T1 = [[1,0],[-S/v,-r/v]], T2=det(T1)=-r/v.

Both chain identities and the inverse are checked in the actual Laurent
coordinate ring, for m2,m3 and a changed m4 control. The opposite orientation
fails. On Hom, precomposition induces the coordinate matrix transpose(T1),
not an unexplained identification of the two resolutions; degree two is
multiplication by -r/v. The determinant cocycle has logarithmic differential
dr/r-dv/v. This is an actual puncture overlap/Atiyah ingredient. It does not
construct the full algebraic global cover, triple-overlap cocycle, conductor
patches, global Ext spectral sequence/d2, or all16 deformation directions.
`same-W-transition-output-v2.json` is the operative dual-map qualification.

## Quantitative coefficient selection on the original crystalline maps

The423 original AS3/A5 and AS3/J7 construction is

    Y(c)=sum_(i=0)^(N-1) 3^(N-1-i) Ft^i X Vs^i sigma^i(c).

Use a fixed maximal minor for which the chosen X has unit determinant. In
independent conjugate coordinates, its degree-d coefficient in sigma0(c)^d
has valuation d(N-1). An integral normal basis in the unramified coefficient
ring has a conjugate change-of-coordinates matrix with unit determinant. Its
symmetric-power coefficient change is likewise integral invertible. Therefore
some degree-d coefficient before a normality-preserving shift has valuation
at most d(N-1). Set c=c0+3 sum a_j beta_j, with c0 normal modulo3. Some
highest coefficient of the resulting polynomial P has valuation at most Nd.

The source1212.5694 coefficient/interpolation method is applied integrally:
for |beta|=d, Delta^beta P(0)=beta! [a^beta]P. All points in this difference
have nonnegative coordinates and sum at most d. Since v3(beta!)<=v3(d!),
at least one value in the integer simplex has valuation at most Nd+v3(d!).
Thus one needs binomial(N+d,d) candidates and precision one greater than this
bound. Exact changed polynomial and semilinear examples check the argument.

For A5, N24,d4 give20,475 candidates, minor valuation<=97 and precision98.
For J7, N12,d6 give18,564 candidates, valuation<=74 and precision75. The
valuation bounds also bound the O-length of the corresponding finite
cokernel (for A5 after quotienting the rank-two kernel). This replaces the
old unbounded-precision existence search by a finite proved bound. It does
not select an actual coefficient or compute Smith invariants: high-precision
actual F,V, coefficient selection, kernel/saturation, pairing, Hodge
filtration, Cartier-dual embedding, O-action and original95 interfaces remain.

## Actual C11 finite torsion obstruction

The new `C11_cech_v1.py` applies the original hyperelliptic reduction formula
to y^2=x^11-1. In the Cech basis, the second block has coefficients
(11-2j)/2, j1..5; the largest3-adic loss in the basis change is two, not one.
The same scalar reduction formula as419 therefore bounds each omitted term by

    k-1-2 floor(log_3(4k+1)).

For k>=24, 3^floor(k/3)>4k+1 (check24,25,26 and propagate in steps3).
Hence truncating at max(24,3(precision+1)) suffices. This is an all-tail
proof, not stabilization. The code verifies integral F and the original cup
similitude F^t J F=3J and FV=VF=3. Its source is the pinned earlier exact
Kedlaya reduction and the explicit Cech formulas, not a new imported
identification of C11 with A5 or J7.

The coefficient ring is W2(F3)=Z/9; scalars are Frobenius-fixed. This is not
an assertion for coefficient extensions with nontrivial scalar Frobenius.
Using actual AS3 F,V modulo9, form the120-by60 matrix C for
FtX-XFs and VtX-XVs. Its mod3 kernel has dimension6. If k is a mod3 solution,
a lift exists exactly when C*k/3 is in image(C mod3). A basis L of the left
kernel tests this condition. The resulting Bockstein L*C*k/3 has rank6;
therefore no nonzero mod3 solution lifts modulo9. The output stores all
matrices, the mod3 basis and obstruction. This does not say Hom modulo9 is
zero: multiples of3 of mod3 solutions remain. It sharpens the original
rational slope obstruction and does not replace filtered/PD/syntomic,
original95/state, deck/cup/marking or solid comparisons. This new finite
producer is kept separate from the analytic/integral singular Witt results.

## A genuine central theta section, and conductor sections

On the actual A=G times F, let phi:G→F have degree72, L=O_F(0),
Gamma=q1^-1(0), qn(u,v)=phi(u)+[n]v. The theorem of the cube (Milne, Abelian
Varieties, Cor5.3–5.4, pp27–28) gives an isomorphism

    qn*L = (q1*L)^n tensor (phi*L)^(1-n)
           tensor prF*L^(n(n-1)).

This follows also by the quadratic recurrence in n and its values n0,1.
The bundle P=phi*L tensor O_G(-72*0) is degree-zero symmetric, so P^2=O.
At n9 the remaining exponent1-n=-8 kills P. Therefore

    O(q9^-1(0)+9V) = O(9Gamma-567V+72H) = Theta^9.

This is an actual line-bundle identity, stronger than the integral peer's
class identity; a scalar rigidification is retained. Its effective divisor
produces one nonzero section of Theta^9. The divisor is the peer's actual
nine-component smooth kernel plus9V. No basis of H0(Theta), nonvanishing at
every point, or expanded polynomial ideal is claimed.

For the423 central projective pinch with normalization
P_A(O plus N), N=Theta tensor T_a*Theta^-1, a of order2, the already descended
H=O(1) tensor Theta has section ring

    R_n = {(s0,...,sn): sj in H0(A,Theta^n tensor N^j),
                       s0=T_a*sn under the retained gluing}.

Multiplication is convolution with actual bundle multiplication. The two
endpoint restriction maps are independent and surjective for n>0. Each
summand has dimension9n^2 and no higher cohomology, by ampleness on the abelian
surface. The normalization/conductor exact sequence yields h0(H^n)=9n^3,
higher cohomology zero, and H^3=54. This is a written geometric equalizer;
explicit theta bases and translation matrices remain required for equations.

At the actual completed nodal boundary xy=0, the matrix-factorization source
2609.28824 is adapted to the family with parameters l,m, lm=0. Generators
u,v satisfy yu=mv and xv=lu. Matrices

    A=[[y,-l],[-m,x]], B=[[x,l],[m,y]], AB=BA=(xy-lm)I

supply the periodic presentation. The coefficient module has normal basis
{x^a u,y^b v:a,b>=0}: the only cross overlaps reduce to lm=0. Hence it is
flat over every, including nonreduced, parameter algebra with lm=0. The
code tests l=e,m=e^2 over Q[e]/e^3 and reversed/one-sided variants; l=m=e
is rejected. This local flat family does not establish a global Poincare
sheaf, cusp descent, or the global sheaf-stack conductor universal property.

## Cubic marked-chart inverse

The actual421 flat cubic family has four quadrics in six homogeneous
coordinates and eight rational parameters a0..a7, with1+3a4 nonzero. Given a
rank-four coefficient subspace N in the recorded21-monomial order, impose
M(a)*ker(N)^t=0 and (1+3a4)inv=1. Generically, over Q(b0,..,b7), the ideal
is exactly the diagonal point a=b. The current generic lift file strengthens
that existence result: it stores explicit coefficient polynomials expressing
every a_i-b_i in the69 generators, each multiplier of degree at most2, and
checks every identity exactly.

Consequently a Macaulay row-space computation using multipliers of degree<=2
recovers the parameters on a dense open subset. Each pivot chart is rational
in N; the proof gives a degree<=5 Macaulay construction, not a numerical
period-to-rational-number oracle. `cubic_inverse_v1.py` is a separately
callable exact service. It accepts a rational4-by21 basis, extracts linear
relations, solves, and verifies the exact forward quadratic row space. Two
changed parameter tuples with nontrivial GL4 basis transformations pass;
wrong size, deficient rank and changed receiver reject. Failure of this
bounded procedure is reported as refusal, not nonexistence. No new equations
on the full Hodge locus or marking comparison beyond this actual chart are
inferred. Invocation: Sage runner plus cubic_inverse_v1.py and a JSON file
containing coefficient_basis (and optionally the exact receiver string).

## Relative conic candidate and the132 genuinely new supports

The old principal-QQbar attempt was replaced by an exact quotient calculation:
K=Q(g) degree16, L=K[h]/hp degree96, M=L[i]/(i^2+1) dimension192, with the
actual421 relative polynomial hp. This retains all algebraic factors and both
i embeddings rather than choosing an unproved root. The quadratic conic
coefficients for curves49 and65 have factors c_g(zeta+1) and c_h*zeta,
with c_g^3=g^2,c_h^3=h^2. Cubing reduces their equality to

    -g^2 A(t)^3-h^2 B(t)^3=0.

For each i sign, exact Euclidean division shows the actual sheet-difference
cubic r(t) divides this polynomial. Both remainders are zero and the gcd is
monic degree3. This is a concrete candidate intersection locus over the
coefficient algebra after the earlier timeout. Cubing forgets the principal
phases: it does NOT establish the original geometric intersections. Next
retain the marked complex place, restore the two cube roots, check the
uncubed equality at each cubic point, then multiplicity and the other two
pairs54/72,69/80 and14-coefficient pencil. The earlier relative NumberField
attempt exceeded PARI memory; its log is forensic, not the operative result.

For all132 orbit vectors outside the old positive cone, the current exact
check gives square -2 and hyperplane degree2. Theory408 already proved the
complete1620-conic census and its inverse-class domain. This check places
these changed targets in that inherited existence domain; it is not new
existence. Actual equations/new supports, field places, rational functions
and all144 actions remain. Signed NS expressions alone are not effective
unions of the old174 supports. Root's current degree36 cover and integral
rank98 lattice are consumed on their stated carrier, not as those equations.

## Mixed next map, CM15, CM19 and CM11

From the actual9472 degree-five second syzygies, select the first two
coefficient blocks,146 generators. Their2336 degree-six linear multiples
have zero exact kernel over the original characteristic-zero coefficient
field. Every support component is checked. A degree-six third relation
therefore cannot be supported only in these two blocks. The full third map,
other cross-block supports and all higher products remain; neither a full
Betti number nor a vanishing of all third syzygies is asserted.

For the actual CM15 smooth double cover Y→X of the fourfold branched in|2L|,
L ample, U=X minus D is smooth affine of dimension4. The anti-invariant
summand of the finite pushforward is j_! of the sign local system. Thus
H^k(Y,Q)^-=H_c^k(U,sign). Poincare duality and the affine CW dimension theorem
(primary source2505.01906, introduction, classical theorem) imply vanishing
for k<4. In particular there are no anti-invariant divisor cohomology classes;
products of divisors still push into the old divisor-generated ring. Two
first possible anti classes have degree8, not4. The changed dimension2
control does not force anti H2 to vanish. No Chow-group vanishing or universal
obstruction to independent invariant correspondences follows.

For CM19, all232 irreducible quadratic donor polynomials lambda^2+b lambda+c
with |b|,|c|<=8 were subjected to exact good split-place tests using inherited
point counts at191,229,419,457 as inputs.228 are excluded by the saved
Frobenius test. Four remain: x²-3x+8, x²-x+6, x²+x+6, x²+3x+8. There are no
new point counts or universal donor exclusions. These four actual algebraic
donors and nonsplit places are concrete next tests.

For each actual CM11 eigenvalue lambda, the new restriction/corestriction
calculation gives v2((lambda^(2^r)-1)/(lambda-1))=r, checked r1..6 and proved
for allr by the inherited valuation identity. Thus the base order-two class
restricts to a2^r multiple in the larger Z/2^(r+1) group; norm returns the
old order-two information. Primitive higher-order regulators require new
extension-defined cycles. The55 homotopies, actual detector, integral
preimage and cycle construction remain; this is not a regulator solution.

## Current peer comparison and strongest successors

The current analytic octic form specializes in the tail chart to Z dZ/H;
root's signed projector cancellation and900-dimensional unit-monodromy
calculation are used only under their exact sheet/orientation/marking guards.
They do not identify the original24 integral classes. Integral Q8's actual
unimodular retraction, signed22 exact H3=0 and singular Witt products remain
separate from this lane's smooth C11 obstruction and theta section. The
conditioned comparison is advisory pending fresh independent review.

Next: execute the bounded actual crystalline selection at precisions98/75;
restore the conic cube-root phases; extend the explicit cubic inverse to new
marked geometric charts; build theta section bases from the genuine Theta9
section; use actual same-W overlap maps in a global Cech complex; attempt
cross-block mixed third syzygies; test the four surviving quadratic donors;
and seek independent invariant CM15 cycles. Every untouched clause of all26
original tests and every historical/source/discovery consumer remains live.
