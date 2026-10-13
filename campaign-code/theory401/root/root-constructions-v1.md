# Theory401: retained integral memory, geometric symmetry and actual domains

These are receiver-local constructions and written arguments, pending fresh
independent review and root adjudication. The frozen baseline, questions and
source windows are in the opening and root receipts. Automatic promotions
are zero. A saved finite check, a written all-input argument, a separately
callable checker and a native construction remain different authorities.

## Integral retention changes the coarse coordinate

Use the literal 324 by 85 matrix M of original degree-three cycle columns.
Its first81 columns B are boundary-star cycles, its last four are ambient
cycles. It has rank84 and sole relation (1,...,1,0,0,0,0). The original
boundary satisfies partial3 M=0. These are degree-three cells and cycles;
their auxiliary graph interpretation does not change their original degree.
The actual metric is W=diag((1+(j mod3)/5)^2) and L=B^T W B.

For each partition block choose its first vertex as anchor. Let S have one
indicator column per block and one standard coordinate column for each
nonanchor vertex. Then x=S u, with u consisting of anchor values followed
by differences from those values. Integer column subtraction reduces S to
a permutation matrix, so det S=±1. Every original integral coordinate is
retained, with an integral inverse. For a nested partition first use its
fine anchor matrix F, then the relative anchor matrix R on its fine block
coordinates; leave existing details unchanged. S=F R is again unimodular.
Its transition from the direct coarse anchor matrix is integral of index1.

This does not make averaging an integral retraction. If J consists of the
coarse indicator columns, the original average is

    (J^T J)^(-1) J^T S u = u_coarse + A_detail u_detail.

The detail term is nonzero. The three changed nested receivers have block
dimensions79/1/1,77/2/2,77/2/2 and average denominators3,3,5. The old
average-based integral indices and these index1 retained bases describe
different coarse coordinates. Both results survive.

Set U=diag(S,I4). The actual new cycle columns M U obey partial3 M U=0;
M U U^-1=M reconstructs all85 old marks, and the full weighted Gram is
U^T M^T W M U. The unique relation transforms by U^-1. Thus this is an
integral change of the retained mark presentation with exact energy, not a
quotient that discards marks or an original full graded cup adapter.

The physical Euclidean metric becomes G=S^T S. The generator
A=S^-1 L S is G-self-adjoint. For z>0 the resolvent equation is the symmetric
positive block system

    (zG+S^T L S) u = S^T x0.

Eliminating the two hidden blocks sequentially gives exactly the same
operator and companion right-hand side as eliminating them together.
The block-inverse mechanism from2609.21271 applies to this positive matrix;
its unconstrained portfolio theorem is not imported. Exact z=2,7 checks
retain both initial blocks; omitting hidden initial terms changes the
answer, and replacing G by I changes the operator. The transformed A has
12,22,27 positive off-diagonal entries respectively. Consequently -A is
not a Markov generator in these coordinates. Integral retention, positivity
and stochastic lumpability are separate predicates.

Evidence: integral-retained-memory-output-v2.json. Version1 completed every
mathematical assertion but failed to serialize a Sage integer; the additive
version2 changes only JSON encoding/output filename and preserves that run.

## A stronger conditional-DPP metric obstruction

The previous full conditional DPP joins are positive partition projections
containing both original and full conditional ranges. Their selected sites
must obey the source full-row-rank condition; two selected sites in the same
block are rejected. Their indicator matrices J have ranks79,80,78,79.

On the unchanged actual L, exact rational column-space computations give

    rank[J,LJ] = 81

in every one of the four cases. Let P be any projection commuting with L
whose range contains range J. Its range is L-invariant, hence contains all
columns of J and LJ, and therefore the whole81-dimensional space. Thus P=I.
Orthogonality, positivity and a partition assumption are not needed for this
strengthened conclusion. The saved output records exact ranks79→81,
80→81,78→81,79→81 and the nonzero metric commutators.

This is a statement about those four joins on that fixed operator. An
augmented state space, changed metric, noncommuting readout or a different
partition remains eligible. The new anchor presentation retains every mark
without asserting an autonomous coarse dynamics. The source DPP residual
kernel is not confused with the full selected-point conditional kernel.
Strong or weak stochastic lumpability from1212.4375 needs its own process
and all-initial-law or stationary hypotheses; rational resolvent retention
does not prove either.

