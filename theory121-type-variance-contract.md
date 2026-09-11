# Theory 121 type and variance contract

Status: prospective. Date: 2026-09-11.

| type | carrier | mandatory ports | first forbidden coercion |
|---|---|---|---|
| `OrderedRootConfiguration` | distinct labeled points of `A1` | labels, affine frame, discriminant inverse | unordered divisor |
| `ProjectiveAugmentationChart` | braid-arrangement complement in `P(A_d)` | tautological line, permutation action | unframed full-PGL2 quotient |
| `TautologicalResidualSequence` | `0 -> L -> A_d O -> Q -> 0` | base, connection choice, quotient map | split sequence |
| `SecondFundamentalResidual` | `L -> Q tensor Omega^1` | connection and tangent direction | Gauss--Manin map without comparison |
| `CollisionPartition` | blocks with cardinality weights | refinement, labels, multiplicities | set of distinct roots only |
| `WeightedBoundaryFold` | weighted averages and within-block kernels | weights, mass functional, refinement | unweighted collapse |
| `NestedBoundaryCarrier` | building-set/nested-set face | chosen building set, subdivision map | canonical cell structure independent of building set |
| `IncidenceSpecializationResidual` | cofiber/homology after coincident lines | all higher faces | singleton cokernel |
| `FinitePermutationPacket` | root-label local system | ordered/unordered base, permutation action | nilpotent LMHS monodromy |
| `LimitingMixedHodgePacket` | `(W(N),F_lim,N)` | admissibility, base change, polarization | collision label kernel |
| `LinearPlaneCycle` | `P_I subset X` | Chow codimension, family, root labels | MF Hochschild class |
| `ActualChowCorrespondence` | cycle in a product | pull, intersect, push orientation | rank coincidence |
| `PrimitivePlanePacket` | full tensor augmentation of plane cycles | ambient class quotient, intersection form | effective individual cycle |
| `CycleLiftNerve` | lifts of a selected Hodge class | cokernel and kernel separately | automatic nonemptiness |
| `NormalFunctionPacket` | family of homologically trivial cycles | AJ extension, admissibility, singularity | arbitrary moving Hodge class |
| `CoefficientMackeyPacket` | invariants, underlying words, res/tr | `res tr=1+tau` | invariant quotient only |
| `GenuineC2EMPacket` | genuine Eilenberg--MacLane spectrum | Mackey functor and fixed strata | naive `C2` spectrum |
| `ProperTateGluingPacket` | fixed-point strata and Tate gluing | geometric fixed points, gluing functor | degree-zero Tate quotient |
| `TateSpectralPacket` | pages, filtration, convergence guard | bidegrees and differentials | cyclotomic object |
| `TwistedTHHShadow` | twisted bicategorical shadow | dualizability, cyclicity, Mackey data | Frobenius/circle structure |

Contravariant root-coordinate changes, covariant label collapses, proper Chow
pushforwards, lci pullbacks, connection-dependent horizontal maps, Mackey
restriction/transfer, and correspondence composition are recorded separately.

This prospective contract makes no unrestricted Hodge claim.

> **Freeze evidence, not ontology.**
