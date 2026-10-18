# Theory432 integral/history derivations

All statements are advisory receiver-local mathematics. The canonical opening
was installed before these probes. Completed local operands are inputs, with no
replay credit. The original 95-object, singular V/tethers, arithmetic attaching
maps, full building/373/PF/core/reference maps, physical unread-source clock and
global Postnikov predicates are not replaced by the constructions below.

## Global Gysin algebra and the original cochains

Blow up the actual compact CM3 abelian surface at its 81 marked deleted points.
Its exceptional divisors are disjoint projective lines. Morgan's rational Gysin
model has underlying compact cohomology together with H*(E_i)[-1](-1).
Write x0,...,x3 for an oriented compact exterior basis, omega for their product,
e_i for the exceptional classes and u_i,v_i for the shifted divisor classes.
The nonzero exceptional operations are

    d u_i=e_i, d v_i=omega, e_i e_j=-delta_ij omega,
    u_i e_j=-delta_ij v_i.

Positive compact classes annihilate exceptional classes. These formulas include
all signs; for example d(u_i e_i)=-omega=e_i squared. The displayed algebra is
graded commutative, associative and satisfies Leibniz. Its chain dimensions are
(1,85,87,85,1), differential ranks (0,81,0,1), and Betti numbers (1,4,6,84,0).
The 80 classes v_i-v_0 supply the weight-four residue kernel. Morgan1978
Corollary9.7/Theorem10.1 supplies a noncanonical rational minimal-model
comparison for this actual compactification. The 1986 correction changes the
nonabelian Hodge filtration to one defined up to inner automorphism; it does
not remove the rational Gysin statement. No integral geometric E-infinity
model follows merely from writing these structure constants over Z.

The comparison in gysin_model_v2.py is a literal chain map to the original
324-coordinate cubical complex, not a dimension comparison. Reverse the first
compact generator to match the complex orientation. Send a compact k-form to
its constant cubical form with coefficient (-1 if x0 occurs else 1)/3^k;
send u_i,e_i,v_0 to zero and v_i to -Beta_i, where Beta_i is the existing actual
Hodge residue cochain. The minus sign converts original real boundary
orientation to exceptional complex residue orientation. Every differential
square commutes. Pairing the actual H3 representatives with the original
84 cycles gives an explicit determinant-minus-one matrix. The lower-degree
compact periods are signed identity matrices. This proves a rational chain
quasi-isomorphism with the stated marking. Its strict multiplicativity fails:
u_1 e_1=-v_1 while both individual images vanish.

There is an explicit arity-two repair. Let p_s=id-dh_s-h_sd with h_s(e_i)=u_i,
h_s(omega)=v_0. Let h_t be the transpose of the original integral cubical
contraction and p_t=id-dh_t-h_td. For D=mu_t(F tensor F)-F mu_s set

    H=h_s tensor id + p_s tensor h_s,
    K=h_t D + p_t D H.

The second tensor summand carries its Koszul sign. Since dH+Hd=id-p_s tensor p_s
and D is a chain map, the Hom differential of K is D-p_tD(p_s tensor p_s).
The last term vanishes: the compact exterior/residue ring is preserved on
cohomology. Thus delta_Hom K=D universally. The finite checks test this
identity on changed inputs, including degree four source inputs and the
nonzero exceptional correction K(e_1,e_1). Omitting K fails.

The separate integral comparison replaces constant compact forms by integral
seam forms (coordinate2 on every participating circle) and each Beta_i by
the actual integral top_dual boundary class. These representatives, both
contractions and the formula for K are integral. The full marked H3 matrix is
unimodular and remains invertible modulo81. This is an actual integral chain
and A2 comparison. It changes the Hodge section: the difference of the two
H3 matrices is nonzero with denominator3. Hence it is not chain homotopic to
the fixed rational Hodge map. A new integral marking does not remove the old
integral Hodge splitting obstruction. Filtered logarithmic Cech gluing and
all higher coherences for this new two-DGA comparison remain outstanding.
Modulo81 invertibility is not a torsion linking form or a global cup-i/P3 map.

## Work2 first wall and successor primary branch