## Closed cable memory has a usable frequency envelope

Keep the actual324 intervals and their lengths1,25/36,25/49. Let A_D be the
direct sum of Dirichlet -d²/ds² and let P extend vertex values linearly along
each interval. It has a bounded inverse on its Hilbert space and P is a
bounded finite-dimensional map. The previous exact response was

    Q(z)=L+zM-z² P*(A_D+z)^(-1)P.

Put H_j=P* A_D^(-j-1)P. The resolvent identity gives, for every real z>0,

    Q(z)=Q3(z)-z⁴ P* A_D^-2(A_D+z)^(-1)P,
    Q3(z)=L+zM-z²H0+z³H1,
    Q3(z)-z⁴H2 <= Q(z) <= Q3(z).

The inequalities are Loewner inequalities, from positive spectral calculus;
they do not require a small-frequency series convergence claim. On an
interval of length ell, solve -w_i''=h_i with zero endpoint values for the
two linear endpoint functions h_i. Then H1 has entries integral w_i w_j,
while H2 has entries integral w_i A_D^-1 w_j. Exact polynomial integration
gives

    H1_edge = ell^5 [[32,31],[31,32]]/15120,
    H2_edge = ell^7 [[128,127],[127,128]]/604800.

Both assembled matrices are positive definite. For interior initial datum
f0, Green's identity supplies the boundary right-hand side
P*f0-zP*(A_D+z)^(-1)f0. It cannot be dropped. These formulas use the actual
closed Dirichlet domain, not a finite truncation masquerading as that domain.

This improves the existing cable receiver, not its identification with the
original geometric thickening or physical clock. Original84 constraints,
flux-shifted periods and all85 marks remain retained as separate operands.
The scalar boundary system alone does not provide their graded cup or
geometric maps. Evidence: cable-resolvent-envelope-output-v1.json.

## Six actual factors replace twelve without erasing signs

On C11/F9: y²=x11-1, keep the actual divisor D=11792[(2i,i)-infinity], with
i²+2i+2=0. Exact Jacobian arithmetic gives D!=0,5D=0 and Frobenius3 D=-D.
The hyperelliptic involution h(x,y)=(x,-y), fixing infinity, satisfies
h*D=-D, checked on its Mumford representation.

The SL2(F5) adjoint orbit of the covector(0,1,0) has12 elements. Quotient by
the actual sign relation and choose six representatives ell_i. Their6 by3
matrix T has rank3. For each g there is a signed permutation P_g over Z
with P_g T=T Ad(g). All14400 products P_g P_h=P_gh are checked. The kernel
is exactly{I,-I}; no faithful SL2 action is claimed.

On X=C11^6 define F_g by the corresponding permutation of factors and apply
h on each negative entry. These are actual algebraic automorphisms and form
a left action. Ordinary pullback on divisor coefficient columns is P_g^T.
Use the explicit left action (F_g^-1)*, whose matrix is P_g. Then

    iota(v)=sum_i (ell_i v) pr_i*D

is equivariant. Restriction to each based factor section recovers ell_i(v)D,
so T's rank3 gives an injection of order125. The principal congruence group
map n↦(n-I)/5 mod5 composes with iota, and all2640 original outer-generator
squares are checked. The identity (nm-I)/5=(n-I)/5+(m-I)/5 mod5 proves its
additivity; denominators are powers2 and invertible modulo5.

This replaces the old twelve-factor receiver by six factors using geometric
signs, not a bare linear representation. F3 norm remains zero; the rational
cycle class remains zero. The single-J11, original state/cup/clock,
characteristic-zero and higher arithmetic comparison questions remain open.
Evidence: signed-picard-output-v1.json.

## The actual boundary representation forbids compact equivariant heat

Use the existing uniform nonbacktracking measure nu on infinite reduced F2
words. The canonical RN convention is r_g=d(g_*nu)/dnu at the target.
For g=s^n, the common-prefix length j has probabilities

    p0=3/4,
    pj=(1/2)3^-j for 1<=j<n,
    pn=(3/4)3^-n.

