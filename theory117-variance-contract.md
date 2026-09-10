# Theory 117 type and variance contract

Status: prospectively frozen before native computation.
Date: 2026-09-10.

## Presentation types

| type | datum | native equivalence |
|---|---|---|
| `MarkedSmithVector` | ordered tuple `(a_1,...,a_r)` with named ports | port-preserving equality |
| `LatticeArrow` | injection `i:L -> P` of finite free `R`-modules | independent source/target isomorphisms making the square commute |
| `Endomorphism` | pair `(P,f:P->P)` | conjugacy |
| `NilpotentModule` | finite-length `Q[t]`-module `(Q,T)` | intertwining module isomorphism |
| `SquareZeroExtension` | augmented algebra `R direct-sum Q` with `Q^2=0` | augmented-algebra isomorphism |
| `TwistedEndomorphism` | `f:P -> M tensor_A P` | dualizable-module and bimodule-compatible equivalence |

The independent left/right action

\[
D\longmapsto UDV,\qquad U,V\in\operatorname{GL}_r(R),
\]

is not conjugation. Any adapter from `LatticeArrow` to `Endomorphism` must
carry a chosen identification of source and target or prove independence
from that choice.

A twisted endomorphism has coefficient-bimodule data in addition to its
underlying map. A pro-object includes its indexing category and transition
maps, not merely an eventual inverse limit.

## Derived and categorical types

| type | source/target discipline |
|---|---|
| `CoherentHistory` | coherent objects together with a named morphism or exact triangle |
| `SmallDGPair` | a small DG category `A` and full DG subcategory `B` |
| `DGQuotient` | the Drinfeld quotient `A/B` with functors killing `B` |
| `SupportedReceiver` | a category plus an explicitly named supported kernel |
| `CurvedFactorization` | coherent base `X`, potential `W`, and a curved object with `d^2=W` |
| `DerivedSecondKind` | absolute, coderived, or contraderived quotient with its chosen acyclic class |
| `ProObject` | inverse system and transition maps, not a single limit object |
| `BigradedReceiver` | object with separately addressable formal and homological degrees |

## Variance ledger

- `HH`, `THH`, `TR`, `TC`, and localizing invariants receive actual
  functors, spectral functors, or source-native coefficient data.
- A Toën-style bimodule is a typed correspondence and composes by derived
  tensor; it does not silently become a functor of every variance.
- A DG quotient is covariantly universal for DG functors annihilating the
  killed subcategory, subject to its homotopical formulation.
- Restriction to an open is not interchangeable with completion at a closed
  set.
- Base change of a curved factorization changes coefficient ring and
  potential and must preserve `d^2=W`.
- A morphism of inverse systems includes a cofinal indexing choice and
  transition compatibility.

## Filtration ranks

Rees depth, HKR degree, Nygaard degree, bar degree, Tor degree, and pro stage
are distinct sorts. A comparison cell records direction, convergence and
completeness hypotheses, and information loss.

## Rejection rule

An ill-typed arrow is recorded as an obstruction edge. The campaign does not
repair it by changing source object, coefficient regime, or equivalence
relation without marking that change as a new adapter.

> **Freeze evidence, not ontology.**
