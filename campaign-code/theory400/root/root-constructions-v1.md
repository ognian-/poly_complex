# Theory400: initialized memory, positive refinement and changed geometric receivers

These are receiver-local derivations, pending independent skeptical review and
root atlas admission. No native composition, formal Lean proof or whole-parent
closure follows from the computations. The prospective questions precede the
current search and source selection. The actual inputs and exact computations
are pinned by the adjacent receipts.

## Two initialized eliminations and their integral cost

On the literal 81-vertex Work2 matrix L=B^t R B, let E0<=E1 be nested
partition-constant orthogonal projections. Choose integral columns J0 for the
coarse indicators, U1 for range(E1) intersect ker(E0), and U2 for ker(E1).
The implemented bases clear rational denominators and divide each column by
its gcd. S=[J0,U1,U2] is rationally invertible. Its Gram G=S^t S is block
diagonal; individual blocks need not be diagonal. W=G^-1 S^t=S^-1 and
T=W L S satisfy G T=T^t G. This weighted identity is retained, not replaced
by Euclidean selfadjointness.

For the initialized equation x'=-Lx, its Laplace transform satisfies
(zI+T)u=W x(0). Eliminate the U2 block of this exact system, including the
right side. Then eliminate U1. The resulting matrix and right side equal
the direct elimination of U1+U2: both follow by solving the same invertible
positive-z block system. This proves associativity for all real z>0, with
analytic extension wherever the indicated inverses exist. It also proves
equality of the causal finite-dimensional initialized response by uniqueness
of its Laplace transform. It does not say that the intermediate response is
Markov or that a static Schur complement replaces its frequency dependence.

The source2609.21271 block-inverse identity includes the companion right-hand
side; we apply precisely that identity twice. Its portfolio optimization
claims are not used. The first-order lumpability source1212.4375 distinguishes
arbitrary-initial-state and stationary assertions. No stochastic minimality
or higher Markov-order conclusion is made here.

Three changed actual nested partitions, each at two z values, give exact
operator, right-side and full81-solution equalities. Deleting either fine or
middle initial terms fails in every tested case. Pair→triple has retained
hidden Gram diag(6,2), nested lattice index6 and direct coarse/detail index3.
Two such nests have indices36 and9. Triple→five has indices15 and5 and a
nondiagonal retained Gram. In all three the nested lattice is contained in the
direct lattice, with extra indices2,4,3 and inverse transition denominators
2,2,3. Thus rational associativity does not erase the chosen integral lattice.
These are indices of the stated integer splittings, not an impossibility
result for all integral coordinates.

The separate strict checker accepts only literal graph partitions with total
hidden dimension<=6 and positive integer resolvents1..9. It rejects nonnested,
overlapping, singular, boolean, extra-field and budget-breaking requests as
applicable. It proves only its exact finite checked instance.

## A minimal positive repair of full conditioning

Let K be the orthogonal projection onto functions constant on each block of a
partition. Select at most one site from each selected block, so the source
Gram is invertible. The reduced Palm projection Kc kills every selected
block; the full conditional projection Kfull=Kc+I_selected instead retains
the selected coordinate. These are different operators.

The orthogonal join of range(K) and range(Kfull) is explicit: split each
selected nonsingleton block into its selected singleton and the remaining
sites. Leave other blocks alone. On such a block, the sum of the two ranges
is exactly span(1_block,e_selected); its orthogonal projection averages the
remaining sites and fixes the singleton. Hence the join E is nonnegative,
fixes1, retains K and Kfull and has rank rank(K)+q, where q is the number of
selected nonsingleton blocks. Any orthogonal projection retaining both ranges
must contain their sum, so this E is minimal in the projection order. This
is an independently derived changed-receiver construction from the source
conditional-DPP formula, not an unchanged conditional kernel.

