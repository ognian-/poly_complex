# Theory 120 type and variance contract

Status: prospectively frozen.
Date: 2026-09-11.

## Coefficiented spectral sorts

```text
C2CoefficientAlgebra       = finite F_2-algebra A with named presentation
C2CoefficientWord          = A tensor_F2 A with transposition action
TateH0Edge(A)              = ker(1-tau) / im(1+tau)
PureSquareEdge             = additive map A -> TateH0Edge(A)
SpectralTateDiagonal       = HA -> (HA smash HA)^{t C2}
CyclotomicCoefficientDatum = spectral Tate map + circle/cyclic compatibility
```

`PureSquareEdge` is the degree-zero shadow induced by the spectral Tate
diagonal. It is not itself `SpectralTateDiagonal` and cannot be cast to
`CyclotomicCoefficientDatum`.

## Incidence and residual sorts

```text
IdealArrangement(A)        = finite indexed family (I_i subset A)
QuotientIncidenceDiagram   = S |-> A/(sum_{i in S} I_i)
AugmentedIncidenceComplex  = [A/(intersection I_i) -> Tot_Cech(A/I_bullet)]
DerivedIncidenceResidual   = cofiber of the augmentation
ChainComplement            = chosen splitting representative, when one exists
CurvedResidualReceiver     = finite-flat curved object tensor residual triangle
```

Quotient incidence is covariant along inclusions of index sets. Relabeling
the arrangement acts functorially on the whole augmented complex and its
cofiber. A `ChainComplement` is choice-dependent and never substitutes for
the canonical `DerivedIncidenceResidual`.

## Factorization and categorical Hodge sorts

```text
GradedMF(S,W)              = graded matrix-factorization dg category
RankOneMF(ell,h)           = Z/2 factorization with ell*h=W
BoundaryBulkClass(P)       = ch_HH(P) in HH_0(GradedMF(S,W))
SmoothProperDG             = dg category with declared smooth/proper guards
NegativeCyclicClass        = element of HN_0(C)
PeriodicCyclicClass        = element of HP_0(C)
TopologicalKClass          = element of K_top,0(C)_Q
NCHodgePacket(C)           = pullback/preimage packet in HH_0(C)
AlgebraicNCHodgeClass      = image of K_0(C)_Q under ch_HH
SemiorthogonalPacket       = ordered components plus additive-invariant maps
OrlovChamber               = sign of d-N with exceptional count |d-N|
```

The Hochschild Chern character is covariant under exact dg functors. The
noncommutative Hodge packet is a fiber-product condition, not a naked subset
of periodic cyclic homology. Smoothness and properness are guards, not
decorations inferred from finite-dimensional test data.

## Classical realization and relift sorts

```text
CycleGroup(X,p)            = codimension-p algebraic cycles Z^p(X)_Q
RationalEquivalence(X,p)   = subgroup Rat^p(X)_Q
ChowGroup(X,p)             = CycleGroup / RationalEquivalence
ClassicalHodgeClass(X,p)   = H^{2p}(X,Q) intersection F^p
CycleClassMap              = CH^p(X)_Q -> ClassicalHodgeClass(X,p)
HodgeResidual              = coker(CycleClassMap)
HomologicallyTrivialChow   = ker(CycleClassMap)
CycleLiftNerve(alpha)      = groupoid/nerve of cycles lifting alpha
AbelJacobiReceiver         = refinement of HomologicallyTrivialChow
HodgeLocus                 = locus where a flat class has Hodge type
CycleLocus                 = locus carrying a compatible algebraic-cycle lift
```

`HodgeResidual` detects failure of surjectivity; `HomologicallyTrivialChow`
detects nonuniqueness/invisibility. Abel--Jacobi refines the kernel side and
does not fill the cokernel. A `CycleLiftNerve` is empty precisely when its
selected target class has no Chow lift; when nonempty, its components are a
torsor under the homologically trivial kernel.

## Family and monodromy variance

For a smooth projective family `f:X->B`, cohomology is a local system over
the declared smooth locus. Parallel transport is covariant along paths and
monodromy is contravariant only after choosing the usual action convention.
The very-general step uses the source-backed algebraicity of Hodge loci.
Finite monodromy is a sieve on possible Hodge classes, not a cycle-producing
operation.

## Grading, coefficients, and port rules

- Every equality records `Q`, `Z`, finite-field, or complex coefficients.
- Hochschild degree, cohomological degree, Hodge filtration, codimension, and
  matrix-factorization grading are separate ranks.
- Thom--Sebastiani tensor permutes odd ports with Koszul signs.
- An exceptional object contributes a one-dimensional additive summand only
  for invariants for which the source theorem states additivity.
- Chern character plus GRR may change grading and multiply by a Todd class;
  it is a typed adapter, not an identity wire.

## Authority grades

```text
source-fact
native-finite-calculation
proof-backed-scoped-theorem
proof-backed-negative-control
heuristic-contact
open-adapter-request
```

Search produces only the final two grades. This contract is not a claim that
the unrestricted Hodge conjecture is true.

> **Freeze evidence, not ontology.**
