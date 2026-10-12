# Retained scale maps, integral choices and composition correction

These are receiver-local derivations for root adjudication and independent
review. The code supplies exact finite instances; it does not decide authority
by itself. Infinite heat domains and physical receivers are handled separately.

## The actual interval-cylinder complex

At depth N put n=2^N. In the word order used by Theory179, C1=Q^n and
C0=Q^n⊕Q^n, with B=(-I,I)^t. Give each word mass 1/n in both degrees.
The prefix expectation E_k has entry 1/2^(N-k) for two words with the same
k-prefix and zero otherwise. Direct summation gives E_j E_k=E_min(j,k),
E_k*=E_k and B E_k=diag(E_k,E_k) B. Consequently D0=E0 and
D_k=E_k−E_(k−1) are orthogonal projections, and this is a decomposition
of the actual graded complex. The operator L=Σ_(k=1)^N 16^k D_k is additional
structure: B*B=2I, so the bare incidence Laplacian does not recover L.

The synthesis columns A_N are the constant vector followed by, for every
parent word of length k−1, the function +1 on its left children, −1 on its
right children, and zero elsewhere. The column norm squared in the declared
mass metric is 2^(1-k), while the constant has norm one. Thus these are
orthogonal, not all normalized. Literal average is (left+right)/2; the
orthonormal-indicator coordinate transform uses 1/sqrt2 instead. The code
uses rational A_N and A_N^-1 and preserves this distinction.

Refinement R replicates a coarse coefficient to its two children. Its adjoint
for mass metrics is R^t/2, not R^t. We have R*R=I and RR*=E_(N−1).
The interval complex has integral H0=Z^n and H1=0: the sum of the two endpoint
coordinates is a quotient map with kernel im B. Removing all detail therefore
loses n−1 genuine H0 generators. It is not an acyclic-kernel contraction.

## The complete integral lattice and the retained child choice

Integer row/column operations using the finest sibling pairs reduce A_N to
diag(I_(2^(N−1)),2 A_(N−1)). For each sibling pair the finest difference
column has a unit pivot; adding the two rows kills that column and doubles
every coarser value. Clearing the pivot row uses only integral operations.
Starting from A0=(1), induction gives Smith entries

    2^j with multiplicity 2^(N-j-1), 0≤j<N; one final entry 2^N.

Their product is 2^(2^N−1). This proves the full index, not merely the local
two-child determinant. Over Z[1/2] the Haar map is invertible. Over Z its
rational inverse does not preserve the entire lattice; in characteristic two
the average/detail two-child matrix loses rank. The two-child symmetric
augmentation section would be (a,a) with 2a=1, impossible over Z.

Replacing each difference column by the indicator of a chosen right child
gives a unimodular basis U_N. Recursively, these columns recover the value at
the anchored left branch and every child difference. Hence an integral
splitting exists, but it retains a child choice and is not the symmetric
orthogonal average. The Lean kernels prove nested projection idempotence,
coarse/detail orthogonality, and the integer transitive-average obstruction;
they do not formalize the measure, these concrete matrices or a limit theorem.

## Actual nonproduct cells: two independent compatibility conditions

For a graded chain complex the relevant defect is B_j E_j−E_(j−1) B_j.
If it vanishes and each E_j is self-adjoint for the declared degree metric,
taking adjoints proves commutation with B_j* and therefore the Hodge
Laplacian. Chain commutation by itself does not imply that conclusion.

On the exact Theory348 four-circle cells, averaging translations in the first
Z/3 coordinate commutes with every signed boundary. The alternative declared
partition {0,1}|{2} is also a positive unital conditional expectation on each
axis block, but its graded defects have ranks 54,162,162,54 in degrees1..4.
For one circle B E−E B has rank2. Tensoring the other three circle coordinates
and contracting the first exterior generator gives 2·3^3·binom(3,j−1),
which agrees with direct exact ranks on all original addressed columns.
This partition is an explicit comparison choice, not a binary filtration
already present on the odd-cardinality original carrier.

The translation average still fails to respect the nonconstant metric.
Theory348 puts G(t)=I+U[[t²,t],[t,0]]U^t on COCHAINS in degree3,
with U=(e0,e1) and |t|≤1/4. The active inverse is [[1,−t],[-t,1+t²]].
At a translated origin outside U, G E−E G has an entry ±t/3. The actual
cochain adjoint and actual completed degree3 Hodge operator are

    D2* = B3 G,
    L3 = B3^t B3 G + G^-1 B4 B4^t.

The executable computes both commutators exactly and detects nonzero coupling
for every tested nonzero t. It separately labels the comparison that puts G
on chains, whose operator is G^-1 B3^t B3+B4 B4^t G. Confusing these two
placements would change variance and the historical metric receiver. The
Theory389 v2 torus outputs preserve this qualification explicitly.

