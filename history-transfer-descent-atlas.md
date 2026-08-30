# History–Transfer Descent Atlas

Status: Work 477 publication companion. Date: 2026-08-30.

## Core diagram

~~~text
choice-enriched history presentations  C = direct sum C_*(K_h;Q)
                    | p       ^ i
                    v         |
free typed history basis               Q[H] / N<E>
                    | observer / refinement / presentation adapter
                    v
Boolean | tropical | weighted | complex | formal action | hardware policy
~~~

The first arrow quotients declared redundant choices inside one history.  It
does not add all choice vertices.  The second arrow specializes or changes
the retained histories.  These operations commute only under their stated
types.

## Universal history registry

For the two-route carrier:

\[
\mathcal H=\texttt{sa.at}+\texttt{sb.bt}.
\]

| Observer | Value | Sees deletion of route two? | Information forgotten |
|---|---:|---:|---|
| universal `N<E>` | two words | yes | none of order/multiplicity |
| Boolean | `true` | no | multiplicity, weight, nonminimal routes |
| tropical | `2` | no | nonminimal routes and multiplicity |
| rational weight | `1` | yes | word provenance |
| complex amplitude | `0` | yes | support can cancel |
| formal action | `q^2+q^3` | yes | edge-level word after action projection |

## Presentation theorem registry

Let `R:m x n`, `S:n x m`, `A=RS`, and `B=SR`.

| Coefficient setting | Preserved datum | Exact boundary |
|---|---|---|
| arbitrary semiring/free words | cyclic class of closed histories | literal rooted traces may differ |
| cyclic trace target | traced positive powers | target must identify cyclic rotation |
| commutative semiring | `tr(A^k)=tr(B^k)` | no determinant implied |
| commutative ring | `det(I-tA)=det(I-tB)` | determinant/zeta requires subtraction |
| noncommutative matrices | cyclic trace only | `RS` and `SR` can be unequal |

Exact review census:

~~~text
symbolic histories k=1,2,3             6,36,216
binary rectangular pairs                    4,096
natural/Boolean/tropical trace checks       49,152
determinant polynomial checks                4,096
failures                                         0
~~~

## Refinement registry

| Refinement | Universal image | Observer consequence |
|---|---|---|
| deterministic subdivision `e -> fg` | one fine word | exact cylindrical equality |
| branch refinement `e -> f+g` | two fine words | observer-dependent effective weight |
| projection `f,g -> e` | `2e` | multiplicity retained |
| composed refinements | substituted words | strict associativity |
| state split `RS/SR` | cyclic closed-word match | not based open-path equality |
| edge subdivision under fixed horizon | length `1 -> 2` | grading must be transported |

## Formal action registry

| Datum | Law | Status |
|---|---|---|
| fixed-length kernel | `K_(m+n)=K_m K_n` | exact finite |
| deterministic action subdivision | actions add | exact finite |
| coboundary shift | `K'_(x,y)=q^(f(y)-f(x)) K_(x,y)` | exact open-boundary law |
| closed cycle | telescoping potential | invariant |
| branch elimination | `q^2+q^3` | not one local action |
| effective logarithm | log of a sum | guarded EML port only |
| continuum integral | measure/limit/regularization | absent |

## Choice-versus-history registry

| Layer | What is counted | Operation |
|---|---|---|
| choice fiber `K_h` | presentations/proofs of one history | contract when reduced rational homology vanishes |
| free history basis | distinct ordered histories | retain each basis vector |
| coefficient observer | weights of histories | sum/multiply in declared target |
| extraction policy | physical realization | optimize after semantic equivalence |

Exact three-history panel:

~~~text
actions                      2,3,2
choice-fiber sizes           3,2,1
correct quotient/release     2q^2+q^3
incorrect vertex sum         4q^2+2q^3
~~~

An edge joining action-two and action-three fibers is rejected by the action
cochain.  An edge joining two distinct action-two histories passes that one
shadow but is rejected by the universal history label.

