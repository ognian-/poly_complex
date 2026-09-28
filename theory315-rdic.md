# Theory315 — multiplication-bearing tracial RDIC

This lane supplies the tensor missing from the Hamilton-compatible module
pilots of Theories297–299/306. It does not redefine dimension or invent a
fractional division algebra. The active exact receipt is `theory315-rdic-v5.json`;
v1 preserves the pre-spectral calculation, v2 the first spectral calculation;
v3 adds packet cache-isolation and literal-JSON guards without changing the
mathematics; v4 also rejects non-JSON tuple aliases. V5 rejects exponent or
expression syntax before constructing a Fraction and updates the producer
pin; its mathematical certificate payload is exactly equal to v4. Automatic
promotions remain zero.

## 1. Actual octonionic multiplication and its coherence

Construct O_Q by three Cayley–Dickson doublings with the fixed convention

    (a,b)(c,d) = (ac - conjugate(d)b, da + b conjugate(c)).

The 64 basis products are signed basis elements, with output index i XOR j.
All 512 associator coefficients are computed, and their alternating identities
are checked on a basis. By trilinearity and polarization in characteristic
zero, this proves both alternative laws for arbitrary inputs, not just units.
The associator is nonzero. We retain it as a ternary tensor, not a failed
approximation to an associative algebra. The rational tensor complexifies for
complex von Neumann coefficients; real sections give the usual real octonions.
Complexification is not a real normed division algebra.

Write e_i e_j=alpha(i,j)e_(i XOR j), alpha in {+1,-1}. The relative reassociation
factor is

    phi(i,j,k)=alpha(i,j)alpha(i XOR j,k)
               /[alpha(j,k)alpha(i,j XOR k)].

Cancellation proves the pentagon identity on four grades; all 4096 quadruples
are also evaluated. Thus graded reparenthesization retains exact signs along
associahedral paths. This is a coboundary-twisted monoidal receiver,
not ordinary associativity in vector spaces and not a nontrivial H3 class.
It cannot be called an A-infinity algebra concentrated in degree zero with
m1=0 and this same m2: that arity-three identity would force associativity.