For the actual Theory180 gasket graph, let i0 insert the doubled old vertices
and i1 replace each old oriented edge by its two-child path. Then B_f i1=i0 B_c.
Choose each new vertex's nearest old vertex in the equilateral metric
dx²+dx dy+dy², with a recorded first/last tie convention. Sending fine vertices
there defines integral p0. Send each fine edge to the resulting oriented
coarse edge, or zero if its endpoints coincide; these endpoints are verified
adjacent. This gives p0 i0=p1 i1=I and B_c p1=p0 B_f, hence a genuine integral
chain retraction and commuting idempotents i_j p_j. They need not be metric
orthogonal. The full complex splits into the retained coarse image and kernel.

Uniform vertex averaging in these fibres, and edge averaging in the subdivided
old paths with new edges retained as singleton blocks, are different maps.
Their graded commutator is nonzero; at level1→2 its exact rank is14.
The kernel has H0=0 and H1 rank3^(level+1): ranks3,9,27 in the changed cases.
This follows from the split chain maps, connectedness, and the exact graph
counts E_l=3^(l+1), V_l=(3^(l+1)+3)/2. It prevents calling the retraction a
homotopy equivalence or discarding detail. No infinite gasket operator-domain
or physical-law adapter is implied.

## The correction to composed optimal chain sections

Fix graded D,d,p with pD=dp, a grading-preserving positive metric G, and a
supplied feasible section T: pT=I, DT=Td. Put Q=(pG^-1 p^t)^-1 and
<U,V>_H=Tr(Q^-1 U^t G V). This is a positive inner product on matrices.
Let Z1,…,Zr be a complete basis of the HOMOGENEOUS graded tangent

    V={Z:pZ=0, DZ=Zd}.

Set H_ab=<Za,Zb>_H, b_a=<Za,T>_H, c=H^-1 b, and

    Tstar=T−Σ c_a Za.

For r=0 the sum is zero. Positivity makes H invertible for r>0. The correction
belongs to V, so Tstar remains feasible, and its pairing with every Za is zero.
Every other feasible section is Tstar+Z with Z∈V. Therefore

    E(Tstar+Z)=E(Tstar)+||Z||_H²,
    E(T)−E(Tstar)=b^t H^-1 b.

This proves uniqueness and the necessary-and-sufficient zero-gap conditions
b=0, correction=0, or T=Tstar. A change of tangent basis does not change
the orthogonal projection. The service constructs the full graded ker p,
then takes the kernel of Z↦DZ−Zd; no directions are omitted by sampling.

The actual 27→25→23→21 cube composition is ALREADY feasible. Subtracting
its tangent component of dimension23 corrects its strict third-stage gap and
recovers the independently constrained Theory388 global optimum entrywise.
A different initial integral section gives the same corrected endpoint.
Changing an active degree-one metric entry changes the optimum; changing a
metric entry in a fixed degree-zero direction does not. A grading shift by2
transports the changed optimum unchanged. An infeasible input is rejected.

Endpoint normalization is independent of the initial feasible section. Thus
normalizing either parenthesization gives the same endpoint section when
the composite projection and endpoint metrics agree. This is a normalized
composition rule, not a claim that ordinary matrix composition preserves the
optimum. The blind edge example remains a hostile: with p=(1,1,0), the
contractible edge differential and G=[[1,2,0],[2,5,0],[0,0,1]], correcting the
positive section (1,0,0)^t produces (3/2,−1/2,0)^t. Positive energy and mass
preservation therefore do not supply a positive probability kernel.

The source mechanism is the exact constrained quadratic/Schur remainder in
2609.34751, with its full spectral diagonal terms and independent-constraint
guard. New n=5,p=3 and n=5,p=2 curvature instances execute that literal source
form. The chain tangent construction is proved separately above; it does not
import the paper's hyperbolic PDE conclusion.

## Walsh algebra, a second lattice, and nonlinear fold

On finite binary words use chi_A(x)=(-1)^(A·x), with dot product modulo2.
The maximal prefix index in A places this character in D_k, so Haar and Walsh
diagonalize the same declared hierarchy. Boolean noise instead uses |A|.
Two masks with the same maximal index and different Hamming weights are an
exact hostile against identifying those symbols. Pointwise products satisfy
chi_A chi_B=chi_(A xor B), while the square of a localized Haar detail is its
parent indicator. A detail space is not an algebra.

