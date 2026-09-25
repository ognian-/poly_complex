# Theory260: three native receivers and graph-map naturality

Baseline: `b1482742c050345b808b917e468e8c1e28f91646` (Theory259 closure).
The inherited graph mechanism is the integral forest contraction in
`apoly/theory259_receivers.py`, not field rank reduction. The Q matrix and
strict input primitives are reused read-only from
`apoly/theory258_constructors.py`. This note and its executable receipts are
receiver-local evidence, with `automatic_promotions = 0`; atlas/grammar
adjudication belongs to the campaign integrator.

## 1. Filtered maps really descend to associated graded maps

Input consists of finite-dimensional Q-spaces V,W, an actual matrix f:V→W,
and independent bases for finite increasing exhaustive filtrations
F_i V,F_i W at the same strictly increasing integer indices. The convention
is F_i=0 below the first supplied index and constant between displayed
indices. Repeated subspaces and zero graded pieces are allowed. Nothing
here asserts completeness of an infinite filtration or convergence of a
spectral sequence.

Extend the previous adapted basis by vectors from each supplied basis. If
S_i=[S_<i,S_new] and T_i=[T_<i,T_new], these are independent bases of the
current filtration spaces. Complete T_i to a basis of W. The bottom rows
A_i of the inverse completed basis annihilate exactly F_i W. Therefore

    f(F_i V) ⊆ F_i W  iff  A_i f S_i = 0.

A failed matrix entry provides the actual vector S_i e_j, its image, an
annihilating functional a, and a(f(S_i e_j))≠0. This is a factorization
obstruction, not a failure to find convenient coordinates.

When every guard holds, expand f S_new uniquely in T_i:

    f S_new = T_<i L_i + T_new G_i.

The output G_i is gr_i(f). The receipt includes all four basis matrices,
both quotient projections on the displayed filtration spaces, the matrix
L_i of lower-filtration terms, and G_i. Thus it exhibits representatives
and the discarded terms rather than only dimensions. The ambient extensions
of quotient projections are auxiliary and their values outside F_i are not
claimed to be quotient maps. Independence from representatives follows
because adding a vector of F_<i V changes its image by a vector of F_<i W.
This also proves the induced map is canonical although coordinates are not.

For composable filtered maps f,g using the same middle filtered space,
g(f(v)+F_<i W)=gf(v)+F_<i U. Consequently
gr_i(gf)=gr_i(g)gr_i(f), and identity maps remain identities. The executable
composition operation verifies this equality exactly for supplied matrices.
Its strict middle-object equality guard is conservative: differently based
presentations of isomorphic filtered spaces require a supplied change of
coordinates, not silent identification.

The receiver rejects dependent/decreasing/nonexhaustive filtrations,
unsynchronized index sets, floats, booleans and wrong coefficients. A map
which is genuinely not filtered returns an obstruction, not malformed-input
rejection. Current pilot bounds are dimension and level count at most 64.

## 2. A supplied simple polynomial root has a unique finite formal jet

Let F∈Q[x,y] be the supplied polynomial, let F(x0,y0)=0 with x0,y0∈Q,
and suppose a=∂F/∂y(x0,y0)≠0. For every N≥0 there is a unique jet

    y(t)=y0+c1 t+⋯+cN t^N ∈ Q[t]/(t^(N+1))

such that F(x0+t,y(t))=0 in that quotient. The API bounds N≤32 for its
finite pilot; the proof is independent of this bound.

Assume c1,…,c_(k−1) have been chosen. Set the prospective c_k to zero
and let r_k be the coefficient of t^k in the residual. Adding c t^k
changes that coefficient by exactly a c: every other contribution to the
linearized difference has an additional factor of t, and terms containing
two copies of c t^k have order at least k+1 for k≥1. Therefore

    c_k = −r_k/a.

It is rational and is the only possible choice. Induction proves existence
and uniqueness. The executable computes r_k by exact truncated polynomial
evaluation, records a,r_k,c_k, and replays the vanishing residual through
each degree. Both F=0 at the basepoint and a≠0 are checked even at N=0.

This is a finite formal assertion. No analytic convergence radius, global
single-valued branch, numerical stability or chosen root-finding procedure
is asserted. F=y²−x at (0,0) and F=y²−x² at (0,0) both reject the simple-root
interface, for different mathematical reasons; rejection does not assert
that no other local receiver can treat either polynomial. The two roots
(0,1),(0,−1) of y²−1−x legitimately give different unique local jets.

