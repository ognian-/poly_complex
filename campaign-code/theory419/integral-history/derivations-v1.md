# Theory419 integral, Work2 and history advisory derivations

All results below are proposed receiver-local additions. Root alone adjudicates them.
The baseline and complete32-test partition are frozen in the419 opening portfolio.
Existing completed418 inputs are used where a new proof needs them; they are not
counted again. No original compound commitment or broad benchmark is closed.

## Work2: next chamber and a genuine Riemann receiver

`work2_next_primal_v1.py` starts from the actual418 optimizer, adds the
16-negative active constraint, and solves the full equality-multiplier KKT
polyhedron over QQ. Its interval starts at0.3868078041458409 and ends at
0.39787524312563943. The saved rational endpoints, all324 affine coordinates,
all81 radius supports and all80 positive secondary gaps are the certificate.
Every support has the original weighted dual norm at most one. Equality of the
old/new primal at the entering wall is checked. The next genuine event is
29-negative;111-positive remains identically saturated. Beyond the new endpoint
the displayed old primal violates a box constraint. This is a new chamber,
not the full84parameter fan or a geometric marking.

Let G be the actual positive rational compact current Gram from417 and J the
retained product principal alternating form on the four seam coordinates.
The418 unequal symplectic eigenvalues obstruct G=cJI for a complex structure I.
A different construction remains available, with its changed metric explicit.
Set A=G^{-1}J and B=-A². A is G-skew adjoint, so B is positive and G-self-adjoint.
With s=tr(B)/2 and p=det(A), the four-dimensional paired spectrum gives
B²-sB+pI=0. Thus its positive square root is exactly

`S=(B+sqrt(p)I)/sqrt(s+2sqrt(p))`.

Define I=-AS^{-1} and H=GS. Then I²=-I4, IᵀJI=J, and JI=H is symmetric
positive. After reordering the basis as(a1,a2,b1,b2), write I in blocks and
put Ω=(iI2-Iaa)Iba^{-1}. Exact real/algebraic arithmetic checks Ωᵀ=Ω and
Im Ω positive definite. These are the Riemann bilinear relations on the actual
retained integral lattice: C²/(Z²+ΩZ²) is a principally polarized abelian
surface. This is a newly constructed complex receiver; H differs from G, and
neither the original unspecified elliptic factor nor its full cochain/de Rham
map has been identified. A second changed positive metric is checked, and a
negative metric rejects. Algebraic numbers are retained by minimal polynomials
and isolating algebraic embeddings during computation; displayed decimals are
not the proof.

## Central quotients of the coupled Chern bundle

The actual417 skew matrices K1,K2,K3 satisfy the quaternion relations and
have wedge Gram2I3 in the retained orientation. For primitive v∈Z³, put
K_v=Σv_iK_i and N=Σv_i². Then K_v²=-NI4. The exact complex structure
I_v=-K_v/sqrt(N) has K_vI_v=sqrt(N)I4 positive. Its integral alternating
Smith form has entries(1,1,N,N): the resulting marked abelian surface has
polarization type(1,N). Cases v=(1,0,0),(1,1,1),(1,2,2),(2,-1,3) are checked.
In fact K_v itself is an integral complex-linear endomorphism with square-N.
Choose j so S=(e0,-K_v e0,ej,-K_v ej) is invertible. Such j exists because
the rational K_v-module has dimension two over Q(sqrt(-N)). Exact checks give
K_v S=S diag([[0,N],[-1,0]],[[0,N],[-1,0]]). Thus the actual integer
columns define a finite-index isogeny from E_(i sqrt(N))² to the constructed
surface. Its degree is |det S| and its pulled-back polarization SᵀK_vS is
saved. Every such receiver is therefore a CM elliptic-product isogeny class;
when N is a square the field is Q(i). This is a standard consequence of the
explicit endomorphism, not a novelty claim or the original geometric marking.

For this I_v, another retained Chern combination is(1,1) exactly when it is
parallel to v. More generally the positive three-dimensional Chern subspace
can meet H11 in dimension at most one: the wedge pairing on a complex surface's
real H11 has positive index one. This answers the reduced central-quotient
question constructively while preserving the obstruction for the original
three-center bundle. A chosen quotient is not choice independence, and these
compact classes do not supply the missing V/K/L or134/367 geometric maps.

