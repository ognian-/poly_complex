# Work 124 — typed dimension-indexed equational kernel

Work 124 begins the discovery-driven detour proposed in
`magma-per-dimension.md`.  It constructs a generic typed equational kernel,
one nondegenerate finite globular tower, exact theory-transport theorems, and
sharp controls.  It freezes the selected evidence without making its finite
fixtures the ontology.  Experiment 139 passes in ordinary and genuinely
fresh external caches with `230 PASS, 0 FAIL`, including `142` adversarial
checks; independent semantic and formal reviews pass after the repairs below.

The immutable campaign root is the full Work-123 commit

```text
94f3f619047176746d0155f31ec6dce429e13dbd
```

Historical Audit 4, Work 85/97, and Audit 8 bytes and statuses remain
unchanged.

## 1. Generic typed kernel

The executable kernel represents a finite many-sorted signature by ordered
sort and operation tuples.  An operation stores its typed inputs, result,
partiality, and one of five distinct roles:

```text
semantic-operation
boundary-structure
cell-composition
carrier-aggregation
chain-linearization
```

Terms are intrinsically checked against a variable context.  Total and
partial finite algebras use complete immutable extensional tables; evaluation
returns an explicit `DEFINED` or `UNDEFINED` result.  A guarded strong law is
satisfied only when the guard is nonempty and both terms evaluate to one
common value at every admitted valuation.  Thus two undefined sides never
pass merely because optional results compare equal.

Lean supplies the corresponding generic finite signatures, typed contexts
and terms, substitution/evaluation theorem, total and partial algebras,
laws, theories, and strong guarded satisfaction.  It proves both the
all-valuations/guard equivalence and a literal undefined-on-both-sides
rejection.  Python and Lean both admit the honest zero-operation signature.

`Law.scope` is evidence/model metadata, not a syntactic law coordinate.
The future Work-125 node key is the typed variable context and two terms;
general, finite, bounded, local, and tower-relative scopes belong on evidence
about implications.

## 2. Literal rank and operation separation

The four required rank kinds are distinct constructors:

```text
geometric
rewrite
representation
chain-linearization
```

All four `RankRef(kind, 1)` values remain pairwise unequal.  The selected
tower's binary operations are semantic operations.  The separate partial
category tags `src` and `tgt` as boundary structure and `id` and `comp` as
cell composition.  Neither is carrier aggregation or chain linearization.

The predecessor boundary is explicit.  Work 92 raw AC terms and equation
paths are not the new generic typed terms and laws.  Work 120 typed two-cells
and quotient equality are not operation evaluation or satisfaction; Work 126
owns a future compiler.  Work 123's `D2` and `D3` have
`chain-linearization` rank and are not globular source/target maps.  `Phi` is
carrier aggregation and is absent from Work 124.

## 3. Partial many-sorted fixture

The exact two-object category fixture has sorts `O` and `A`, with

```text
src,tgt : A -> O
id      : O -> A
comp    : A x A ⇀ A.
```

Its two objects and four arrows give eight defined and eight undefined
composition rows.  All 16 composable arrow triples satisfy guarded
associativity, and left and right identity are strongly defined for every
arrow.  A reflexive-looking `comp(f,g) = comp(f,g)` law fails globally on
noncomposable pairs, demonstrating that undefined/undefined is not evidence.

## 4. Nondegenerate three-level tower

The selected total-magma tower is

```text
A0 = F2       size 2
A1 = F2^3     size 8
A2 = F2^4     size 16
```

with coordinatewise XOR and

```text
s1(a,b,p)   = a             t1(a,b,p)   = b
s2(a,b,p,q) = (a,b,p)       t2(a,b,p,q) = (a,b,q).
```

All four boundaries are homomorphisms and surjective, none is injective, and
the two globularity equations hold.  The exhaustive frozen recount is:

```text
operation rows                    324
boundary rows                      48
homomorphism input pairs          640
globularity component equalities   32
s1/t1 disagreements                 4
s2/t2 disagreements                 8
```

The generic tower verifier still accepts other internally valid towers.  The
aggregate report binds the actual nested child digests to the exact selected
XOR panel, so a valid alternative such as an XNOR tower cannot impersonate
this evidence cut.

## 5. Exact theory transport

For same-signature total homomorphisms, Lean proves:

1. satisfaction on valuations in the exact homomorphic image;
2. whole-target descent under componentwise surjectivity;
3. reflection from target to source under componentwise injectivity; and
4. satisfaction and theory equivalence under a componentwise isomorphism.

The globular-tower interface exposes source- and target-boundary image
transport and whole-theory descent under the same surjectivity hypothesis.
The executable suite retains eight exact rows: four theorem directions and
four sharp controls.

```text
missing surjectivity    singleton -> two-element left-zero magma
missing injectivity     left-zero collapse -> singleton
missing homomorphism    XOR -> left-zero carrier bijection
missing domain square   undefined singleton -> defined singleton
```

The last map is injective and forward-preserving only vacuously.  The target
strongly satisfies idempotence while the source does not, so partial
reflection requires preservation of definedness, not merely forward
operation preservation.

