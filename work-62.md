# Work 62 — independent bounded `B3` census

Status: independently reviewed and accepted after payload-provenance repair.

This stage replaces the historical one-seed search with a complete finite
enumeration inside preregistered bounds.  It generates pure abstract
simplicial carriers without using moves, quotients them by all vertex
permutations, retains exactly the balls through Work 61's total recognizer,
enumerates every label assignment up to labelled isomorphism, and freezes the
result before any Work-63 connectivity graph is inspected.

Artifacts:

- `apoly/ball_census.py` — bounds, independent enumeration, exact
  canonicalization, recognition filter, semantic records, resource gates, and
  frozen digest;
- `experiments/exp77_ball_census.py` — 50 deterministic fail-fast checks,
  including a full reverse recount and independent NetworkX oracle;
- this work record.

No function from `apoly.completeness`, no seed, and no move generator is
imported by the census module.  This is an enumeration result, not a
connectivity result.

## 1. Preregistered first bounds

Before enumerating or inspecting any connectivity, Work 62 fixed:

```text
label alphabet              {-1,0,1,a,b}
used vertices               <= 5, with a pure tetrahedral minimum of 4
tetrahedra                   <= 4
signed-signature coeff l1   <= 6
memory ceiling              256 MiB traced Python allocations
raw carrier stop            1,000 subsets
raw label-assignment stop   20,000 assignments after carrier quotient
```

All integer fields reject booleans and nonintegral values.  The alphabet is an
exact ordered tuple with no repeated, Boolean, floating, or unknown token.
The variables `a,b` are independent exact SymPy symbols; `-1,0,1` retain the
project's signed-face semantics.

The coefficient bound is not a post hoc semantic filter.  At these carrier
bounds it is the sharp combinatorial boundary-triangle ceiling: the retained
one-through-four-tetrahedron balls have respectively `4,6,6,4` boundary
triangles, and coefficient `l1=6` is attained.

The first possible vertex increase would have

```text
C(6,4)=15 possible tetrahedra,
sum_(k=1)^4 C(15,k) * 5^6 = 30,312,500
```

as a conservative raw carrier/label upper estimate before unused-vertex,
incidence, isomorphism, or topology pruning.  This exceeds the preregistered
20,000 label stop by three orders of magnitude.  Therefore Work 62 stops at
five vertices and freezes that first complete cut for Work 63; it does not
raise the bound after seeing components.

## 2. Independent pure-carrier enumeration

For every `n=4,5`, form all four-subsets of `{0,...,n-1}` and enumerate every
nonempty facet subset with at most four tetrahedra.  The rules, in order, are:

1. count the raw subset against the stop threshold;
2. require every declared vertex to occur in a tetrahedron;
3. reject a triangle of incidence greater than two;
4. quotient the remaining pure complexes by a complete canonical key;
5. run the Work-46 exact local combinatorial-manifold gate;
6. call Work 61 `recognize_b3()`;
7. independently compare with pinned Regina `isBall()` and abort on any
   disagreement.

The unlabelled canonical key tries all `n!` vertex permutations and takes the
lexicographically least sorted tetrahedron tuple.  Thus equal keys explicitly
exhibit an isomorphism and every isomorphism appears among the permutations.
There is no graph hash, randomization, or heuristic canonical form in this
trust path.  Public normalization rejects wrong arity, repeated vertices,
duplicate facets, and Boolean/float vertex names instead of coercing them.

The exact carrier counts are:

| stage | count |
|---|---:|
| raw facet subsets | 31 |
| unused-vertex prunes | 5 |
| raw used-vertex candidates | 26 |
| isomorphism duplicates | 22 |
| canonical candidates | 4 |
| local-gate prunes | 0 |
| recognized nonballs | 0 |
| retained `B3` carriers | 4 |
| Work-61/direct-Regina disagreements | 0 |

The four representatives have:

| vertices | tetrahedra | boundary triangles |
|---:|---:|---:|
| 4 | 1 | 4 |
| 5 | 2 | 6 |
| 5 | 3 | 6 |
| 5 | 4 | 4 |

They are the one-, two-, three-, and four-facet balls inside boundary
`Delta^4`, with the last also the `1->4` subdivision of one tetrahedron.  This
description is reported after enumeration; it is not used to generate them.

## 3. Independent carrier oracle

Experiment 77 repeats the raw facet-subset loop outside
`apoly.ball_census`.  Instead of the lexicographic key, it builds a bipartite
vertex/tetrahedron incidence graph and groups the 26 retained raw balls using
NetworkX's exact colored graph-isomorphism search.  It independently obtains
four classes, and every canonical representative matches one oracle class.
The review strengthens this to all `26^2` raw-carrier pairs: equality of the
permutation key is equivalent to exact colored incidence-graph isomorphism.

