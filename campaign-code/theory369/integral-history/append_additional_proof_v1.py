from pathlib import Path
b=Path(__file__).resolve().parent
s=(b/'advisory-proof-v1.md').read_text();s+="""

## 10. Cross-input: actual fibre-square ramification and jet variance

The analytic reader supplied the already admitted global fibre-square
F:S=P(O_E⊕L)→S'=P(O_E⊕L²), with local coordinates (z,w)↦(z,w²).
This is new input after the first proof freeze. On the infinity chart it is
(z,u)↦(z,u²), so both named sections are ramification divisors. Literal
chain rule, without dividing by w, gives

V₂=2wv₂, A₂=2wa₂+2v₂², B₂=2wb₂+6v₂a₂,
W'=2wW+2v₁v₂²,
F₁'=2wF₁+6v₁v₂W,
F₂'=4w²F₂−12wv₂²W−12v₁v₂⁴.

The top quotient is diag(2w,4w²). Thus the natural tensor bundle
pullback arrow is **F*(Ω_{S'}⊗K_{S'})→Ω_S⊗K_S**, not the reverse.
Over C its local cokernel is O/(w)⊕O/(w²). This is a local splitting;
no global splitting is asserted. The determinant is 8w³, so its divisor
is 3R, R=D₀+D∞. This agrees with det(Ω⊗K)=K³ and
K_S=F*K_{S'}+R. At w=0 the top generators vanish, but the two displayed
lower invariant terms can survive. Accordingly a top-jet or Jacobian
rank test alone cannot replace the full reparametrization-invariant
transition. fibre-square-full-jet-receipt-v1.json independently checks
all literal polynomials. The geometry and analytic readers retain their
own source/carrier responsibilities; no 376/native adapter follows.

## 11. A nonlinear EML primitive with an actual inverse and a parity obstruction

Take f(x)=x+x³ on R. Its derivative 1+3x² is strictly positive, and its
limits are ±∞, so it has an actual global real analytic inverse h.
Both f and h are odd. Define M(x,y)=x−y, distinguished element0,
and S(x,y)=f(x)−h(y) on all R². The three displayed source M laws hold:
M(x,0)=x; M(x,x)=0; M(x,M(y,z))=x−y+z=M(z,M(y,x)).
The distinguished constant is c=f(0)=0. Unlike the inherited identity
example, this primitive is nonlinear, has third derivative6, and has a genuine
nonrational algebraic inverse. The Taylor series begins
h(y)=y−y³+3y⁵−12y⁷+55y⁹+O(y¹¹), checked by literal composition.
A rational h would be a rational right inverse of the degree-three map
f:P¹→P¹, contradicting 3deg(h)=1; there is no rational inverse field
closure hidden in the jet calculation.

There is a stronger structural obstruction than a bounded search:
all closed S terms starting from c=0 evaluate to0; every unary S term
starting from x and c is odd, by induction under simultaneous sign
reversal. Thus constant1, exp(x), and the nonzero even function x² are
not expressible in this declared one-primitive signature. Full nonlinear
third-jet data and M-law agreement therefore do not imply elementary
function generation. This supplies a reusable zero/parity invariant for
all odd invertible f with f(0)=0 and subtraction M, while leaving the
full classification of generating pairs and the actual376 operation DAG
pending. nonlinear-eml-parity-receipt-v1.json checks the stable algebraic
kernel; the parity proof is the written structural induction.

## 12. Source-status and cube priors on declared events

For the retained Thompson old-position observer, solve the exact source
six-variable first-passage equations at e=h=1/4 and termination probability
ℓ=1/2. These are an absorbing finite-state system; each row of its
unresolved transition matrix has sum ≤1/2, so the solution is unique.
additional-source-native-receipt-v1.json supplies an independently solved
rational vector. In particular exact state (−4,E) has strictly positive
old-position acceptance probability r, whereas exact (−5,E) has zero
probability even though both have the same clipped score state (−4,E).
This is a future-law distinction, not only the old scalar-score replay.
It reinforces the separately constructed conditional graph fibre law:
coarse state information may suffice for one scalar reward but fail for
an old labelled position or full history. No theorem identifying the
source process with the initialized376 machine is imported.

The source cube recursion has declared Jacobian
J_N(α)=∏_{k=1}^{N−1}(1−α_k²)^{N−k} on (−1,1)^N.
For N=4, independently expanding each polynomial gives
V₄=2·(4/3)·(16/15)·(32/35).
On the SAME event |α₁|<1/2, the uniform-coordinate probability is1/2,
whereas normalized geometric volume is
[∫_{−1/2}^{1/2}(1−a²)³da]/[∫_{−1}^{1}(1−a²)³da],
a different exact rational recorded by the checker. Side length2 and
all three polynomial powers are retained. This does not supply a map
from that correlation-matrix region to the Fermat carrier.

There is also an actual S chart test, independent of that source carrier:
on a sufficiently small four-real-dimensional cube in one product chart,
Φ(x,y,u,v)=(z=x+iy,w=e^z(u+iv)) has real Jacobian exp(2x).
Choosing x∈[0,ε], ε>0 small enough that the chart embeds, the event
x<ε/2 has uniform-coordinate probability1/2 but volume-weighted
probability (e^ε−1)/(e^{2ε}−1)=1/(e^ε+1)<1/2.
This exhibits full-Jacobian prior variance on the actual ruled surface.
The local chart cube is not the original Fermat cube, no common selection
kernel or global uniform measure is inferred, and positivity/finite
normalization are stated explicitly.

## 13. New nonabelian source tree/circuit construction in the actual full group

Let Γ be the diamond graph with triangles012 and023, and no edge13.
Choose the embedded star tree T={01,02,03}; call its edges a,c,e.
Every tree path replacing an ambient edge lies in a named actual clique:
12=a^{-1}c in clique012, 23=c^{-1}e in clique023.
The dual tree-clique graph is a—c—e, hence its RAAG is F(a,e)×Z(c).
The full signed simple circuits are the two triangles and the outer
four-cycle. Retain BOTH triangle orientations and every integer k.
Writing b=a^{-1}c, d=c^{-1}e, the actual allowed commutations [a,c]=1,
[c,e]=1 imply b^k=a^{-k}c^k, d^k=c^{-k}e^k for all k∈Z.
Substitution proves a^k b^k c^{-k}=1 and the reversed triangle relator,
c^k d^k e^{-k}=1 and its reversal, and
a^k b^k d^k e^{-k}=1 for the outer circuit.
No commutation between a and e is used or allowed. The checker retains
the nontrivial commutator [a,e] and tests k=−7,…,7 as selected exact
instances of the all-k argument.

This group embeds in the actual inherited full G=F570×Z³ by
(a,e,c)↦(x₁,x₂,a_torus); injectivity follows from the free-product factor
and independent central torus factor. Thus there is an actual nonabelian
clique-tree group/loop connection to the poly universal group, not only
an abelian endpoint telescope. This does not identify the original
Work2 marked chain receiver with the source circuit group, does not
supply every full native circuit relift, and does not turn Tietze
eliminations into fixed-generator Andrews–Curtis moves. The source's
imported Dicks–Leary inverse proof remains source-scoped.

## 14. Changed native nonuniform radius families and a smallest stopped tag step

On the ACTUAL324-cell native cochain receiver define
r(f)=inf_{h,J}||f+δh+J||∞, where h is real and J is integral in the
same marked receiver. For every f,f' and every fixed correction δh+J,
||f'+δh+J||∞≤||f+δh+J||∞+||f'−f||∞. Taking the infimum and swapping
f,f' proves |r(f')−r(f)|≤||f'−f||∞. The function is also invariant
under addition of any allowed correction. No minimizer is required for
this Lipschitz theorem. Apply it to the three previously completed
literal dense84 optima r₀, changing ONE actual three-cell coefficient
by1/100. The checker exports the three changed inputs, the unchanged
literal correction g−f, and exact bounds r₀−1/100≤r(f')≤r₀+1/100,
plus their actual changed upper witnesses. These are new nonuniform
families in the original receiver; no arbitrary phase-torus optimizer,
sharp new optimum or efficient complete classification is claimed.

For the source stopped-tag compiler, use alphabet size7, deletion2,
productions P(0)=01 and P(i)=i for i=1,…,6. The smallest valid marked
word00 encodes s=49; its front digit is0 and its length is2. Build the
full rational interpolation polynomial L(i)=c₇(P(i)) in Horner form,
so evaluation at digit0 makes no reciprocal-of-digit call. The exact
step is floor(49/49)+7^0(L(0)−1)=1+55=56=c₇(01).
The compiler transport base is N=s=49>1. Outer bases are positive and
unequal1, no denominator is zero, and the floor's sole complex branch
uses the declared principal Log(−1)=iπ. The checker retains marker
length, all interpolation coefficients, and the exact selected state.
This is one new source-scoped stopped transition and domain audit,
not a universal machine, numerical stability result, or a map across
all floor seams of the actual376/native recorder. The source explicitly
stops evaluation after the first below-threshold crossing.
"""
(b/'advisory-proof-v2.md').write_text(s)