For a supplied φ(u) with zero constant term, formal substitution y(φ(u))
is well-defined modulo u^(N+1): omitted t^(N+1) terms remain invisible.
The reparameterization operation returns this composition exactly. A
nonzero constant term is rejected because truncated input would then lose
necessary information. Invertibility of φ is not needed or claimed.
Polynomial pilot bounds are at most 256 supplied monomials and degree at
most 64 in each variable; duplicate monomials are interpreted additively.

## 3. Multiplicative graph descent is not additive descent

Let G be a finite oriented graph, allowing loops, parallel edges and isolated
vertices. Labels λ_e belong to Q*, including negative rational values but
excluding zero. Because the graph has no 2-cells, every such assignment is
an ordinary multiplicative 1-cocycle. It is a coboundary exactly when there
are nonzero vertex labels g_v with

    λ_(u→v) = g_v / g_u.

Choose the same deterministic rooted spanning forest as Theory259. Set
g=1 at every root and propagate along each tree edge, multiplying by λ
when traversing its orientation and by λ^(−1) against it. This yields the
unique root-normalized potential fitting the forest. For every edge put

    ρ_e = λ_e g_tail(e) / g_head(e).

All tree ρ_e are one. Each chord ρ_e is the product around its oriented
fundamental cycle. Hence the following are equivalent:

1. The labels are a coboundary.
2. Every chord ρ_e is one.
3. Every oriented cycle product is one.

The implication 1→3 telescopes, 3→2 is immediate, and 2→1 follows from
the constructed forest potential. The receipt stores the signed integer
exponent vector of every fundamental cycle, so an obstruction is an actual
finite multiplicative identity failure. On success all potentials are
g_v c_component(v), with an arbitrary nonzero constant per component.
Indeed the ratio of any two potentials has ratio one on every edge and is
therefore componentwise constant.

More generally, the normalization defines the explicit group quotient
H¹(G;Q*)≅(Q*)^(e−v+c), for the chosen forest. Surjectivity comes from labels
equal to one on tree edges and arbitrary on chords. The preceding argument
identifies its kernel with vertex coboundaries. Cycle coordinates multiply
under pointwise product of edge labels; the product receiver checks this
identity even when neither factor is individually a coboundary. This is
ordinary untwisted graph cohomology, not a higher Čech descent theorem or
a claim about arbitrary local systems.

The triangle labels 2,3,6 on edges 0→1,1→2,0→2 descend, whereas 2,3,5 do
not: their cycle product is 5/6 despite the latter's additive relation
2+3=5. Reverse orientation uses inversion, not negation. No logarithm is
introduced; negative labels cause no domain issue. Zero labels, additive
coefficient tags and inexact numbers reject. Pilot limits are 128 vertices
and 512 edges.

## 4. Integral graph-map transfer and the precise naturality boundary

For each finite oriented graph choose the integral cochain contraction

    (C,d) ⇄ (H,0),  p i=1,  1−i p = d s+s d.

This is the Theory259 forest contraction: H has one free generator per
component in degree zero and per chord in degree one; s:C¹→C⁰ uses signed
tree-path sums. Its integer entries make every displayed identity valid
after replacing Z by any abelian group. The same holds for integral matrices
between these complexes; arbitrary chain-level coefficient mixing is not
identified with a single coefficient-group homomorphism.

Given an **actual supplied** integral cochain map F:C_A→C_B, first check
d_B F⁰=F¹ d_A. Its transferred map is

    Fbar = p_B F i_A.

The output includes Fbar in both degrees, the two forest contractions and
all original matrices. It also supplies the homotopy

    K = s_B F¹ + i_B⁰ p_B⁰ F⁰ s_A : C_A¹→C_B⁰,
    F⁰−i_B⁰ Fbar⁰ p_A⁰ = K d_A,
    F¹−i_B¹ Fbar¹ p_A¹ = d_B K.

For completeness, write the general expression as
K=s_B F+i_B p_B F s_A. Expanding d_B K+K d_A and using p_B d_B=0,
d_A i_A=0 and d_B F=F d_A gives

    (1−i_B p_B)F + i_B p_B F(1−i_A p_A)
      = F−i_B p_B F i_A p_A.

For G:C_B→C_D, transfer composes **strictly**:

    (GF)bar − Gbar Fbar
      = p_D G (1−i_B p_B) F i_A
      = p_D G (d_B s_B+s_B d_B) F i_A = 0.