On the actual connected B, Kfull 1 is nonconstant whenever q>0: every chosen
nonsingleton block contains values1 and0. Thus B Kfull 1!=0 and no F can
satisfy F B=B Kfull. The repaired E removes that constant-kernel obstruction,
but changed examples still have [E,L]!=0. If an R-selfadjoint chain partner F
existed, B^t R F B=L E would be symmetric, forcing [L,E]=0. Thus positivity
and constant preservation do not suffice for metric-orthogonal transport.
The rational nonorthogonal lift from the preceding campaign remains eligible.

The four changed examples have rank costs1,2,2,0 and metric commutator ranks
4,2,6,4. Retaining I-E reconstructs every original boundary column exactly;
projection alone loses detail. The four separate ambient mark coordinates
must also be retained. No all85mark or cup equivalence of the projection
alone is claimed. The original source's differential-pair and gasket volume
questions remain distinct from this literal Work2 partition adapter.

## A natural boundary for the actual irregular block zeta function

Keep the actual AF block spectrum, not the fine geometric spectrum. Write
A=23/15, delta=6/5, D=419004, and N_j for the cumulative padding lengths of
successive odd primes, with N0=0. The positive spectrum is base multiplicity
314568 at4 and

    mu_j=A 6^N_j-delta,
    d_j=D(36^N_j-36^N_(j-1)).

Every padding length tends to infinity, since it is the least integer l with
6^l>=p(p²-1) and p tends to infinity. Therefore N_j/j→infinity. The same
argument holds after grouping any fixed positive number of consecutive blocks.

For Re(s)>2 set q=6^(2-s), a_j=1-36^(-(N_j-N_(j-1))), and
F(q)=sum_j a_j q^N_j. This power series has radius1: a_j→1 and its nonzero
exponents tend to infinity. Its support has density zero because N_j/j→∞.
The gap theorem stated and proved in Puchta2002, Theorem2 (and its Fabry
specialization on p307), therefore makes every point of |q|=1 singular.
The primary PDF and retrieval digest are frozen under source-cache.

The actual zeta decomposes as

    zeta(s)=314568*4^(-s)+D A^(-s) F(6^(2-s))+R(s),

where R is the sum of the difference between each shifted and unshifted
term. On a compact subset of Re(s)>1, put x_j=(delta/A)6^(-N_j). Since
x_j<= (18/23)/36<1, the analytic function (1-x)^(-s)-1 is bounded uniformly
by C_K x_j. Its multiplied j-term is therefore bounded by
C'_K 6^((1-Re(s))N_j). The series converges locally uniformly on Re(s)>1.
Thus R is holomorphic there, with the real logarithm of each positive mu_j
fixing the branch. These are infinite tail estimates, not finite numerical
pole detection.

If zeta continued analytically through any point s0 on Re(s)=2, subtracting
R and the base term and dividing by D A^(-s) would continue F through
q0=6^(2-s0). The exponential map has nonzero derivative and a local inverse,
contradicting the gap theorem. The line Re(s)=2 is a natural boundary.
A meromorphic continuation across a neighborhood is also impossible: its
poles are isolated, so a neighboring boundary point would be regular and
yield the same contradiction. Positive rescaling of the whole spectrum
multiplies zeta by a nonvanishing entire factor and preserves this boundary.
Multiplication by Gamma(s) also preserves the boundary locally there.

This is a written source-dependent analytic result with a fully checked
receiver reduction. It does not make the previously admitted convergent-tail
service an analytic-continuation algorithm. Finite truncations are entire
and cannot establish the theorem. The fine geometric hierarchy has a
meromorphic pole lattice and remains a different operator. No claim about
continuation of a later tensor-sum spectrum follows automatically.

## Finite boundary heat, with a quantified symmetry cost

On the actual reduced-word boundary X use the uniform nonbacktracking
probability nu. The cylinder expectation E_n has rank4*3^(n-1) for n>=1;
E0 is expectation onto constants. For a chosen b>1 define

    L_X=sum_(n>=1) b^n(E_n-E_(n-1)).

