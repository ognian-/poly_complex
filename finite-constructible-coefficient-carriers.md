# Finite constructible coefficient carriers

Status: established at Work 2185.

## 1. Typed diagram category

For a fixed finite cell or exit poset `P` and coefficient category `A`, a
constructible coefficient carrier is a functor with a declared variance.
In the cellular sheaf convention used here, every face incidence
`sigma<=tau` carries a map `F(sigma)->F(tau)`; a cosheaf reverses it.  A
morphism `eta:F->G` is an objectwise map satisfying

`eta_tau F(sigma<=tau) = G(sigma<=tau) eta_sigma`.

The carrier stores `(P, variance, stalks, incidence maps, morphisms)`.  Direct
sums and kernels/cokernels are computed objectwise only after naturality has
been checked.  Merely listing stalk dimensions is not a constructible object.

## 2. Interval laboratory

Let `P={L,R<e}`.  Over `F3`, compare the constant rank-one sheaf `K`, whose
two incidence maps are identity, with the rank-one diagram `Z`, whose maps
are zero.  They have identical stalk dimensions but are not isomorphic.

Exact enumeration gives:

| natural transformations | count | natural isomorphisms |
|---|---:|---:|
| `K -> K` | 3 | 2 |
| `K -> Z` | 9 | 0 |
| `Z -> K` | 3 | 0 |
| `Z -> Z` | 27 | 8 |

The asymmetric counts are a variance-sensitive signature of the incidence
maps.  Composition of every enumerated natural pair remains natural.

## 3. Consequence and boundary

The finite constructible carrier supplies an honest category for the next
derived and exit-path steps.  It also sharpens the earlier “same stalk rank”
warning: the missing datum is the naturality-constrained representation of
the incidence category.  This finite functor category is not asserted to be
the full constructible derived category of an arbitrary stratified space;
that needs a realization/exit-path hypothesis.

