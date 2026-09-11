# Theory 118 type and variance contract

Status: prospectively frozen before native calculation.
Date: 2026-09-11.

The common target notation `CoeffCarrier` denotes a typed family, not one
category.  Every construction preserves independent source and target
variance, and every unresolved adapter debt remains visible.

## Carrier types

The campaign admits the following distinct sorts.

```text
NativeArrow(U,V;D)                 independently based source and target
GraphCarrier(D)                    graph subobject in U direct-sum V
MarkedCokernel(D)                  selected quotient with induced action
SquareZeroCoefficient(R,Q)         augmented algebra R direct-sum Q
LacedCoefficient(C,M)              category with a declared coefficient bimodule
CyclicWord(C,M;n)                  addressed length-n coefficient word
Shadow(C,M)                        trace/shadow object in a named target
CyclotomicLift(X,phi)              shadow plus supplied Frobenius data

IncidenceCategory(I)               addressed face category with ordered ports
CoefficientDiagram(I,C;F)          covariant or contravariant diagram, explicitly tagged
DerivedCube(F)                     signed chain-level incidence object
TotalizedDiagram(Tot_I,F)          result of a named limit/colimit/realization
ComparisonCone(kappa)              loss of a displayed comparison map

ProTower(C_r,tau_r)                objects together with transition maps
BarStage(B_n)                      finite skeletal stage with augmentation history
NoncompactBar(colim B_n)           colimit in a named presentable receiver

GuardDebt(g,path)                  one failed hypothesis retained as data
AdapterDebt(S,T,path)              one unconstructed S-to-T interface
PartialObserverFingerprint         agreeing and first-separating observers
```

No two entries are synonyms.  A rule may connect them only by a displayed
map with guards and evidence.

## Presentation variance

For a native arrow `D:U -> V`, a change of presentation is

\[
 D\longmapsto g_VDg_U^{-1},
 \qquad (g_U,g_V)\in GL(U)\times GL(V).
\]

Its graph is transported by `g_U direct-sum g_V`; its cokernel receives the
induced target map.  A self-endomorphism trace is only conjugation-invariant
and is not a well-typed observer of this action without an additional
identification `U ~= V`.  Such a choice must be a marked field, never an
implicit coercion.

## Incidence variance

An incidence arrow may carry restriction, extension, quotient, or
coefficient transport.  The diagram therefore records one of:

```text
covariant        face inclusion induces forward transport
contravariant    face inclusion induces restriction
mixed/double     horizontal and vertical variances are independent
```

`Tot` records whether it is a colimit, limit, homotopy (co)limit, chain
totalization, or finite alternating fold.  A Cech-looking cube does not
select variance by appearance.

## Comparison variance

The prospective comparison

\[
 \kappa_I:\operatorname{Tot}_I\operatorname{Shadow}(F)
 \longrightarrow
 \operatorname{Shadow}(\operatorname{Tot}_IF)
\]

exists only after the source and target functors are defined.  Reversing it
requires a separate unit, counit, or duality theorem.  Its cone, fibre, or
failure-to-construct record has the same source/target orientation.

## Relative ranks

```text
rank 0   selected branch or coefficient object
rank 1   transport/attachment arrow
rank 2   pairwise comparison or intersection object
rank 3   triple residual, cube filler, or comparison-of-totalizations
rank 4   coherence among restriction, shadow, and totalization
```

These are interface-relative ranks.  They coexist with geometric dimension,
chain degree, observer resolution, pro stage, bar length, and search-debt
count.  Arity never determines rank.

## Search debts

A `GuardDebt` or `AdapterDebt` is a search-only edge.  It cannot be composed
as though its condition were discharged.  Later route suffixes may be stored
for visibility, but every suffix retains the debt and cannot acquire greater
authority than `heuristic-only`.  Native construction may discharge, refine,
or split the debt; search cannot.

> **Freeze evidence, not ontology.**