The Fano/twisted-group-algebra and derivation viewpoints are established
mathematics, not claimed new: [Baez, The Octonions, section2.1](https://math.ucr.edu/home/baez/octonions/node4.html)
and [section4.1](https://math.ucr.edu/home/baez/octonions/node14.html).
Our receiver, trace specialization, loss formulas and exact spectra below are
constructed explicitly rather than inferred from those names.

## 2. A genuine all-real trace realization with multiplication

Let M=L-infinity([0,1],C), tau(f)=integral f, and let p=indicator_[0,t],
0<t<=1. This is an actual projection, for irrational as well as rational t.
Set E=(pM)^8 with its standard self-dual Hilbert M-module inner product.
Its Hilbert-space realization is (pL2(M))^8 and its trace dimension is 8t.
Put octonionic multiplication on the bounded sections pointwise:

    mu:E tensor_M E -> E,       mu(e_i a tensor e_j b)=e_i e_j ab.

The balanced tensor here is over the COMMUTATIVE M. It is (pM)^64, not an
external Hilbert-space tensor, and its trace dimension is64t, not(8t)^2.
The multiplication matrix obeys mu mu*=8 I_E, so this is a bounded adjointable
map of self-dual modules of norm sqrt(8). Its kernel has trace dimension56t.
It is also a bounded bilinear map on bounded sections. We do NOT infer a
bounded map L2 x L2 -> L2: sqrt(n)indicator_[0,1/n] has L2 norm1, whereas its
square has norm sqrt(n). Product domains are genuine structure.

Every polynomial identity over Q of the finite tensor holds pointwise and
therefore on E. In particular alternativity and the graded pentagon survive.
The unit of this supported algebra is p e0, not the full unit of M.
The associator map E tensor_M E tensor_M E -> E has Gram diagonal
(0,96,96,96,96,96,96,96): image trace7t, kernel trace505t. These are ordinary
finite tensor arities with real measured ranks, not real numbers of basis
vectors or fractional topological cell dimensions.

For t=sqrt(2)/2 this explicitly realizes trace dimensions4sqrt(2) and
7sqrt(2) for E and its derivations below. Finite orthogonal sums of module
coordinates, with componentwise multiplication, realize any finite nonnegative
rank. These are extra direct-sum summands, not disjoint central subsets inside
one trace-one copy (whose total measure cannot exceed1). At t=1 the standard eight-coordinate tensor is
recovered. The algebra of sections has zero divisors from support and is
not a new division algebra of dimension8t.

## 3. A law-defect Laplacian and exact repair, not just rank bookkeeping

For a module-linear D:E->E set

    L(D)(x,y)=D(mu(x,y))-mu(Dx,y)-mu(x,Dy).

This is a512-by64 rational matrix in the fixed basis. Exact elimination has
rank50 and supplies14 kernel vectors spanning all derivations. With standard
coefficient inner products its Gram operator has exact spectrum

    eigenvalue       0    8    20    24    36
    multiplicity    14    1     7    35     7.

The rational polynomial

    P = product_(lambda in {8,20,24,36}) (I-L*L/lambda)

is verified idempotent, self-adjoint, has trace14 and LP=0. It is the exact
orthogonal derivation projection. Over the measured module its range has
trace dimension14t and its heat trace is

    t [14 + exp(-8s) + 7 exp(-20s) + 35 exp(-24s) + 7 exp(-36s)].

These are actual bounded module operators; no analytic infinite-spectrum
limit is invoked. The spectral theorem gives the quantitative linear repair

    ||D-PD||_2 <= ||L(D)||_2 / sqrt(8).

Explicitly ||D||_2²=integral sum_(i,j)|D_ij|²; the512-coordinate target uses
the analogous unnormalized coefficient sum and the same base trace. Equality is
attained on the eigenspace8. This repairs a linear infinitesimal derivation,
not a finite approximately multiplicative map or global G2 bundle. Over real
coefficients the14-dimensional kernel is the usual derivation algebra g2;
we have independently reconstructed its dimension and a concrete projector.
This is a direct connection between rank-indexed laws, metrics/spectra and
von Neumann dimensions, with every operator and normalization supplied.

## 4. Projection resolution is strictly weaker than multiplicative descent

Let W:E direct_sum E -> E be W(x,y)=3x/5+4y/5, with the source equipped
with componentwise octonion multiplication. WW*=I exactly, just as in the
earlier Hamilton pilot. Yet the fold defect

    R_W(a,b)=W(mu_source(a,b))-mu(Wa,Wb)

has first-unit, second-unit and mixed-unit values6/25,4/25,-12/25 times e0.
Compression via the retained section gives

    W mu_source(W*x,W*y)=(91/125)mu(x,y).

Its associator is scaled by(91/125)^2 and its unit becomes(125/91)e0.
If one retains only the coisometry and forgets the tensor/section, that
multiplicative information is lost. A scalar-block REAL coisometry with
coefficients c_i preserves the componentwise product iff

    c_i^2=c_i,             c_i c_j=0  (i != j).

Necessity follows from same-component and mixed-component unit inputs;
sufficiency follows by bilinearity. Thus constant coefficients select exactly
one summand. Central measurable coefficients can instead be characteristic
functions of a partition. This gives a positive multiplicative fold: split
p=p1+p2 with orthogonal supports, restrict E to each piece and glue. The
tensor, unit, associator and trace dimensions are all preserved, with
dim E=8 tau(p1)+8 tau(p2). Count of incident pieces is not trace dimension.

## 5. Noncentral coefficients and corner correspondences are different clients

For M3(C), p=diag(1,0,0), E=O_C tensor pM has ordinary complex dimension24
and right-module trace dimension8/3. There is an actual tensor

    (O_C tensor pMp) tensor_pMp (O_C tensor pM) -> O_C tensor pM,
    (a tensor A) tensor (b tensor v) |-> ab tensor Av.

It is balanced over the corner and right-M linear in its output. Its nested
associator is [a,b,c] tensor ABv. This is a nonassociative multiplication
correspondence, not an associative algebra action or a same-object product
over M. Merely knowing pM's dimension never supplies the missing left-M
action or a unital alternative product on pM.

Even O tensor M2(C), using the evident coefficientwise product, need not be
alternative. Choose a triple of basis octonions with [e_i,e_j,e_k]!=0,
A=E12,B=E21, x=e_i tensor A+e_j tensor B,y=e_k tensor I. Then

    [x,x,y]=[e_i,e_j,e_k] tensor (AB-BA) != 0.

Thus a diffuse abelian algebra supplies the positive all-real multiplication
example, while the old noncentral factor projection requires a genuinely
different correspondence receiver. This distinction is evidence, not a claim
that every future factor-valued octonionic realization is impossible.

## 6. Incidence and rank meaning

The binary tensor, ternary associator, four-input pentagon and infinitesimal
law-defect operator occupy different operation/coherence ranks. Their ordinary
arity and chain degrees remain integral. The real trace ranks are additive
observers of actual modules. Trace alone cannot distinguish multiplicative
partition gluing from a destructive weighted fold; the retained tensors do.

Next: noncentral bimodule/triality realizations, multiplicative gluing with
nontrivial transition automorphisms, and finite-map stability beyond the
linear derivation projector. None follows solely from today's trace values.