## Heisenberg coherence: structural existence and explicit formula boundaries

The actual group has multiplication
(x,y,z)(u,v,w)=(x+u,y+v,z+w+xv). Its integral two-cocycle
α(g,h)=x_g z_h+binom(x_g,2)y_h and additive y give the closed degree-three
cochain T1=-α cup y. The real Heisenberg group is R³ as a manifold, and the
integer group acts freely and cocompactly by left translation. The resulting
closed three-dimensional nilmanifold is K(G,1). Consequently H^k(G,Z)=0 for
k>3, with trivial coefficients.

Suppose T1,...,T(n-1), of degrees2i+1, satisfy
δTi=Σ_{a+b=i}Ta cup Tb. The obstruction O_n=Σ_{i+j=n}Ti cup Tj is closed:
the Leibniz rule has a minus sign on each Ti, and the two sums over all
ordered triples cancel by cup associativity. For n≥2 it has degree2n+2>3,
so it is an integral coboundary. Therefore integral Tn exist at every arity.
This is a written existence proof on this bar receiver with trivial Z
coefficients. It neither proves the proposed Catalan formula at all arities
nor constructs the original cellular/bar comparison or all local systems.

For the explicit formula, the parking polynomial is evaluated by a dynamic
program: after j variables retain total binomial degree at most j, and after
the final variable extract degree n. This equals the inherited Catalan
composition sum and avoids exponential enumeration. New changed integer
checks at n=7,8,12 are bounded controls only. Independently, arities2 and3
are checked as universal polynomial identities for an arbitrary two-cocycle
and additive one-cocycle: on a simplex set α_ijk=b_jk-b_ik+b_ij and
Y_ij=y_j-y_i in algebraically independent variables, then expand the whole
simplicial differential. Every two-cocycle on a simplex has this form, so the
zero residual is universal at these two stated arities.

If all actual group coordinates are bounded by M, |α|≤A=M²+M²(M+1)/2.
For integer Y, |binom(Y,k)|≤binom(|Y|+k-1,k) (with the zero case interpreted
in the usual way). Enlarging the constrained composition set and applying
Vandermonde to the rising binomials yields

`|Tn| <= A^n binom((2n-1)M+n-1,n)`.

This is a finite coordinate-box bound, not a bounded-cohomology norm.

## Blanchet's ribbon receiver and the actual NS normalization

The read source is Blanchet, arXiv2401.04477v3, section1 equation(2),
Proposition1 and sections2–3. It uses the alternating intersection cocycle,
so its Heisenberg commutator is twice the intersection form. Its compression
statement concerns Borel–Moore configuration homology with the specified
local systems and tethers, not ordinary configuration homotopy.

For a unit symplectic pair, write source elements(k,x,y). The exact map
(k,x,y)↦(x,2y,k+xy) embeds this group in our standard integer Heisenberg,
with index2 image and preserved central generator. Keeping H1 unchanged instead
requires the subgroup k+xy even and the map(k,x,y)↦(x,y,(k+xy)/2).
The missing parity guard rejects the source central generator. Both identities
follow by expanding products, and1000 changed integer pairs are checked.

The new root NS cellular artifact gives actual anti-invariant H1 rows and an
integral intersection matrix K with K/2 unimodular. A selected actual row pair
has cover intersection2 and Prym principal half-pairing1. Blanchet's group on
that cover pair therefore has commutator4, whereas our standard Heisenberg
pair has commutator1. The exact marked adapter is
(k,x,y)↦(x,4y,k+2xy), of index4. The actual98-coordinate H1 rows, sign,
root artifact hash and500 changed product checks are saved. The half-pairing
changes the central extension; it is not an integral identification for free.
This is conditional on root's ribbon orientation/cellular review. A genuine
configuration local system and original V/K/L tethers remain to be built.

## Original Q8 classes become explicit integral two-cocycles

Let M be the actual contragredient E8(-2) module and z the original central
minus identity, acting as-I8. The418 presentation gives four independent
crossed homomorphisms f:G/<z>→M/2M. Inflate to G and lift values to0/1 integer
coordinates f~. Then

