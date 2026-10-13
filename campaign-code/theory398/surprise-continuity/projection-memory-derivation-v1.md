# Retained detail is a finite memory coordinate on the literal Work2 matrix

This is a new finite receiver construction, not an identification of the
puncture vertex process with the original RDIC dynamics. The input is the
actual 324 by 81 oriented puncture boundary matrix B in Theory393, with the
current weights W_j=(1+(j mod 3)/5)^2. Reconstruct L=B^t W B. It agrees entry
for entry with the independently supplied Theory398 capacitance matrix.
It is a symmetric graph Laplacian on 81 vertices, with rank 80.

## Source mechanism and historical reopening

The mirrored source 2609.21271v1, `schur-nco-bridge.tex`, lines 124–139,
retains both a Schur complement and its companion right-hand side under
block inversion. Its application is an unconstrained covariance problem;
we use only that elementary positive definite block identity on zI+L,
for real z>0. We do not transfer the paper's portfolio optimization claims.

The mirrored source 1212.4375, `body.tex`, lines 178–240 and 932–958,
distinguishes stationary weak lumpability from strong lumpability and
expresses the latter by vanishing conditional mutual information. We use
the k=1 finite-state setting, after constructing an actual stochastic T.
No entropy rate value or assertion about all higher Markov orders follows.

The prospective current-backend query for `Mori Zwanzig projection semigroup
memory kernel` returned the reviewed Theory380 Gamma radial projection
result first. That historical result has weak second-order defect
Var(s^-1)D^2. The changed finite Work2 calculation below supplies the same
orthogonal-projection algebra on a different actual input matrix. This is
a useful historical reopening: retaining the discarded coordinate repairs
finite evolution exactly. It does not yet produce the original geometric
Gamma/RDIC map.

## General finite-dimensional calculation

Let L be a real symmetric positive semidefinite matrix and E an orthogonal
projection, Q=I-E. Write a solution of x'=-Lx as a=Ex and b=Qx. On their
respective ranges let A=ELE, B=ELQ, D=QLQ. Then

    a' = -Aa - Bb,
    b' = -B^t a - Db,
    b(t) = exp(-tD)b(0) - integral_0^t exp(-(t-s)D)B^t a(s) ds.

Thus a satisfies the exact memory equation

    a'(t) = -Aa(t) + integral_0^t K(t-s)a(s) ds
            - B exp(-tD)b(0),
    K(t) = B exp(-tD)B^t.

K(t) is positive semidefinite as a quadratic form. It need not have
nonnegative entries. The initial detail term is essential; forgetting it
is justified only after prescribing b(0)=0. The resolvent for that
initialization is

    E(zI+L)^-1 E = [zI + A - B(zI+D)^-1 B^t]^-1

on ran(E). Substituting D^-1 at every z keeps only a static elimination
and generally changes the dynamics.

For U(t)=E exp(-tL)E restricted to ran(E),

    U''(0)-U'(0)^2 = ELQL E = BB^t.

Consequently U is a semigroup if and only if B=0. Necessity follows from
the displayed positive Gram factorization; sufficiency follows because
E then commutes with L. Equivalently, the coefficient of ts in
U(t+s)-U(t)U(s) is BB^t. This equivalence uses orthogonality and symmetry.
The script retains a nonorthogonal idempotent hostile where LP=0 but
PL is nonzero; the positive symmetric argument cannot be applied there.

## Three exact pair coarsenings

Merge only vertices i,j and retain all other vertex values. Put
v=e_i-e_j, Q=vv^t/2 and E=I-Q. Let q copy one merged value into positions
i,j, and let p average them; on the other 79 coordinates both maps are
identities. Then pq=I_80, qp=E and the coarse metric is

    G=q^t q=diag(2,1,...,1),   p=G^-1 q^t.

Define A=pLq, b=pLv, c=v^tLq/2, lambda=v^tLv/2. The exact coarse memory
is exp(-lambda*t)bc. Its positivity statement is

    Gbc = (Gb)(Gb)^t/2 >= 0,

not Euclidean symmetry of bc and not entrywise positivity. The three
changed valid receiver choices give:

| Merged vertices | lambda | tr(bc) |
|---|---:|---:|
| 0,1 | 329/25 | 9076/625 |
| 0,3 | 317/25 | 7973/625 |
| 1,2 | 697/50 | 34939/2500 |

Every bc has rank one and a negative off-diagonal entry. At z=1 and z=2
for each merge, exact rational arithmetic verifies

    [zI+A-bc/(z+lambda)] p(zI+L)^-1q = I_80.

All six corresponding static-substitution controls fail as expected.
The formula also reconstructs arbitrary initial data after retaining the
one-dimensional initial detail. It preserves the full 81-dimensional
linear evolution; it does not preserve all 81 puncture values after
forgetting that detail.

## Exact stochastic and entropy guard

The maximum diagonal entry of L is 61/5. Set M=66/5 and T=I-L/M.
Every entry of T is nonnegative and every diagonal entry is positive.
The graph is connected, so T is irreducible and aperiodic, with uniform
stationary distribution. The coarse stationary masses are 2/81 for the
merged atom and 1/81 for each other atom. Let F=pTq. It too is stochastic,
but the stationary two-step transition kernel satisfies

    pT^2q-F^2 = bc/M^2 != 0.

If the observed stationary process were first-order Markov this identity
would vanish. Thus these three actual lumped stationary processes fail
first-order Markov behavior, not merely strong lumpability for some other
initialization. The script also prints an explicit differing aggregate
transition from each of the two fine states in a merged atom. It implies
I(Y_1;X_0 | Y_0)>0 by the finite-state conditional-independence criterion.
The entropy rate itself and arbitrary higher-order Markov behavior are
not computed. The invariant global-constant expectation has zero memory
and passes the hostile control.

## Research continuation and authority

This gives a small exact receiver for a compiler action: replace discarded
orthogonal detail by an explicit memory state, or reject a request for an
exact autonomous coarse semigroup when bc is nonzero. Several eliminated
scales yield the matrix kernel B exp(-tD)B^t, whose minimal retained state
space should be tested on the actual quotient operators and original
metrics. The rational/integral lattice, chain differential, cup product,
positivity cone, and physical clock are separate guards. The pair average
has denominators 2 and does not automatically respect the integral lattice.

The construction is written mathematics plus an exact rational research
probe. It is not an admitted callable source service or native atlas port.
No benchmark gate, original marked metric realization, or broader parent
obligation is closed.