The density is3^(2j-n). Its integral is1 and direct summation gives

    integral sqrt(r_(s^n)) dnu=(1+n/2)3^(-n/2).

For n=0 use1. These identities are checked rationally through n=256 after
factoring the square root. Their displayed geometric sums prove all n.
On the actual PF fibre Hilbert space the action is
U_g xi(x)=sqrt(r_g(x)) V_g xi(g^-1 x). For bounded measurable fibre sections,

    |<U_(s^n)xi,eta>| <= ||xi||infinity ||eta||infinity
                         (1+n/2)3^(-n/2).

Bounded sections are dense in L2; unitarity extends this convergence to all
pairs of L2 vectors. Hence U_s^n tends weakly to zero. The same estimate works
for a measurable unitary fibre cocycle, if such a representation is actually
supplied; it does not construct a missing cocycle.

If a nonzero positive compact K commuted with U_s, a nonzero eigenvalue of K
would give a finite nonzero dimensional U_s-invariant eigenspace. A unitary
on that space has an eigenvector, whose diagonal matrix coefficient has
constant modulus. This contradicts weak decay. Therefore K=0. In particular,
no finite-Hilbert-trace positive heat operator of a self-adjoint nonnegative
generator can commute with this actual U_s. This is stronger than finding
one failed heat commutator.

For the scalar boundary vector1, its cyclic spectral measure also has the
explicit density, with respect to dtheta/(2pi),

    (2/9)/(4/3-2cos(theta)/sqrt(3))².

Indeed the Fourier coefficients are(1+|n|/2)r^|n| for r=1/sqrt3. Applying
1+(r/2)d/dr to the Poisson kernel gives the displayed density; its numerator
simplifies to2/9. This scalar spectral calculation is not a formula for an
arbitrary PF fibre vector's spectral measure.

The obstruction concerns exact equivariance with this RN representation.
The earlier state-preserving finite-heat generator that loses equivariance
remains valid. Normalized algebra trace/state, stationary UCP averages,
relative gauge and modular commutation are different predicates. The source
2610.01460 H-minimal/free crossed-product construction remains unsupplied on
this particular product carrier. Gardella's tracial criterion must not be
applied to the nontracial PF state. Evidence:
boundary-compact-obstruction-output-v1.json.

## Actual arithmetic asphericity supplies the degree-two extension

The integral lane now identifies the literal22-generator31-relator complex
with the mapping cylinder of the actual rank31 edge rose in two rank11
vertex roses, after collapsing its connecting edge. Both inclusions are the
original injective index3 subgroup word maps. Its universal cover is a tree
of contractible lifted vertex and edge spaces over the Bass–Serre tree;
finite subtree induction gives contractibility. Thus this actual presentation
is K(N,1), and its unaugmented Z[N] boundary d2 is injective.

For section lifts s,t let c=s t section(st)^-1. Both phi_s phi_t and
inner(c)phi_st induce exactly the same automorphism of N. Their based lifted
chain maps F,G have equal semilinearity and F0=G0=1. The newly supplied
generator disks give F1-G1=d2 H1. Since F,G are chain maps,

    d2(F2-G2-H1 d2)=0.

Injectivity implies F2-G2=H1 d2. This is the full chain homotopy through
degree2, with H0=0 and no added C3. It supersedes the provisional extension
guard in the saved finite disk packet. The generic normal-form disk reduction
strictly decreases alternating syllables and constructs arbitrary section-pair
disks. Saved explicit checks cover480 pairs, not14400. The all-pair assertion
has this termination argument rather than a fabricated exhaustive receipt.

This resolves the chain extension on the original aspherical arithmetic
receiver. It does not erase nonabelian section defects, construct a strict
quotient action, compute coefficient-one Q8 transgression, or identify the
bar/AW cup with the original geometric and Smith cup. An explicitly chosen
higher coherent packet is still different from existence of topological
extensions by asphericity. The relative completed torus/Heisenberg receiver
below is a different space and is not declared aspherical.

