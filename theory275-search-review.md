# Theory275 — independent review of positive content and ordered-role matching

Advisory implementation/evidence review at baseline
`ed4c5755048c9e8cfd70469de0dff74c7136ebdb`.
`automatic_promotions = 0`. Reviewed the first opt-in role/content driver,
the outcome-informed maximum-matching correction, their tests and designs,
and the relevant inherited V2/V3 candidate/repair machinery. No frozen
implementation or test was modified. No expensive atlas search was replayed.

## 1. Implementation findings

The repaired positive-token set is label/feature/route evidence, with labels
removed when masking is requested. Guard-only tokens are retained as
diagnostics, not added to required-content coverage. Candidate admissibility
requires at least one required positive token, not complete token coverage.
Role eligibility likewise means at least one positive role token; it does
not implement a mathematical source/target type checker. Both limitations
are explicit in the design.

The inherited `_repair` is unchanged. The override calls the parent
candidate construction and preserves existing forbidden records; the
content gate only adds a rejection. Authority and quantifier adapters stay
forbidden, receiver adapters remain directed, and the inherited cost and
coherence rules are not relaxed. The word `strict` continues to describe
axis admissibility, not proof or native construction. Missing native data
do not become supplied by a lexical match.

One inherited scope limit matters: `_repair` enforces the adapter-cost cap
per input record; `_candidate` sums those costs but has no separate generic
aggregate-cap rejection. The current deck has one cost-one adapter and
arity two, and every observed joined cost is at most the declared two.
Thus the frozen campaign budget is respected; no assertion of a general
aggregate-cost guard for arbitrary future decks is made.

Each overlay is eligible only in its predeclared primary role. Non-overlay
role reservations are computed before truncating each channel to its fixed
two-element budget. The new augmenting-path algorithm computes a
maximum-cardinality matching of ordered roles to distinct eligible records.
It can move an earlier flexible record to release a constrained later role;
the frozen greedy implementation cannot. A full matching is therefore kept
when it exists in the visible eligible universe. Infeasibility leaves a
`None` reservation and is not an obstruction theorem.

Joins retain their declared ordered role positions and reject reuse of a
single occurrence. They do not quotient (a,b) by (b,a). The same bounded
join enumerator reserves one available admissible all-non-overlay join
before applying the beam. This protects a real-record combination from
overlay crowding, but neither the matching nor that reservation is a native
constructor or an equation checker.

## 2. Independent checks

Command:

```text
python -m unittest discover -s apoly -p 'test_theory275_search*.py' -v
```

All 13 tests passed: five first-driver tests plus eight corrected-subclass
tests, the latter including inherited cases. These check denial-only fields,
distinct reserves, single overlay role, ordered pairs, hard authority and
quantifier axes, fixed question/budget shape, the greedy trap, infeasibility,
and role-order preservation. They are not 13 independent mathematical
training examples.

For a separate reconstruction, enumerated all 4,096 bipartite graphs on
three ordered roles and four records. For each graph, checked eligibility,
distinctness, and cardinality of `ordered_matching` against an independent
dynamic program over role index and used-record bitmask. All passed. The
dynamic-programming recurrence permits leaving the next role unassigned,
or assigning each eligible unused record and adding one, and takes the
maximum. Thus this check does not reuse the augmenting-path algorithm.
It is an exact bounded implementation check, not a universal proof of every
future search wrapper; the usual augmenting-path invariant explains the
maximum-cardinality result for the supplied finite pools.

Additional direct fixture checks confirmed:

- Masking labels rejects a row whose only required content is in its label
  and guards; the same unmasked positive label is accepted.
- A label containing `alpha is not supplied` is still positive-field token
  evidence. This deliberately demonstrates the documented absence of a
  general negation parser, rather than concealing it.
- A row with only `alpha` is admissible for required `alpha,beta` but retains
  `beta` as missing. No full-coverage or theorem credit is inferred.

## 3. Evidence chronology and comparison boundary

The two preflight failures were retained separately: first a missing query
name, then missing guard/residual fields in a negative adapter fixture.
Both occurred before search outcomes; their archived source versions and
successive freezes were not overwritten. The third preflight passed.

The first complete comparison used eight frozen questions and four arms:
inherited versus greedy-repaired, each with and without overlay. Its actual
invisible-probes overlay result exposed the greedy trap. The correction
was then explicitly frozen as **outcome-informed**, not as a fresh blind
evaluation or temporal holdout. It uses the same questions, requests,
adapters, atlas and numeric budgets. Sixteen unchanged inherited receipts
are reused by hash, and only sixteen matching-repaired arms are newly run.
The failed greedy outcome remains part of the evidence.

The companion JSON records the completed event checks and pins. No search
outcome from this review is a discovery of the seeded ingredients. The
named seeds are known inputs; authored overlay vocabulary is not an
independent new route. No atlas mutation, native checker execution, global
ranker default change, or automatic authority promotion is licensed.

Both completed event streams were checked without search replay: 32 first
comparison events and 32 corrected-comparison events, the latter consisting
of 16 exact inherited reuses and 16 new matching runs. Event-envelope hashes,
all 30 first-freeze and 34 matching-freeze file pins, equal paired requests
and adapters, zero native checker calls, and zero promotions matched.
Every reported reserve is distinct, non-overlay, and first in its role
pool; ordered joins retain distinct occurrences and existing hard rejections.

The actual invisible-probes overlay arm now retains the ordered
`t273-solid / t273-probes` combination. The enhanced-projective-probes
question still lacks a second role reservation and returns no repaired
all-atlas join. The existing-5882 regression still has missing 5882 content
in its repaired all-atlas joins; this is not an atlas absence certificate.
The group-trace question contacts the already named Bass–Serre ingredient,
not a newly discovered group/Mellin realization. These positive, negative,
and unresolved outcomes remain part of the comparison.

The final search narrative and four-card portfolio were also inspected.
They retain the missing tokens, receiver mismatches, failed greedy route,
and known-seed origins; they do not turn the later manual spectral branch
into a search-discovered theorem. Their pins are included in this review.

## 4. Verdict and residual limits

The corrected finite-pool role reservation implements the declared maximum-
cardinality policy and preserves the inherited authority boundary. The
metadata gate addresses guard-field leakage but not semantic negation
inside a positive field. It does not establish that two chosen mathematical
objects share a native receiver or that a proposed adapter exists.

The comparison supports a bounded retrieval-policy result only. Reopening
requires new typed content, native receiver evidence, or a prospectively
frozen change of visibility/budget. The outcome-informed policy receives
no holdout credit. Main-agent adjudication is still required for every
mathematical family, and all standing hard benchmark obligations are
unchanged by this implementation review.