Use the unchanged original 85-period,324-coordinate matrix A and the weights
w_i=1+(i mod3)/5. Set u_i=z_i/w_i. Every sector n has B u=p(s)-n, where
B=A diag(w). For a dual y with sum_i w_i |(A^T y)_i|<=1, the radius is at least
y dot(p(s)-n). Complete coordinate bounds enumerate 576 possible sectors on
[.59,.60]. Exact dual lower bounds exclude every nonold sector from strictly
beating the old radius 5s/49 up to s*. A feasible crossing primal and a norm-one
dual meeting it determine the exact rational s*, approximately .5920422814035152.
The old KKT inequalities remain valid through s*. Every other sector has a
strictly larger unconstrained least-squares lower bound than the old secondary
energy on [.59,s*]; each quadratic minimum is checked at its endpoints and
interior vertex. Thus the old lexicographic winner persists at the wall.

The crossing sector equals the inherited .60 hostile sector. Its dual radius
is the constant r*=.060412477694236244. Affinely interpolate its exact wall and
.60 primals. All period equations are affine identities and every bound holds
at both endpoints, hence throughout. This branch has radius r*, strictly below
5s/49 whenever s>s*. The successor receipt separately records whether all
576 sector lower bounds certify global primary optimality. It does not infer
secondary optimality from this arbitrary feasible interpolated primal. The
postwall secondary optimizer and further fan remain distinct residuals.

An additional bounded point calculation supplies the global secondary winner
at s=3/5. First exclude sectors whose exact primary dual gap is positive.
For the remainder, compute the unconstrained least-squares lower bound
b^T(BB^T)^(-1)b. Ordered by that bound, only one sector needs a constrained
quadratic solve: its last four integers are(0,0,0,0). A floating proposal is
reconstructed exactly from its active bounds and an exact rational KKT
feasibility certificate. The exact energy is approximately .12430040624691052.
All other sectors have strictly larger certified energy lower bounds or
primary radius. The actual85 equations are checked. This proves the global
lexicographic winner at this point; it does not yet give the entire postwall
secondary branch.

## Minimal coefficients for the history A-infinity map

The inherited all-arity map uses only the fixed f1, homotopy h, integer cup
operations, signs and tree sums. If D clears f1 and h, induction in arity shows
that f_n has denominator dividing D^n; every good-prime reduction remains
homotopic to identity and hence a quasi-isomorphism. The changed cases have
D=2899927800 and5866317210600. Explicit f1 entries witness every required prime,
so the smallest localization admitting this fixed f1 is exactly Z with those
primes inverted. Higher Taylor components cannot change an arity-one
integrality obstruction. New arities6,7,8 check the identities and reductions.

The literal degree-zero F0 is row stochastic and nonnegative, with at least
one mixed row. Every row has Euclidean norm at most1 and a mixed row has norm
strictly less than1. Hadamard gives |det F0|<1 (the exact determinant is also
recorded). If F0 preserved any nondegenerate bilinear form G on degree zero,
det(F0)^2 det(G)=det(G), a contradiction. Thus its fixed f1 has no such metric
compatibility. This is not a theorem against all cyclic pairings, which can
couple other degrees, or against choosing a different chain map.

## Rounding carries in the actual signed strand

For R(a)=floor(a+1/2), define C(a,b)=R(a+b)-R(a)-R(b), coordinatewise. C is
integer valued with norm at most1 and obeys
C(a,b)+C(a+b,c)=C(b,c)+C(a,b+c) by cancellation. On the actual signed strand25,
the integral correction T(f0+delta a)=f0+delta R(a) therefore has additive
defect delta C, with an explicit integral filler and exact triple coherence.
The changed examples have nonzero defects; ignoring the carry is hostile.
An additive R:Q->Z extending identity on Z cannot exist, since
1=R(1)=n R(1/n) for every n. This construction does not give a uniform
module-linear PBW resolution, diagonal, or an arithmetic four-cell.

## Curved transport on the projective fibre

For the actual rank-eight matrices D_i use the Cayley increment
C(v)=(I-M(v)/2)^(-1)(I+M(v)/2). On its explicit invertibility domain,
C(-v)C(v)=I and C(Qv)=L_Q C(v)L_Q^(-1) for all eight actual Q8 lifts.
Changed triangles and loops act nontrivially on an explicit projective vector;
curvature is retained. The increment(2,2,0,0) violates invertibility and is rejected.