Evidence: integral-history/aspherical-composition-extension-v1.json and its
three pinned original operands; signed-picard-output-v1.json supplies only
the independent additive congruence/Picard consumer.

## The completed cellular SDR exposes a smaller gluing obligation

The new actual completed cellular SDR keeps all84 old top marks. Its torus
part has reduced dimensions1/4/6/4 in each of16 extending sign systems, and
its80 Heisenberg parts reduce to1/0/0/1. With the tree connectors the reduced
dimensions are1/4/6/84. These are exact integral cellular identities, not a
claimed singular diagonal or original punctured-open homotopy equivalence.

For chain SDRs X and Y write ip+dh+hd=1. Given a chain map delta:X→Y, a
reduced homotopy k satisfying dbarY k+k dbarX=pY delta iX lifts by

    H=hY delta+iY k pX+iY pY delta hX,
    dY H+H dX=delta.

Expand the SDR identities and cancel iY pY delta iX pX to prove the formula.
For a tensor target use hY=h_alpha tensor1+(i_alpha p_alpha) tensor h_beta,
including its Koszul sign. This gives an explicit next gluing algorithm once
the reduced obstruction is supplied. New nonzero artificial chain defects
on all16 actual torus receivers check the lifting formula exactly. Omitting
the reduced homotopy fails in the hostile cases.

The original ordered diagonal must be typed alpha*beta→alpha tensor beta.
Neither that coefficient condition nor the SDR proves the reduced obstruction
zero. The actual fine cellular-to-singular comparison and175 local linking
K/L must still be supplied and then fed to this algorithm. This is a smaller
explicit receiver obligation, not closure by a dimension count. No finite
HPL perturbation theorem is invoked without an actual perturbation and its
nilpotence. Evidence: relative-hom-lifting-output-v1.json and the integral
lane's relative-cellular-sdr-v2.json.gz.

## Native arithmetic gets a sharper interface test

The new analytic integer tapes provide rational log/fifth-root candidates;
the integral lane checks the original raw-coordinate branches remain affine.
On the original N3 product density keep F(t)=10t³-15t⁴+6t⁵ and G(t)=3t²-2t³.
The new root consumer computes both inverse brackets with explicit integer
comparisons: compare a³(10d²-15ad+6a²) q_den against q_num d⁵ for F, and
a²(3d-2a) q_den against q_num d³ for G. No floating decision is used.

For independent marginal probabilities u,v the joint rectangle mass lies
between F(l1)G(l2) and F(h1)G(h2). Since max F'=15/8 and max G'=3/2, the
interval width is at most(15/8)(h1-l1)+(3/2)(h2-l2). Three changed cases are
checked, including u=4/9,v=5/9 and exact initialized event mass20/81.

The raw-coordinate obstruction can be made finite and algebraic. For any
affine output a u+b, F(a u+b)-u has degree5 with leading coefficient6a⁵
when a!=0; when a=0 it has degree1. A fixed affine branch therefore agrees
with the exact inverse on at most five input values. Countably many finite
halting branches cannot cover an uncountable fixed-auxiliary input set. The
cubic marginal has the analogous bound three. This does not obstruct
integer-encoded approximation, limit outputs or changed nonlinear readout.

Host scheduling, comparison, arbitrary-precision storage and all independence
certificates must still be compiled through the actual native instructions.
The original physical initialization, forcing and9/81 anisotropic clocks
remain separate. Evidence: n3-integer-branch-consumer-output-v1.json.

## Search feedback and retained authority

Six prospective descriptive queries were executed against the frozen400
backend. Cellular/coherence search returned relevant current constructions;
several other queries ranked old broadly guarded records above current
specific producers. This agrees with the blind condensed query's relevance
signal. It is neither missing-producer evidence nor a mathematical no-path.
The runtime lane must compare frozen descriptive and exact-address queries,
test the cause and preserve full guards when changing ranking.

All broader parents remain pending. The new local constructions shrink exact
receiver debt while the new arithmetic asphericity, signed geometry, compact
heat obstruction and retained-memory compatibility questions create watched
cross-line consumers. Complete source, discovery and successor coverage is
recorded separately; repeated consumers count as one mathematical family.