`β(g,h)=(rho(g)f~(h)-f~(gh)+f~(g))/2`

is integral because f is crossed modulo2. Since δ²=0, β is a two-cocycle,
and2β=δf~. The lift depends on the group value, not an arbitrary unreduced
word; the inherited original presentation checks establish descent.
Because f(z)=0 and f(gz)=f(g), β(z,g)=-f~(g) and β(g,z)=0. Its central LHS
edge therefore recovers f modulo2, so these are the four actual H2 classes.
The code evaluates original22 N generators, six noncentral Q8 sections and
z, including inverses, and checks1200 exact changed word triples.

Root now additionally constructs the rank120 module induced from this Q8
module to the actual quotient of order120. Shapiro transports the same H2 to
the full arithmetic preimage on that changed module. It does not extend the
original rank8 module; the order5 obstruction inside actual NS monodromy of
order144 remains. Original cellular cups, full same-rank action, degree6 and
geometric comparison are separate obligations.

## Signed strand21: actual integral homotopies and a callable filler

Source2609.19560 section on weak self-homotopies provides the recursion for
comparison maps. Its source is over a field. We transfer the construction
only after checking integral unit Smith data on our actual signed strand21.
The maps d4,d5,d6 have shapes1071×675,675×406,406×91. Smith reduction of d6
has91 unit pivots. If S=Ud6V, h5=VSᵀU satisfies h5d6=I. Put P5=I-d6h5.
The315 nonzero Smith pivots of d5 are also units. If S5=U5d5V5, its integral
partial inverse gives

`h4=P5 V5 S5^+ U5`.

Exact checks establish d6h5+h4d5=I on C5, h5h4=0, and d5h4=I on the
primitive integral kernel of d4. Thus h4 and h5 are actual reusable fillers,
not merely homology-rank receipts. Sparse integer matrices are saved.
`signed_cycle_fill_v1.py` checks exact request fields, genuine integers,
strand21, degree4/5 and the actual cycle condition before returning a primitive
and rechecking its boundary. Two changed integral cycles and six hostile
wrong-strand, type, degree, schema, length and noncycle cases are exercised.
No uniform-strand contraction, geometric cup map or native grammar admission
is inferred.

## Nonpolynomial cubic physical obstruction

For the actual density r=1+x>0 and force(0,r-1), use
u=(ψ_y/r,-ψ_r/r) and eliminate pressure by the full momentum curl.
On the branch ψ=D(t)y³+B(r,t)y+C(r,t), with no quadratic-y term, the q3
coefficient forces

`B=-6D r²log(r)+b0(t)+b2(t)r²+b3(t)r³`.

This is the full Euler-equation solution on r>0, not a finite polynomial
search. Substitution cancels q3 exactly. The q1 coefficient contains
144D²log²(r); all other terms are a polynomial in r, terms linear in log(r)
with radial powers0 or1, or r^-2. C contributes only to even y powers.
Linear independence of these real functions forces D=0, contradicting exact
cubic degree on a nonzero interval. The analytic lane separately treats the
stationary r^(3/2) branch with zero quadratic-y term. Nonzero quadratic-y
modes, actual12 endpoints and a physical clock remain open.

## Fixed quota tape machine, exact recorder and Gamma handoff

The new machine has nine nonhalting states and117 normalized instructions.
Its tape stores unary A and B quotas, separators, and the fresh source prefix.
The target of the next bit depends only on the last consumed bit and the
remaining quotas. The machine marks one quota token, scans to the next fresh
bit, writes its destination label, and returns to the quota block. Fallback
chooses the other quota when the preferred one is exhausted.

Each selection reduces the finite remaining quota by one; every scan crosses
a finite used region. Therefore both quotas are met and the machine halts
after exactly qa+qb selections. The fixed transition table is unchanged for
all tested quotas. Under an externally supplied iid fair source law, the
chronological selected prefix and the two ordered destination prefixes are in
bijection: reconstruct the target from already reconstructed history and take
the next bit from that destination. Hence the output prefixes have the exact
joint product law. This is not a physical iid producer.

