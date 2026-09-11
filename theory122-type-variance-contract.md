# Theory 122 type and variance contract

Status: prospective. Date: 2026-09-11.

## Geometry and degeneration sorts

```text
OrderedCollisionDisk          = (Delta_s, roots a+s and a-s)
UnorderedCollisionDisk        = (Delta_t, t=s^2)
CollisionGerm                 = isolated germ h=x^2+sum F_j
MilnorJacobianPacket          = Jac(h) with grading and monodromy
NearbyCyclePacket             = psi_h with semisimple/unipotent parts
VanishingCyclePacket          = phi_h with degree and coefficient data
ExitPathSpecialization        = constructible specialization along a boundary face
WonderfulBoundaryFace         = nested collision stratum with multiplicities
```

`CollisionGerm`, a label-fold kernel, `NearbyCyclePacket`, and
`VanishingCyclePacket` are four types. Equality requires a constructed map.

## Connection sorts

```text
LabelConnection               = regular connection on A_d O and L -> Q
AomotoConnection              = logarithmic connection on arrangement local-system cohomology
HypersurfaceGMConnection      = Gauss--Manin connection on hypersurface cohomology
ResiduePacket                 = divisor, bundle, residue endomorphism, normalization
GammaComparison              = typed morphism/difference after a common-bundle adapter
SecondFundamentalResidual     = quotient of a connection along a filtered subobject
```

Connections on different bundles cannot be subtracted. `GammaComparison`
therefore includes the common receiver and every gauge choice.

## Cycle and realization sorts

```text
RelativePlaneFamily           = flat candidate cycle over the ordered disk
SpecializedChowCycle          = specialization in a declared Chow group
ExceptionalDirectionCycle     = class on a blowup/normal-cone receiver
RelativeKoszulObject          = perfect/factorization object with base parameter
DerivedBaseChangeResidual     = Tor/excess cone at the special fiber
HodgeTangentKernel            = kernel of IVHS on a selected Hodge class
VisibleCycleTangent           = deformations carried by a declared cycle family
ExternalCycleProducer         = cycle outside the root-labelled plane span
NormalFunctionPacket          = receiver attached to a homologically trivial family
```

The normal-function sort is defined only after `ExternalCycleProducer` or an
equivalent homologically trivial family is present.

## Equivariant and cyclic sorts

```text
CoefficientMackey             = orbitwise values, restriction, transfer, Weyl action
GenuineEMObject               = H underline(M)
RelativeTateGluingObject      = G_A reconstructed from Hk-linear strata
ROGradedCellularPacket        = representation-sphere cellular homology data
TwistedHochschildComplex      = paracyclic chain complex with named automorphism
CyclicEdgewisePacket          = cyclic comparison after edgewise subdivision
CyclotomicFrobenius           = circle-equivariant maps to all required Tate fixed targets
```

Integer degree, representation degree, Hochschild degree, and Tate degree
remain separate ranks.

## Two-axis bidegree

Every reflective candidate has

```text
(geometry_debt, realization_debt) in {0,1} x {0,1}.
```

The first coordinate records family/boundary/exit-path transport; the second
records class/categorical/Chow/cycle realization. A candidate with two debts
on one axis is not a permitted `(1,1)` square. Authority, direction,
coefficient, projectivity, and source hypotheses are never relaxed.

No type declaration proves the unrestricted Hodge conjecture.

> **Freeze evidence, not ontology.**