The first term vanishes because p_D d_D=0; the second because
d_B F i_A=F d_A i_A=0. Thus chosen cohomology-coordinate maps form a
functor even though the chosen sections, projections and homotopies need
not form natural transformations. Confusing these two assertions would
erase the inherited tower obstruction.

Transposing all matrices gives actual graph **chain** maps in the opposite
direction: Fᵗ:C_*(B)→C_*(A), with boundary dᵗ, transferred map Fbarᵗ and
homotopy Kᵗ. This direction reversal is explicit in the API. A directed
graph morphism induces the familiar covariant cellular chain map and
contravariant cochain pullback; no graph morphism is inferred from arbitrary
input matrices.

### Strictly compatible graph-changing towers

The receiver computes every defect in

    F i_A = i_B Fbar,    p_B F = Fbar p_A,    s_B F = F s_A.

If these identities hold at every bonding map in a tower, the contractions
are a genuine strong deformation retraction of diagrams. This is sufficient
for graph-changing towers, with possibly varying component and cycle ranks.
It is not asserted necessary for every possible comparison theorem.
Restriction from a triangle plus an isolated vertex to the triangle is a
nontrivial graph-changing compatible example, checked in the test suite.

Taking ordinary inverse limits preserves these explicit identities, giving
H^q(lim C_n)≅lim H^q(C_n), without a Mittag-Leffler condition. For the
countable abelian-group Roos model used in Theory259, the same compatibility
commutes s with Δ. On its signed totalization the homotopy is (s,−s), so

    Rlim C_n ≃ Rlim H_n⁰ ⊕ (Rlim H_n¹)[−1],
    H⁰ = lim H_n⁰,
    H¹ = lim¹ H_n⁰ ⊕ lim H_n¹,
    H² = lim¹ H_n¹.

These are algebraic countable-tower statements with an explicitly compatible
contraction, not a new exactness claim for limits or a solid/condensed
realization. A finite compatible prefix does not certify an infinite tower;
the all-bonding-map hypothesis needs an actual mathematical argument.
If the computed defects are nonzero, the transferred maps still compose,
but no tower SDR or ordinary-limit comparison follows from this construction.
The Theory259 interval-plus-loop bonding example remains a sharp hostile.

### No universally graph-equivariant integral splitting exists

The obstruction is stronger than failure of one greedy forest algorithm.
For an interval, any automorphism-invariant projection Z²→Z must have the
form p(a,b)=k(a+b). The degree-zero inclusion of constants is i(z)=(z,z).
The retraction identity pi=1 would force 2k=1, impossible over Z. Thus no
integral choice of splitting can be natural under every graph automorphism,
even on trees. This also rules out a splitting natural simultaneously in
all abelian coefficients and all graph symmetries.

For the oriented triangle, cyclic rotation acts transitively on its three
edges, so there is no rotation-invariant spanning forest (a forest contains
two edges). Its H¹ quotient is the sum Z³→Z; an invariant section would
send 1 to (k,k,k), forcing 3k=1. The executable rotation example has identity
transferred maps on H⁰ and H¹ but nonzero strict compatibility defects;
its third iterate is identity and is compatible. Rational averaging may
alter such symmetry obstructions after changing coefficients, but does not
repair the integral coefficient-natural claim.

## Validation and authority

`apoly/test_theory260_receivers.py` contains 19 tests, including 35
conjugated filtered-composition instances, 27 general simple-root polynomial
instances with independent convolution replay, 45 signed-rational graph
coboundaries, and 25 cochain maps obtained by independent homotopy
perturbations. Other tests cover nonzero basepoints, two distinct local
branches, zero dimensions, isolated components, loops, parallel edges,
explicit annihilator defects, coefficient/domain errors, orientation and
strict naturality failure. These families are one mathematical family per
mechanism, not independent statistical evidence.

The generic proofs above are manual receiver-local mathematical arguments.
The Python postconditions and receipts are exact finite computational
evidence; neither is Lean kernel verification. They do not claim analytic
branch reconstruction, spectral-sequence convergence, higher multiplicative
descent, a canonically equivariant forest, arbitrary tower naturality, or
discharge of any standing benchmark hard gate. The separate A2 admissible-cut
chain comparison is owned by the main campaign agent and is not inferred
from these three unrelated native receivers.