The literal seven OAI376 recorder rules are used, with inverse reconstruction
at every local transition and exact checkpoint-history validation. Quotas
(1,1),(1,4),(3,2),(4,3) are exhaustively checked, together with resume and five
hostile data/checkpoint guards. The actual(12,12) run needs1914 original
instructions and3613270 recorder transitions. The first million-transition
budget ends honestly as BUDGET_EXHAUSTED; three further validated segments
complete it. Its two actual12bit outputs are handed to the analytic Gamma/GEM
interval receiver. Other V_i/X_i streams, the countably fair scheduler and the
physical source/clock retain their separate producers.

## AS3: actual dagger deck action modulo nine

The receiver remains v³-v=y⁴-y² with the original six integral second-kind
forms(1,y,v,y²,yv,y²v)dy/(3v²-1). Source2609.30236's smooth affine Hensel
construction applies because the derivative in v is-1 modulo3. Starting at
v+a, a=1 or2, solve σ(v)³-σ(v)=v³-v by Newton iteration in the weak
completion, with σ(y)=y. Uniqueness of the solution congruent to v+a implies
σ³=id. This is a dagger/formal automorphism; a characteristic-zero polynomial
translation fails by3v(v+1), and no algebraic proper deck lift is claimed.

For k≥1, the coefficient of3^k in σ(v) has v-degree at most2k. This follows
inductively from the linear term3(v+a)²δ, quadratic term3(v+a)δ² and cubic
termδ³. Since v has pole4, a pulled-back basis form at3-adic index k has pole
at most14+8k. Termwise integration in the retained residue pairing loses at
most floor(log3(14+8k)). For k≥6, k-floor(log3(14+8k))≥2, and the inequality
persists as k increases. Thus working modulo3^6 determines the residue matrix
modulo9; the Laurent cutoff180 exceeds the retained negative order and the
needed primitive coefficient window. The original cup Q is unimodular at3.

The output matrix for a=1 is

```
4 0 7 0 0 3
0 4 0 0 1 0
6 0 4 0 0 0
0 0 0 4 0 4
0 6 0 0 4 0
0 0 0 6 0 4
```

Exact checks give T³=I, T²+T+I=0, TᵀQT=Q, TF=FT and TV=VT modulo9.
Modulo3, rank(T-I)=3 and(T-I)²=0, so the Jordan blocks are2,2,2.
The independently computed translation by2 equals T². The norm identity is
claimed modulo9 only; a full Z3 trace/quotient argument is still required.

Geometry now computes original A5/J7 Cech F,V modulo81. Its actual mod3
F/V/deck-invariant Hom spaces from AS3 each have dimension3. A map X into a
trivial-deck free target satisfying XT=X modulo9 must satisfy
3X=X(I+T+T²)=0, hence X≡0 modulo3. Thus no nonzero mod3 candidate lifts in
that receiver. A nontrivial target deck action or different genuine quotient
map changes the question. The original Hermitian, Witt differential, PD,
Nygaard and solid maps are not supplied by matching ranks or scalar returns.

## Actual infinite cyclic memory and remaining cross-lane interfaces

For the actual boundary generator U=rho(g), the inherited identity
P U^n P=G^n for n≥0 determines the orbit Gram kernel of symbols e_(n,i):
K(n,m)=G^(m-n) for m≥n and its adjoint otherwise. Quotient finite sums by the
nullspace and complete. The shift n↦n+1 is unitary and the map
 e_(n,i)↦U^n e_i is an isometry onto the actual cyclic subspace. Exact Gram
windows N=1,2,3,5 have dimensions13,19,25,37 after quotient. The general
7+6N formula is not promoted from these checks. Inverse-word examples show
why compressing after every letter loses rank3 information.

A shear is not determined by this cyclic Gram data: its cross kernel
<U^n e_i,rho(h)U^m e_j> is a precise missing producer. The original ordered
rank3 lattice building coefficients also remain unidentified. Analytic's
648endpoint trace completion and head/tail clock obstruction are consumed on
their exact changed receivers. The W3 ordinary Witt kernel and coefficient
F/V/R twists are likewise distinct from AS3 and the original A5/J7 Cech
objects. These joins earn no duplicate mathematical or source effort credit.