The domain is the spectral square-sum domain
sum b^(2n)||D_n f||²<infinity; finite cylinder functions are an operator
core. Its heat semigroup is a positive unital nu-preserving contraction:
writing a_n=exp(-t b^n), it equals
(1-a1)E0+sum_(n>=1)(a_n-a_(n+1))E_n. All coefficients are nonnegative
and sum1. Its heat trace is

    H_X(t)=1+3exp(-tb)+sum_(n>=2)8*3^(n-2)exp(-t b^n),

finite for every t>0. Positivity, domain and trace are proved from the actual
filtration, not imported from a different metric or Lang's binary group.

On L2(X,nu) tensor H_phi, define L_new=L_X tensor1+1 tensor S, where S is
the actual positive AF block generator. Use the joint spectral domain. The
finite cylinder/AF spectral tensors form a core. The heat trace is the
product H_X(t)H_S(t), finite for positive time; its kernel dimension stays
104436 because ker L_X consists of constants. The inclusion h→1 tensor h
and the boundary expectation intertwine S with L_new on their domains.
This new generator repairs the preceding infinite boundary heat multiplicity.
It changes the receiver's dynamics explicitly.

The product modular operator and fiber relative gauge commute with L_new;
the boundary factor is commutative and its generator acts independently.
But the quasi-invariant F2 unitary U_s does not: U_s1=sqrt(r_s) is a
nonconstant first-level function, whereas L_X1=0. Nor does the stationary
algebra average T commute. With f=1_[a]-1/4,

    T f=(1_(x1!=A)+1_(x2=a))/4-1/4,
    [L_X,T]f=(b²-b)D2 T f,  ||D2 T f||²=1/96.

Exact cylinder arithmetic gives commutator norms squared54 for b9 and600
for b16. Thus the heat repair retains the normalized product state and
modular/gauge comparisons, but gives up the old fiberwise action symmetry.
It supplies neither a simple-AF H-minimal action nor the original H/clock,
whole-graph or independently centered native noise adapter. The lack of
finite erasure for T remains; smoothing by this new heat is not the original
coordinate-sweep stochastic law.

## Twelve actual curve factors receive the complete adjoint module

Let C11/F9 be y²=x11-1, based at infinity. In the recorded field presentation
F9=F3[i]/(i²+2i+2), D=11792[(2i,i)-infinity] is an actual nonzero divisor
class of exact order5. The necessary input is reconstructed by exact Jacobian
arithmetic; coefficient Frobenius sends D to -D.

Let V=sl2(F5), with basis diag(1,-1), e12,e21 and the SL2(F5) adjoint action.
The covector ell=(0,1,0) has a 12-element orbit O in V*, spanning V*. Take
X=C11^O and define

    iota(v)=sum_(r in O) r(v) pr_r^*D in Pic0(X)[5].

The factors are actual curves and the summands actual divisor classes.
Restricting to the based coordinate curve recovers r(v)D. Since the orbit
spans V*, this proves injectivity. Literal factor permutations give an
algebraic action: if a_g sends coordinates by (a_g x)_r=x_(r Ad(g)), then
a_g a_h=a_(gh); the induced left representation on Pic is (a_(g^-1))*.
On coefficient columns this has row r equal to the old row r Ad(g), hence
rho(g)iota(v)=iota(Ad(g)v). The exact receipt checks all14400 group-pair
compositions and all124 nonzero images. Central -I acts trivially here.

This is smaller than the prospective regular120factor construction and
replaces the failed single-J11 rank-one torsion receiver with a genuine
higher-dimensional geometric receiver. Frobenius acts by-1 on the entire
image, so its F9/F3 norm vanishes; nonzero classes do not descend as fixed
Picard classes to F3. They vanish after rationalization and provide no
nonzero rational Hodge classes. The original state, cup,85marks and physical
coefficient maps still require their own actual comparisons.

## Interior cable memory links the finite and geometric Schur constructions

Let P extend vertex values affinely on each of the actual324 cable edges,
and A_D be the direct sum of the edge Dirichlet Laplacians. For z>0 the
solution with boundary values x is u=Px-z(A_D+z)^-1Px. Green's identity,
or minimizing the strictly positive energy with fixed boundary values,
gives the exact boundary operator

    Q(z)=L+zM-z² P*(A_D+z)^-1P.