The Walsh matrix W_N is integrally equivalent to diag(W_(N−1),2W_(N−1)):
subtract the first block row from the second and the first block column from
the second. Induction gives Smith entry2^j with multiplicity binom(N,j).
Its determinant magnitude is2^(N·2^(N−1)), distinct from Haar's index.
In fact A_N^-1 W_N is integral: within each level the Walsh character is a
signed sum of the localized Haar parents. The relative index is
2^(N·2^(N−1)−(2^N−1)); at N=3 it is32. Rational scale equivalence therefore
does not identify the integral group lattices. Lang's compact dyadic subgroup
and Walsh character definitions supply the source setting; our metric
contraction4^-k and the declared eigenvalue16^k are additional RDIC choices.
Neither Z2 addition with carries nor a characteristic-zero lattice follows.

For a strictly positive cylinder density f with mean1, conditional expectation
g=E_k f gives

    Ent(f)−Ent(g)=∫ f log(f/g) dmu.

Indeed log g is measurable for that prefix, so ∫f log g=∫g log g. Iteration
expresses entropy as conditional KL increments on the binary tree. These
increments depend on the parent mass; they are not independent quadratic
scale costs. On four cylinders take f=(1+a+b,1+a−b,1−a,1−a), with
|a|<1 and |b|<1+a. If F(x)=((1+x)log(1+x)+(1−x)log(1−x))/2, then

    Ent(f)=F(a)+(1+a)/2 F(b/(1+a)).

The child b-Hessian at zero is1/[2(1+a)], while the diagonal Dirichlet energy
is16a²+128b². At a=1/2 the child Hessian is1/3; at a=−1/3 it is3/4.
The exact identity is the proof. Interval arithmetic only evaluates it and
checks the implementation's consistency. This is an explicit retained
commutative fold/response receiver, not the original full-law generator map.

## Source-discovered carry entropy on the actual declared weighted bit law

The prospective corpus query retrieved 2609.19299v1's block entropy argument.
For independent finite-entropy integers X,Y, write X=BU+x, Y=BV+y with
0≤x,y<B and carry C=floor((x+y)/B). Then

    H(X+Y)=H(U+V)+H(X+Y|U+V)−H(U+V|X+Y),
    H(U+V|X+Y)≤log2,
    H(X+Y|U+V)≥H(x+y|U,V).

The first line is the chain rule in both orders. Given X+Y, U+V has at most
two values because C∈{0,1}; the final inequality is conditioning. Independence
allows the source's conditional Ruzsa-distance interpretation. The executable
retains the actual conditional carry debt instead of replacing it by log2.
Only this local source lemma is applied, not its global Ahlfors-regular sumset
theorem.

For two declared iid Bernoulli(p) input bits, S=X xor Y and C=XY satisfy
P(S=1)=2p(1−p), P(C=1)=p² and
P(C=1|S=0)=p²/(p²+(1−p)²). Deleting carry loses

    H(C|S)=(p²+(1−p)²) h(p²/(p²+(1−p)²))>0.

At the inherited p=4/9 these are40/81,16/81,16/41, with each oriented
01/10 event of mass20/81. The finite product service computes the exact joint
law for word depths1..4 and checks the source block identity with certified
logarithmic evaluations. It rejects a correlated-law label: the original
coupled physical mu(theta) does not become this iid product by resemblance.
Keeping X together with (X+Y) mod2^N gives an invertible retained transform;
discarding X or carry is a separate fold with measured entropy debt.

The retained choice, integral lattice, metric, probability law and generator
are therefore separate typed operands. The new maps connect concrete finite
receivers; actual H1/cycle maps, original physical access and infinite limit
intertwiners remain named obligations for later integration.

## Two further source probes and their exact transfer guards

The same prospective search retrieved the adjoint factorization in
2609.24458v1. If R=Pi T J, J*=E, Pi*=Pi and T*=−T, taking adjoints gives
R*=−E T Pi, in that order. A finite independent reconstruction takes J to
insert R² in coordinates1,3 of R⁴, Pi to project onto coordinates2,4, and
T to be the standard quarter-turn on each coordinate pair. Then R*R=I,
whereas the wrongly reordered −E Pi T is zero. This is a direct algebraic
mechanism and an exact order hostile. J in this probe is only a linear
isometry; it is not furnished as a unital algebra embedding, and E is not
claimed to be a conditional expectation. The paper's modular-compatible Lp
extensions, Baby-Fock state, dimension-free bounds and original-Psi Riesz
adapter therefore remain separate hypotheses.

The character-rank recurrence in 2609.24573v1 requires a group resolution
whose character complex has H0 dimension delta_(chi,1) and no positive-degree
homology. On the actual absolute interval-cylinder receiver the group-ring
complex is Z[G] --(-1,1)^t--> Z[G]². Every character has differential rank1,
H1=0 and H0 dimension1. Thus every nontrivial character violates the source
degree-zero hypothesis. The Smith computations above remain valid, but this
source cannot turn them into the paper's group-homology torsion conclusion.
A genuine resolution or a relative endpoint receiver would be changed data,
with its own completion predicate. This is a source-hypothesis investigation,
not a source theorem instantiated on the original carrier.