The full module enumeration is also repeated in reverse vertex, tetrahedron,
facet-subset, carrier, and label-assignment order using lazy iterators rather
than materializing the full raw product before its resource checks.  It
reproduces the exact carrier tuple, all 1,470 labelled records, every pruning
count, and the same SHA-256 digest.

## 4. Complete labelled quotient

For each retained carrier with `n` vertices, Work 62 enumerates every one of
the `5^n` label assignments.  Across the four carriers this is exactly

```text
5^4 + 3*5^5 = 10,000
```

raw assignments.

`canonical_labelled_key()` again tries all `n!` vertex permutations.  The
candidate key contains both the labels in the new vertex order and the mapped
tetrahedron tuple.  It therefore quotients by precisely label-preserving
combinatorial isomorphism, even though the implementation ranges over all
permutations.  Arbitrary explicit relabelings reproduce the same key;
malformed label vectors, booleans, and non-permutations fail closed.

The orbit counts are:

| tetrahedra | labelled isomorphism classes |
|---:|---:|
| 1 | 70 |
| 2 | 525 |
| 3 | 525 |
| 4 | 350 |
| **total** | **1,470** |

There are 8,530 labelled isomorphism duplicates.  No record exceeds the
coefficient bound, so the exact `coefficient_bound_pruned=0` field remains in
the statistics instead of disappearing.  Records attain the maximum vertex
and tetrahedron bounds, coefficient `l1=6`, and all five distinct label
tokens.

Independently of the production key, the review enumerates each carrier's
complete automorphism group (orders `24,12,12,24`) and applies Burnside's
formula.  It obtains `70,525,525,350` orbits.  On every one of the 10,000 raw
assignments, production-key equality is equivalent to membership in the same
independently computed automorphism orbit.  Every vertex permutation of one
sample in each carrier class also preserves the complete key.

## 5. Exact signed signature and polynomial

For every labelled carrier, the module enumerates its actual boundary
triangles and computes:

```text
signed signature c_K,
Phi reconstructed coefficientwise from c_K,
Phi directly from the tetrahedral boundary evaluator,
coefficient l1 norm.
```

The two exact polynomial expressions must agree before the record is accepted.
The sparse zero polynomial is stored as the empty term tuple, never as a
spurious explicit zero coefficient.

The census contains:

```text
298 exact signed-signature fibres,
298 exact Phi fibres,
identical record partitions,
largest fibre size 366,
Phi=0 fibre size 366.
```

Negative signed coefficients occur, and complete cancellation occurs.  At
least one exact `Phi` fibre crosses different tetrahedron counts.  These are
semantic partitions only; Work 62 computes no edges or components inside
them.

The review reconstructs all 1,470 records directly from raw boundary-face
incidence without calling the production signature or `Phi` helpers.  It
agrees record by record on signed sparse coefficients, polynomial terms,
coefficient `l1`, and boundary count, and independently reproduces all 298
fibres and the 366-element zero fibre.  Sparse zero must be the empty tuple; a
self-hashed semantic replacement or explicit zero-coefficient term fails
payload replay.

## 6. Brute-force sub-bound recount

A fresh census with

```text
max vertices=4, max tetrahedra=1
```

enumerates all `5^4=625` assignments on the one-tetrahedron carrier and
obtains 70 labelled isomorphism classes.  Filtering the full census to four
vertices yields the identical set of 70 canonical keys.  This recount uses a
new enumeration rather than a cached prefix.

## 7. Resource and partial-result controls

Peak traced allocation was approximately:

```text
lex order      12.2 MiB
reverse order   2.1 MiB
```

both below the 256 MiB ceiling.  The peak is provenance, not part of the
canonical digest because allocator order may vary.

The experiment lowers each resource gate adversarially:

- a carrier stop of 30 aborts at the 31st raw subset;
- a label stop of 1 aborts on the second raw assignment;
- a one-byte memory ceiling aborts during carrier enumeration.

Every case raises and returns no `BallCensus`, so a partial result cannot be
mistaken for the frozen universe.  Only the literal preregistered bounds can
be passed with `freeze_for_work63=True`.

The review instruments the result constructor itself: carrier-stop,
lex-label-stop, reverse-label-stop, and memory-ceiling failures make zero
constructor calls.  Memory is checked before carrier enumeration and on every
raw label assignment; reverse enumeration no longer allocates the complete
assignment tuple ahead of those gates.

## 8. Frozen Work-63 handoff