Here M=P*P is the previous nonidentity length-measure mass. The next term
is negative definite: on an edge of length ell,

    P*A_D^-1P=ell³/360 [[8,7],[7,8]].

The new exact computation solves -w''=1-s/ell and -w''=s/ell with zero
endpoints and integrates against both affine functions, on all actual
edges. The orientation reversal swaps endpoints and preserves the kernel.
The global coefficient is positive definite because each local matrix is
and the graph covers every vertex. Thus no choice of a constant boundary
mass M makes this cable response exactly L+zM at all frequencies.

This is an actual infinite interior memory on a specified closed geometric
domain. Its initialized elimination also has the companion interior RHS;
a boundary-only autonomous state cannot discard it. It is a changed scalar
boundary receiver on the already constructed cable. The full85marked
one-form energy remains available separately, including harmonic current
coordinates; it is not reconstructed by scalar boundary potentials alone.
No original physical-clock, higher cup or punctured-surface identification
is asserted. This uses the same block-inverse mechanism under a new
selfadjoint Dirichlet-domain hypothesis, now proved rather than presumed.

## The original arithmetic map and the remaining transport tests

The new literal outer-word producer supplies all22 generator images for every
g in SL2(F5). For the original principal5 subgroup N of SL2(Z[1/2]),
chi(n)=(n-I)/5 modulo5 is a homomorphism to sl2(F5): products add modulo5,
and determinant1 makes the trace zero. Powers of2 in denominators are
invertible modulo5. The actual22 generators span all three coordinates.
The new exact consumer checks all120 outer substitutions against Ad(g)chi,
then against the12factor Picard embedding. Hence iota composed with chi is
an actual surjective map onto that geometric order125 subgroup, equivariant
for the full quotient action. Inner section defects act trivially on this
additive quotient. This does not make the original chain action strict or
supply its higher composition homotopies, cup or physical-state comparison.

For the old six-label instantaneous matrix A, its characteristic polynomial
has only three distinct roots. The actual unit seven-edge native graph has
five. Therefore no invertible coordinate change, even with any positive
scalar time rescaling, conjugates these two generators. This is stronger
than checking one labelled edge comparison, but remains a bound on these
specified instantaneous six-state operators. The true compressed response
also has the retained nine-state memory, and an augmented or noninvertible
adapter is not excluded.

The newly supplied168disk/166sphere words permit an exhaustive coefficient
extension test. The four original torus triples have4096 sign assignments;
the eight actual identification words leave exactly16. Each local Heisenberg
presentation has four sign characters, and the added x,y disks leave only
the trivial one. Thus on the80component presentation the pre-extension
4^80*2^12 possibilities restrict to16. All4096 triples of those surviving
characters obey the actual mixed coefficient rule (alpha beta)gamma=
alpha(beta gamma). This is a genuine exponent2 character group, eligible
for the finite Walsh mechanism. It is not the arithmetic quotient or an
addition-with-carry group. The computation checks coefficient compatibility;
it does not glue the local175linking-sphere K,L into the original global
cellular fine diagonal. The new actual attachment maps remove one missing
operand, while the cellular-to-singular comparison and mixed chain
coherences remain explicit producers.

Finally the shared observer DAG now supplies the previously missing exact
algebraic inverse branch for the N3 CDF F(t)=10t³-15t4+6t5. Root changed
consumers at4/9,2/7 and the two endpoints check its brackets against the
actual source density. A separate cubic inverse treats G(t)=3t²-2t³.
For a bracket[l,h], F'<=15/8 gives the original initialized-event mass
uncertainty at most(25/24)(h-l); the exact corrected mass is20/81. This
supplies quantitative initialized error transport using rational operations.
It shares the primary DAG construction's paper-effort family and receives
no duplicate execution credit. It still needs original native instruction
lowering and the physical force/time observation, and does not remove the
actual D3 horizontal/central scaling difference9 versus81.