Use RP7, represented by infinity-norm-one vectors modulo sign, with
d([x],[y])=min(||x-y||inf,||x+y||inf). This is a compact complete metric space
of diameter at most2. Normalizing Ax gives Lipschitz bound
2||A||inf||A^(-1)||inf. Likewise projective images of A and B differ uniformly
by at most min(2,2||A-B||inf||B^(-1)||inf). This repairs the infinite supremum
distance on the entire linear fibre only after quotienting out radial data.
Smooth mixed derivatives give the local triangular O(|v||w|) estimate on a
fixed small compact invertibility domain. All remaining groupoid-sewing
profiles and time controls must be checked before invoking that full theorem;
the receipt explicitly does not do so. The actual curvature commutator has
nonzero real eigenvalues. It cannot be skew-adjoint for a positive definite G,
so no positive parallel metric exists even locally for this connection.

## Arithmetic recorder and the physical-clock boundary

The analytic peer supplies a deterministic exact rational register interpreter
for integer-shape Gamma prefix inversion and the Beta ratio. The new source376
adapter records every arithmetic interpreter transition, preserving both opaque
original law registers, read-only prefixes and unread-tail start. Three changed
requests cover two successful shape pairs and a short-prefix REFINE; repeated
stream IDs reject. These are not executions of the original DPP law merely
because its register is carried unchanged.

For head0, initial frontier2 and d=0, source376's seven rule blocks have lengths
(1,1,g-1,1,1,g,1), hence cost2n+8 for the nth arithmetic transition. Summing N
steps gives N squared+7N. Recorded before/after states and inverses are checked.
The scan lengths are counted algebraically; individual seven-rule tape
microinstructions are not enumerated. The complete macrohistory is explicitly
reversed, checking every restored arithmetic preimage.
This count is independent of the host cost of rational integer arithmetic.
The seven-rule reversibility argument works on arbitrary alphabets, whereas
the finite-alphabet native realization theorem requires finiteness. Our exact
rational registers do not satisfy that extra hypothesis. No native port or
physical time realization is claimed.

A nonhalting full-history checkpoint carries an integer n incremented at
every macrostep. An invariant countably additive probability on those full
states would push forward to an invariant probability under n->n+1, which is
impossible. Stationary observed marginals, halted absorbing states, infinite
measures and quotients forgetting history are not excluded. Variable recorder
latency and this full-state obstruction must be respected by a physical clock.

## Actual central cover and integral Prym lattice

Root's literal functions identify sigma:h_old->-h_old=g_j squared=phi squared
on the compact connected genus49 curve. The admitted top Q8 cover is unramified,
so sigma is free and its quotient has genus25. A connected unramified double
cover is classified by a nonzero H1(base,F2) character. Choose an adapted
symplectic basis carrying that character on the first handle; cutting and
cross-gluing two sheets gives one invariant handle and24 exchanged handle pairs.
This realizes H1 as Z squared plus Z[C2]^48, not just a rational character.
The script writes the98 by98 deck and intersection matrices in that adapted
geometric basis. Sums and differences of exchanged handles give primitive
invariant and anti-invariant lattices of ranks50 and48, orthogonal with
pairings J1 plus2J24 and2J24. Their direct-sum index is2^48 and the rational
anti-projector has denominator2. Hence the actual24-dimensional central Prym
has induced polarization type(2,...,2); its canonical principal polarization
is half this restriction, not the inherited restriction itself. This executes
the monodromy/polarization distinction in source2609.17703 on an actual cover.
The adapter from this adapted basis to the original98 ribbon cycles, full Q8
matrices and any old rank-four period/polarized inclusion remain missing.

## Stronger changed-guard obstructions

For the fixed mixed CM15 compact carrier, every deleted maximal totally real
torus is Zariski dense by the inherited tangent calculation and analytic
identity theorem. A dominant finite-type algebraic morphism (also a rational
map on its domain) has dense constructible image containing an algebraic open.
That image must meet a deleted torus. It cannot lie entirely in the old doubled
complement. Lower-dimensional cycles and different deletions remain possible.
The original topology, including H3rank216 versus finite-point replacement56,
is preserved; no finite-point model substitutes for the actual deleted tori.

The determinant-zero subgroup of actual Gamma still contains h=I+E12, with
h^n=I+nE12 of infinite order and fixing e3. Its action on Gamma times373 is free.
No invariant probability exists on this countable set: each infinite h-orbit
would assign equal mass to all its points, whether that mass is zero or
positive. Thus removing the determinant character does not repair the
fixed-e3 kernel obstruction. Almost-everywhere maps excluding e3, nonfree
actions and other stabilizers are left open.
