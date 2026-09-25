# Theory259 corpus integration — skeptical review

Verdict: the integration is correct within its explicitly bounded,
source-scoped and finite-pilot authority. No blocker or mathematical promotion
was found. One input-validation guard is required before reusing the pilot as
a general admissible-cut checker.

This reviewer authored the earlier corpus advisory packet and now independently
checked the main integrator's implementation and claims. This is not a second
blind literature intake or an independent reconstruction of Ladkani's functor
or the higher-category dependencies. The mirror remained read-only. No frozen
coordinate packet, engine, atlas or grammar was modified.

## Reviewed pins

| Artifact | SHA256 |
|---|---|
| `theory259-corpus-integration.md` | `69fb0810ac61c4e9d799192066732a73392c6a287691c8977cc7bbd26896588d` |
| `apoly/theory259_corpus_pilot.py` | `f0c8e1aa9ffe35e803ab3ce0d3a9cbaa4baf9f581b3577267ad8ed7ba97b782a` |
| `adjudication/theory259/corpus-pilots-v1.json` | `cbf42f2b269e8ffebda3561a7eb3394ce0e580013f7df8e870f35cd6d8db9e40` |

The three primary-source hashes in the pilot receipt match the actual mirrored
files and the original advisory pins. In particular, Ascenzi's admissible-cut
definition/recognition argument at lines 22–114 and reversal at 124–159 agree
with the integration; Geiß's `MainThmDual` and unit/counit at lines 430–453
have the stated contravariant diagram and undercategory-colimit orientation.

## Mathematical and finite checks

The cut proof correctly uses lower-set separation at the target for uniqueness,
upper-set separation at the source for injectivity, and finiteness plus the
original order for surjectivity. Uniqueness gives composition. The code's
negative mixed relation and maximal-element reconstruction implement those
formulas. The retained labelled partition is essential. The source's derived
equivalence is not implemented by constructing this order alone, and the
integration correctly keeps that missing functor explicit.

Read-only calls, without executing the writing `build()` entry point, reproduce
the six-element receipt, verify reflexivity/antisymmetry/transitivity of both
orders, check the compatible bijections, and recover the two hostile guard
patterns `[true,false,true]` and `[true,true,false]`. A further bounded sweep
over 50 naturally labelled orders on one through four elements and all 706
partitions found 348 admitted cases; every admitted case passed reconstruction,
partial-order, bijectivity and composition checks. These are correlated finite
tests, not a proof for all finite posets.

For the arrow pilot, a square from `u:X0→X1` to `id_S` is exactly a map
`X1→S`, with the other component forced by composition. Thus returning `X1`
and unit `(u,id)` is correct. All five recorded Hom counts, including the
empty target, agree. The noninvertible unit is not mistaken for an equivalence.
The power-set example is a valid infinite preservation obstruction: the union
of power sets of initial finite subsets contains only finite subsets of `N`,
whereas `P(N)` contains `N`. Neither this argument nor the finite Hom counts
implements a condensed/solid or general infinity-categorical reflector.

## Nonblocking reuse guard

`cut(order,A,B)` verifies the partition and cut conditions, but does not first
verify that `order` is a finite partial order. For example,
`cut([[True,True],[True,True]], [], [0,1])` returns `admissible=true`, although
the input is not antisymmetric. The fixed published pilots satisfy the missing
precondition, so their results remain valid. Before exposing this helper as a
portable checker, validate square Boolean shape, reflexivity, antisymmetry and
transitivity, and test explicit bijectivity/composition; retain normal Python
assertion execution or replace assertions with non-optional checks.

All universal equivalence/reflector statements remain source-scoped, both
target adapters retain missing inputs, and all four standing clients retain
their hard gates. `automatic_promotions=0`.
