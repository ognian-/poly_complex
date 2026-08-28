# Work 267 — Tetrahedral Scheduling, Rewrite Coherence, and Extraction

Status: complete.

Date: 2026-08-28.

## 1. Scheduling stays symbolic

A four-phase tetrahedral schema over a `10^6 x 10^6` affine domain denotes

```text
1,000,000,000,000 points
4,000,000,000,000 virtual phase instances
```

without iterating any point.  Swapping the two spatial coordinates is an
exact involutive schedule transformation of determinant `-1`; it preserves
every local `presentation -> Q -> H -> K` dependence.  Reversing that phase
order does not.  Schedule is therefore realization data, but it is not free
to erase the semantic grading.

The two parenthesizations of the oriented four-face shell have the same
integer coefficient vector `(1,-1,1,-1)`.  No corresponding exact claim is
made for floating-point reassociation without an error certificate.

## 2. A genuine rewrite cube

Schedule interchange, coefficient projection, and finite restriction commute
pairwise in this bounded family.  Their six application orders reach one
semantic endpoint while retaining `Q/H/K` provenance.  The independence is
stored by one cube with cell counts

```text
(vertices, edges, faces, volumes) = (8,12,6,1),
```

not by declaring the six rewrite traces identical.  An orientation flip is
deliberately excluded unless a `K`-aware adapter is supplied.

## 3. Typing precedes cost

Five real projections were compared under compact and diagnostic costs.  The
eligible set contracts as the observation becomes stronger:

| requested observation | eligible representations |
|---|---|
| endpoint | all five |
| face `H` | `h-shell`, `formal-k`, `admitted-k` |
| formal `K` | `formal-k`, `admitted-k` |
| admitted `K` | `admitted-k` |

The cheapest endpoint is a collapsed macro, but it cannot answer an admitted
`K` query.  Cost selects only after the semantic type has filtered candidates;
it cannot manufacture missing coherence.  No hardware speedup or superiority
over e-graphs is claimed.

```text
report identifier  Coh_poly/work267-tetrahedral-schedule-rewrite-extraction/v1
report digest      8b1794ceaa19124e38490712701e1a67780225198b00c02e6d41c94d237dd863
source sha256      fa49dba321214d95eec6285fae9e5da02aaa09d0f39186180b274b2dabf1e516
```

> **Freeze evidence, not ontology.**
