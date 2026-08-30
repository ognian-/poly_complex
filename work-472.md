# Work 472 — frozen Work2 incidence excavation

Status: complete. Date: 2026-08-30.

## Outcome

The complete Work2 lineage through commit
`a06cdf89ddd4526251a034eedc9ba3c3e2e5bf5e` (`Work2 50`) contains the
**schema and reconstruction code** needed for a genuine history-incidence
object, but it does not contain the concrete rows themselves.

This was established by reading and parsing the frozen Git blobs only.  No
Work2 module was imported, no predecessor builder was called, and no old
experiment was replayed.

The three decisive transient record types are:

| record | count | role |
|---|---:|---|
| `HistoryReductionWitness` | 900 | history-vertex registry |
| `RelativeTransportWitness` | 593 | source/parent incidence and side status |
| `EndpointConnectorWitness` | 436 | compatible common-extension proof |

Their fields are unusually well chosen.  In particular, the transport rows
carry both `history_witness_index` and `parent_witness_index`, while connector
rows carry `history_witness_index`, the connector word, schema key, closure
flag, retained-edge flag, and digest.  Joining the latter back to the former
would recover the 436 source/target compatible-choice edges.

## What is frozen, and what is not

The committed ledger and prose freeze the aggregate graph:

~~~text
history vertices                 900
old disjoint-history edges        72
new compatible-choice edges      436
remaining composite-side rows    157
~~~

They also freeze the Work2-50 certificate digest

~~~text
b63ad8b558896216546330b37f98fff3d66c1c29c30cd644206aa030d2941d2b
~~~

and connector-stream digest

~~~text
41fe29641e013e68628f56c2c366eedae36d290184431e1fdff96fe8a245d467
~~~

But a digest is a commitment, not an invertible serialization.  The only
committed JSON files are a Lean dependency manifest and the theorem ledger;
the ledger has no row payload keys.  Experiment 249 obtains the concrete rows
by calling `_build_certificate`, and the three modules append their rows only
while their builders run.  Consequently the actual 900-vertex, 508-edge
incidence cannot be reconstructed from frozen rows without rebuilding the
lineage.

This is not evidence against the Work2 result.  It is a clean interface
boundary between a proved aggregate and a new use that requires its
incidence.

## Minimal exact export

One versioned artifact produced from the Work2-50 certificate is sufficient:

1. `format_version`, source commit, and certificate digest;
2. the 900 history vertices with index, generation, family, germ digests, and
   row digest;
3. the 72 disjoint edges with source, target, kind, and proof provenance;
4. the 436 compatible edges, joining connector rows to transport rows by
   `history_witness_index` and retaining the parent target, connector index,
   schema key, and row digest;
5. the 157 residual transport rows as an explicit open frontier.

For independent audit rather than mere semantic descent, the same archive
should additionally retain the complete history, transport, and connector
payloads plus their ordered stream digests.  This is an evidence export, not
a new framework or permanent storage ontology.

## Descent verdict

The Work2 descent gate is therefore

~~~text
requires-one-frozen-incidence-export
~~~

Work 473 will formalize what can already be descended from the aggregate
quotient and prove why no adapter can recover the missing edge placement from
counts and hashes alone.  It will also provide the exact consumer contract so
that a future one-time Work2 export can plug in without redesign.

~~~text
report  Coh_poly/work472-work2-incidence-excavation/v1
digest  f872c984c472fb4ad74c929e614bb2da1cf7147073c5dbf2440cb7858dfd8057
~~~

> **Freeze evidence, not ontology.**