## Work2 export registry

| Frozen datum | Count/status | Descent use |
|---|---:|---|
| `HistoryReductionWitness` schema | 900 transient rows | vertex registry |
| `RelativeTransportWitness` schema | 593 transient rows | source/parent join |
| `EndpointConnectorWitness` schema | 436 transient rows | compatible proof edge |
| disjoint-history aggregate | 72 edges | known count only |
| compatible aggregate | 436 edges | known count only |
| composite-side residue | 157 rows | open frontier |
| concrete serialized incidence | absent | blocks global fold |

Minimal semantic archive:

~~~text
format_version,
source_commit,
certificate_digest,
connector_stream_digest,
vertices,
edges,
residual_rows.
~~~

For audit, retain the full history, transport, and connector payloads and
their ordered stream digests.  This is a one-time evidence export, not a new
runtime ontology.

## Aggregate non-reconstruction witness

Two generation-graded DAGs share:

~~~text
6 vertices,
4 edges,
2 components,
the same generation counts,
the same edge-kind counts,
the same generation-pair counts.
~~~

One has maximum indegree one and the other two.  At one selected port pair
their free histories are `0` and `e1 e2`.  Aggregate graph statistics and a
stream digest therefore cannot replace source/target rows.

## Adversarial boundary registry

| Separation | Witness | Required type |
|---|---|---|
| support / multiplicity | Boolean coefficient one equals coefficient two | universal natural coefficients |
| support / amplitude | `1 + (-1) = 0` | support and amplitude views |
| order / cyclic order | `rs != sr`, cyclic traces agree | rooted or cyclic history type |
| exact / IEEE | two associations of `1e16,-1e16,1` differ | execution/error semantics |
| Laurent / truncated | discarded `q^3` returns after `q^-2` | compatible filtration |
| finite / infinite | partial sums diverge or oscillate | topology/completion/summability |
| weight / probability | `3/4+3/4=3/2` | normalization/measure |
| semantics / policy | CPU and GPU choose different representatives | target cost model |

## Lineage map

| Lineage | Position in the descent diagram | New reusable strength |
|---|---|---|
| poly | geometric incidence carrier | can host words, fibers, substitutions, and boundary data together |
| ETP | proof-resolution fiber | higher cells remove declared ambiguity degree by degree |
| EML | elementary macro/observer chart | uniform evaluation and a precise guarded log-sum port |
| factorization | presentation change | rectangular interfaces compare state and edge histories |
| Work2 | concrete higher-choice source | local `V` cells fit the choice theorem; global consumer is ready |
| fold/HDAG | release architecture | separates choice kernel from retained history kernel |
| object-per-dimension | degree organization | histories, comparisons, and coherences occupy distinct levels |
| action/path | coefficient specialization | time slicing and gauge meet cellular cohomology |

## Incorporation decision

Promote into the common toolkit:

~~~text
free finite history polynomial N<E>,
fiberwise stable-choice/history factorization,
tiered rectangular RS/SR theorem,
finite history-substitution refinement,
formal Laurent action and gauge law,
versioned Work2 incidence consumer,
typed attack boundaries.
~~~

Retain as open adapters:

~~~text
actual Work2 incidence export and global homology,
twisted/local-system choice contraction,
EML log-sum branch semantics,
infinite or continuum history completion,
IEEE/error-certified extraction,
hardware policy optimization.
~~~

## Preferred next frontier

The immediate evidence move is to emit `work2-history-incidence-v1.json`
once from the frozen Work2-50 certificate and apply the finished consumer.

The strongest mathematical successor is a twisted choice-transfer theorem:
replace literal fiberwise constant weights by a local system, test cycle
holonomy, and determine when the stable-choice contraction descends after a
choice of trivialization.  This directly connects Work2 loops, EML branch
transport, action coboundaries, and ETP proof holonomy without freezing them
as one ontology.

> **Freeze evidence, not ontology.**