The canonical payload contains the mathematical/resource bounds, all four
carrier tetrahedron lists and boundary counts, and all 1,470 canonical
label/signature/`Phi` records.  It excludes enumeration order, runtime, memory
peak, and connectivity data.  Its frozen digest is

```text
601c3a79e5201b9c5e19419315a9059512c07d2e7ec736b2c14fd10af37d1073
```

Work 63 must load exactly this universe.  A changed bound or changed record
causes `payload_verifies()` and the frozen-universe check to fail.  No
connectivity-component statistic is present; asking for one raises `KeyError`
in the regression.

`payload_verifies()` now replays more than the SHA-256 payload.  It reconstructs
each carrier's canonical form, Work-46 certificate, Work-61 ball decision and
direct comparison; reconstructs every labelled semantic record independently;
checks canonical ordering and uniqueness; requires the exact statistic schema
and all carrier/label conservation equations; and requires the literal frozen
statistics at the frozen bounds.  Runtime order and the nondeterministic peak
remain outside the digest, but their exact types and declared range are
checked.  Consequently digest-excluded metadata can no longer forge a frozen
universe.

## 9. Verification record

Run in the pinned `apoly` environment:

```text
python experiments/exp77_ball_census.py
exp77 summary: 50/50 checks passed

python experiments/exp76_global_recognition.py
exp76 summary: 71/71 checks passed

python experiments/exp75_recognition_backend.py
exp75 summary: 57/57 checks passed

python -m py_compile apoly/ball_census.py \
  experiments/exp77_ball_census.py
exit 0 (with PYTHONPYCACHEPREFIX outside the repository)
```

The experiment performs two full 10,000-assignment enumerations, the
independent incidence-graph oracle, and the fresh 625-assignment sub-bound
recount in one deterministic run.  It also exhausts the independent
automorphism-orbit quotient and reconstructs all semantics and the digest.

## 10. Proposed ledger disposition and nonclaims

After independent review, the exact Work-62 disposition is:

```text
ball-search.bounded-universe-classification: open -> open
```

The preregistered census prerequisite and semantic partition are computed, but
the record also quantifies over Work-63 move components.  Only Work 63 may
move the combined record to `computed`, with wording that distinguishes the
finite census from its induced/expanded-bound classification.

This stage does not prove connectivity of any `Phi` fibre, completeness of a
move family, unrestricted disconnection, global enumeration of all balls,
finite generation, ball-preserving completeness, or a polynomial intermediate
size bound.  It also does not infer anything from the historical one-seed BFS.

## 11. Independent adversarial review disposition

The 2026-08-14 review independently rederived the raw counts: 31 facet
subsets, five unused-vertex prunes, 26 used pure candidates, zero incidence or
local prunes, 22 isomorphism duplicates, and four classes.  Work 61 was
instrumented at the actual retention and frozen-payload replay boundaries;
each canonical candidate received the same literal `B3=true` answer.  The
separate NetworkX colored-incidence oracle and direct Regina comparison agree.
No seed exploration, move generator, NetworkX dependency, or Work-63
connectivity layer is imported by the census source.

One material provenance defect was found.  The SHA-256 mathematical payload
intentionally omits derived carrier metadata, derived record fields,
statistics, runtime order, and memory peak.  The original verifier did not
reconstruct most omitted fields.  Therefore a genuinely frozen census still
reported both `payload_verifies=True` and
`is_frozen_work62_universe=True` after changing carrier vertex/tetrahedron
counts and local kind, record coefficient/boundary counts, or a raw pruning
counter to `999`.  A changed signature/`Phi` or explicit zero term also passed
`payload_verifies()` if supplied with its matching self-hash.

The repaired verifier performs the independent carrier, semantic, statistic,
and exact-type replays described above while preserving the preregistered
payload and its digest
`601c3a79e5201b9c5e19419315a9059512c07d2e7ec736b2c14fd10af37d1073`.
All reproduced carrier, record, statistic, resource, semantic, sub-bound, and
digest splices now fail.  Duplicate facets, Boolean/float labels and
permutations, premature reverse-product allocation, and partial-result
constructor exposure were also closed or tested explicitly.

Disposition: Work 62 is accepted after repair as a complete finite census at
the preregistered first bounds.  The frozen Work-63 universe is exactly four
unlabelled carriers and 1,470 labelled classes in 298 exact semantic fibres.
The combined record remains deliberately open:

```text
ball-search.bounded-universe-classification: open -> open
```

Only Work 63 may classify the frozen move components and change that combined
record.  Nothing here asserts connectivity, unrestricted generation, or a
global ball enumeration.
