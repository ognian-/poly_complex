# Work2 Incidence and Twisted Descent Atlas

Status: Work 488 publication companion. Date: 2026-08-31.

## Frozen evidence

| datum | exact value |
|---|---|
| source commit | `a06cdf89ddd4526251a034eedc9ba3c3e2e5bf5e` |
| archive bytes | `9,196,940` |
| archive byte SHA-256 | `743345e2e3ce822c4b15ca985b45039eb4ceaa42c2688a115155eaaf1143003b` |
| semantic digest | `c14b727dd567b1c3d7251481a3fecc25f66fae56c35b807caf9c1553c9870dbb` |
| successful frozen builds | `1` |
| recurring replay | `false` |

The semantic archive contains 900 history vertices, 72 disjoint-erasure
edges, 436 compatible-choice edges, and 157 residual rows.  The named audit
payload preserves the history, transport, connector, slide, schema, proof,
certificate, and ordered stream evidence used to derive them.

## Actual incidence census

~~~text
vertices                         900
edges                            508
components                       392
cycle rank                         0
sources                          508
vertices both source and target    0
parallel edges                     0
families crossed by an edge        0
~~~

| component shape | count | size |
|---|---:|---:|
| isolated generation 0 | 10 | 1 |
| isolated generation 1 | 13 | 1 |
| isolated generation 2 residual | 157 | 1 |
| choice-1 | 10 | 2 |
| choice-2 | 45 | 3 |
| choice-3 | 94 | 4 |
| choice/erasure vee | 54 | 3 |
| erasure vee | 9 | 3 |

Every nontrivial component is a family-preserving height-one star.  The 157
residual rows are exactly the isolated generation-2 vertices.

## Nested descent

~~~text
900 presentations
    | 436 compatible-choice contractions
    v
464 choice classes
    | 72 disjoint-history contractions
    v
392 history components
~~~

| stage | \(C_0\) | \(C_1\) | \(H_0\) | \(H_1\) | reduced global \(H_0\) |
|---|---:|---:|---:|---:|---:|
| compatible choice | 900 | 436 | 464 | 0 | 463 |
| disjoint quotient | 464 | 72 | 392 | 0 | 391 |
| full incidence | 900 | 508 | 392 | 0 | 391 |

Choice-class sizes are `1:261, 2:64, 3:45, 4:94`.  The release-generation
profile changes from `0:19, 1:225, 2:220` after choice contraction to
`0:19, 1:216, 2:157` after history contraction.

## Universal history registry

After choice contraction:

| port kind | count | word |
|---|---:|---|
| history center | 392 | empty word |
| disjoint source | 72 | its distinct edge generator |

Hence

\[
\mathcal H=392\,1+\sum_{e\in E_{\mathrm{disjoint}}}e,
\]

with 73 normalized terms and total coefficient 464.  Generation, family,
ratio, and schema decorations are useful observers but do not reflect these
universal histories.

## Multiplicity registry

| role | operation | exact result |
|---|---|---|
| raw measure | sum inside fibers | total `182604` preserved |
| additive potential | `m(t)-m(s)` | positive on all 508 edges |
| unit transport | `m(t)/m(s)` | positive rational on all 508 edges |
| ordinary choice weight | require constancy | fails on all 203 nontrivial choice fibers |
| transported section | require `m(t)=g_e m(s)` | succeeds on all 508 edges |

Ratio profile:

| ratio | edges |
|---:|---:|
| `3/2` | 90 |
| `3` | 400 |
| `18/5` | 2 |
| `9` | 6 |
| `18` | 10 |

Measure pushforward equals transported center release on 180 singleton
components and differs on all 212 nontrivial components.  The 157 residual
singletons contribute raw measure `18156`.

## Twisted theorem registry

| carrier feature | obstruction after spanning-tree gauge |
|---|---|
| tree edge | none; transport gauges to identity |
| graph chord | fundamental-cycle holonomy |
| connected component | one root value fixed by its holonomy group |
| disconnected graph | one independent root value per component |
| 2-cell with attaching word `r` | relation `Hol(r)=1` |
| complete 2-skeleton | representation factors through `pi_1` |
| higher coherence | requires supplied higher incidence |

Exact boundary panels:

| panel | result |
|---|---|
| flat rational triangle | holonomy `1` |
| twisted rational triangle | holonomy `6/5` |
| alternate root | conjugate/inverse `5/6` in scalar panel |
| parallel edges `2,3` | multigraph-cycle holonomy `2/3` |
| `RP2`, ordinary `Q` coefficients | `(H2,H1,H0)=(0,0,1)` |
| `RP2`, sign local system | `(H2,H1,H0)=(1,0,0)` |

## Actual Work2 gauge

For component center `c`, the canonical root-normalized frame is

\[
b_v=m(v)/m(c).
\]

It gauges all 508 transports to identity, normalizes multiplicity to the
center value, and factors exactly through `900 -> 464 -> 392`.

~~~text
choice-frame digest       63c75dca2c84380137332505f476f4ebd33ab77417baa10b65d93ee489a25efc
full-frame digest         0d2800885558106add3ebe65143217e2ca83983abe22dd02b54a180714416cc3
choice release checksum   137169
full release checksum     124586
independent root releases 392
~~~

The checksums audit selected center values.  They are not global semantic
folds.

## Typed adapter registry

| lineage | transport port | nonreflection or admission boundary |
|---|---|---|
| formal action | additive cochain and exponentiated units | converse logarithm needs branch/domain data |
| EML | integer deck torsor for logarithmic branches | exponentiation forgets deck shifts |
| ETP | invertible proof comparisons | directed repairs need not be units |
| factorization | unit gauge, valuations, root permutations | product and valuation forget gauge/monodromy |
| Work2 | positive rational ratio | five ratios do not reflect 508 witness edges |
| fold | componentwise parallel release | disconnected roots do not canonically add |
| poly | incidence hosts all the above decorations | no decoration reconstructs omitted incidence |

## Attack and reopening registry

| rejected promotion | decisive evidence | legitimate reopening datum |
|---|---|---|
| archive digest alone proves provenance | audit-payload deletion can be resealed | independently joined named audit rows |
| every directed map is a local system | zero and reverse-mismatch panels | invertible maps with inverse law |
| one zero section kills holonomy | twisted triangle zero section | all root values extend or holonomy is trivial |
| ordinary acyclicity kills twisting | `RP2` sign local system | coefficient-aware twisted computation |
| measure equals transport release | differs on 212 components | explicit choice of release semantics |
| residue deletion is neutral | loses 157 classes and `18156` measure | typed productive-only restriction |
| coarse signature reflects history | actual archive collision | universal witness/word data |
| schemas are 2-cells | archive has no attaching-map field | versioned higher-incidence export |

## Incorporation decision

Promote the actual finite star carrier, its nested contractions, its
universal port histories, finite unit-transport holonomy, higher-cell
flatness criterion, and the distinction among measure, ordinary release,
and transported release.

Keep EML branches, ETP proof holonomy, factorization monodromy, and action
periods as typed adapters.  Keep continuum limits, nonunit directed systems,
analytic sheaves, hardware policy, and unrecorded Work2 higher incidence
outside the theorem.

## Preferred next frontier

Construct or export a finite example with actual 2-cell attaching maps and
enough cycles to compare ordinary and twisted descent.  Test the same
carrier under ETP, EML, factorization, and action adapters.  Do not retrofit
2-cells into the frozen Work2 graph from schema names.

> **Freeze evidence, not ontology.**
