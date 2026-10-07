# Waves 44/45 and OpenAI mathematics intake

This library makes the supplied papers searchable as source-scoped records.
It starts from poly_complex commit
`a9a5d3ba23cfb395bef1185120338beb2560cd44`. Neither `../poly-assist` nor
`../openai/math` is modified. The latter is pinned at
`adc7f1241b42e322a6451854ab7e4b4c146bf78a`.

The frozen inventory has **1,833 targets**: 1,111 distinct wave bases and
722 OpenAI manuscripts in 372 supplied families. The three acquisition
ledgers are `wave44-manifest.jsonl`, `wave45-manifest.jsonl` and
`wave-45-manifest.jsonl`. Their historical download statuses remain in
`wave-memberships.jsonl`; current availability is recorded separately.
`families.jsonl` retains the supplied problem grouping and dependency claims.
Companions remain distinct manuscripts without becoming independent evidence
for the same mathematical family.

Intake is complete: all **1,833 targets have published searchable readings**,
including **1,554 new bounded readings** and **279 reused readings**. There
are **1,479 advisory mechanism cards**, of which **132 are new**, with 28
new proposed atlas contacts. The 1,428 sources without cards remain searchable.
All new readings retain incomplete depth and explicit unread proof debt; the
144 structural/deep depth attestations are inherited reuse. Coverage,
deduplication, all 9,214 selected-source file pins, authority boundaries and
representative current-backend retrieval checks passed at closure.

Of the wave targets, 832 are new sources, 277 reuse identical selected source
bytes, and two retain the previous explicit version with an additional,
unversioned asset whose ordering is unresolved. `reuse-provenance.jsonl` pins
the previous canonical readings and mechanism heads. Adoption changes only
the assignment and reuse note, with revision lineage linked to the prior
library rather than inventing predecessors in this one. Historical reading
depth declarations are preserved; adoption is no new proof review.

The initial goal's provisional count of 276 unchanged sources and description
of `2609.26202v2` as new TeX were corrected by byte inspection: the apparent
version directory contains the identical previous PDF. Its directory alias
does not establish an arXiv version. Four assets mislabeled as TeX/source
archives are PDFs; the inventory retains explicit source exceptions and
pins any PDF text conversion. `2609.23884v2` and `2609.24001v1` remain the
selected versions; their new unversioned downloads remain separately unread.
Missing passive titles or includes remain explicit extraction debt.

The first bounded reads prioritize OpenAI families 032 and 001 and the waves'
Hodge, motives, cohomology, categorical and resolution papers. All remaining
targets are assigned in disjoint frozen batches. Readers select principal
claims, hypotheses and useful local proof moves, recording exactly what was
read and what remains unread. A paper with zero mechanism cards remains a
searchable catalogue and reading record. Partial publication never fabricates
receipts for the missing targets.

Mathematical claims are **source-asserted**. Mechanisms and atlas contacts are
advisory proposals, `automatic_promotions = 0` and `composable = false`.
The CM manuscript claims rational Betti Hodge classes are algebraic for
complex CM abelian varieties, including products and powers. Conditional
companions keep their own hypotheses. General classical Hodge remains open.
The supplied Lean catalogue says partial progress and unchecked review;
availability, family scope and manuscript listing are not kernel verification.
Family 032 has no supplied family-scope document or catalogue listing.
The family 001 rationality theorem is independent of CM Hodge; its
algebraic-specialization corollary uses that companion.

This intake changes retrieval and proposed contacts. It does not discharge
benchmark obligations or change native atlas/grammar constructions. The four
standing clients retain their existing results and open obligations. Deep
benchmark attacks, proof reconstruction, formalization and trajectory
training are deferred to ordinary mathematical work campaigns, in accordance
with the user's instruction to keep intake straightforward. No author code,
TeX build, Lean proof program or learned policy is run during extraction.

Use the shared reader schema and [instructions](../september-2026/reader-instructions.md),
substituting this library's root and the assigned immutable shard name.
Readers use nonpublishing validation; the main integrator publishes shards.
The namespaced OpenAI ID is `openai-math:FAMILY:MANUSCRIPT-DIRECTORY`;
arXiv version numbering does not apply to it.

```bash
python apoly/september_intake.py --root literature/october-2026-high-value coverage
python apoly/september_intake.py --root literature/october-2026-high-value index rebuild
python apoly/september_intake.py --root literature/october-2026-high-value papers "CM abelian varieties" --limit 5
python apoly/september_intake.py --root literature/october-2026-high-value paper 2609.26765
python apoly/september_intake.py --root literature/october-2026-high-value query "finite bar cup nilpotence" --limit 4
```

`paper ID` works directly from the pinned library. `papers QUERY` retrieves
catalogue entries and published summaries, including zero-card sources.
`query QUERY` retrieves only published mechanisms. The ignored `search.sqlite`
is disposable and must be rebuilt after new publications or backend changes;
ranking is lexical FTS5 BM25. Pending records and unread material remain
visible, and search hits never promote a source claim.