## 6. Term-valued interpretation

The selected source operation is Boolean OR.  Its target basis has `not` and
`and`, and the exact four-node template is

```text
not(and(not x, not y)).
```

All four evaluator-square inputs agree in definedness and value.  Translated
idempotence, commutativity, and associativity cover `2 + 4 + 8 = 14`
valuations.  An `and`-only interpretation disagrees at two inputs, while a
partial target missing one `and` row gives exactly one definedness mismatch.

Lean proves evaluation commutation, satisfaction on mapped valuations,
whole-target descent under componentwise surjectivity, reflection under
componentwise injectivity, and the bijective satisfaction equivalence.  A
typed interpretation by itself is not evidence: the evaluator square is an
explicit hypothesis.

## 7. Formal and release surface

`EnvLean/DimensionalEquational.lean` rebuilds alone into an initially absent
target with warnings as errors.  Its 19 printed declarations use only exact
subsets of `propext`, `Classical.choice`, and `Quot.sound`; the source has no
`sorry`, `admit`, custom axiom, `unsafe`, explicit `opaque` or `partial`,
`native_decide`, or `sorryAx` escape.

The Python report has six selected child commitments: the two signatures,
partial-category algebra, tower, transport suite, and interpretation.  Every
digest-bearing surface checks exact outer types, release configuration, and
live pins before cache acceptance.  The gate attacks construction errors,
wrong directions and hypotheses, `bool`/`int` confusion, tuple/list and
subclass confusion, re-signed alternatives, warm-cache mutation, cache
poisoning, stale or malformed hashes, source drift, and pin I/O failure.

## 8. Source and digest commitments

```text
apoly/dimensional_equational.py
  265fc7491d53f25268059171a99be827cc69dc7e1e6e16635dc545a274bcc4bf
env-lean/EnvLean/DimensionalEquational.lean
  62e1388bb0f47b79da3650d14fdfa6d56c460c816908dc129c7778f746c2e374
experiments/exp139_dimensional_equational.py
  1fc0df4b4ed304106b104a140caae43fc79f721db7aee022852eb220f501c5f1
```

```text
magma signature
  73a5117b661e106b562221836b2a8ee4fb3bcfb64fd59bf6b8a34f3aabfdd6e8
partial-category signature
  7548ac49791d72ff84608ba693cec488016ec34b6e0cc71ce82fbb5194193a57
partial-category algebra
  6f8541f40385d097f9b3d94f0214db6ac8b18103d0da720381c38515f658b933
XOR tower
  e1e66b50e63da917647be776b3d77de6a78f7df11bffceea7aadccb7c5ca934b
transport suite
  da96cf16abb9e6714f8967c608e74dcfec817f3f8ce22adff8213bf1f8fcc4c5
interpretation
  77ed2fcd7416e68efa42ac08a943e39b75f7f216e863335980b8fb5f26291515
aggregate report
  cd77ae63671f7ef36add4024371fff0a7b648105865e3a055c6d3701e5a47105
```

## 9. Review cycle and repaired blockers

1. The first formal partial-law definition allowed two undefined sides to
   share a domain without a value, and its first repair allowed an empty guard
   vacuously.  Strong satisfaction now requires a nonempty guard and one
   common defined value at every admitted valuation in both implementations.
2. Python initially rejected zero-operation signatures although Lean used an
   empty signature for sharp controls.  The generic executable signature now
   admits the same honest case.
3. The partial category initially tagged composition as a semantic operation.
   Boundary structure and cell composition now have separate literal roles.
4. The selected interpretation certificate initially admitted a reordered
   but extensionally equal De Morgan term.  It now binds the exact selected
   template while the generic interpretation type remains open.
5. The aggregate report compared its selected digest tuple to factories but
   not to its actual nested children.  It now requires both equalities and
   rejects a re-signed valid alternative tower.
6. The live Lean SHA constant was initially only shape-checked and was not
   equated to its frozen pin row before cache acceptance.  The release
   boundary now binds the exact final hash and row, and Experiment 139 freezes
   the mutation.
7. The first static gate rejected predecessor names even when they occurred
   only in source-pin strings.  The final gate parses imports structurally.
8. The initial ledger risked treating EML as a prerequisite for alternative
   bases and putting interpretation at rewrite rank one.  They are now sibling
   candidates, and the evaluator-square result is at representation rank one
   but rewrite rank zero.

## 10. Exact nonclaims and Work-125 handoff

Work 124 computes no implication graph.  It constructs no ordinary
derivation, comparison cell, EML compiler, alternative-basis search,
group-per-dimension model, rank-skip repair, phantom pair, geometric
realization, chain reconstruction, `Phi` theorem, or Work-97 reconnection.
It does not change any historical audit status.

Work 125 may now key a small law panel by syntax, enumerate exact finite
models and compatible towers, and store scope on evidence edges.  It must
separate general, finite, bounded, local, and tower-relative conclusions and
retain derivations or countermodels/countertowers.  A curated comparison with
primary ETP definitions is a cross-check, not a claim to reproduce its full
graph.
