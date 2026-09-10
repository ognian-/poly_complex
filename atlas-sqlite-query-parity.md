# SQLite query and export parity

Status: exact derived-index test. Date: 2026-09-10.

A fresh temporary database is populated from the reconstructed parent-plus-
delta atlas. Frozen queries compare node ranks, edge kinds, route statuses,
operation frequencies, `OccurrenceFold` prefixes, unresolved incidence, and
ordered global frontiers against direct canonical traversals.

All five primary tables export their canonical payloads in absolute-ordinal
order and reproduce the corresponding atlas arrays exactly. Database
integrity and foreign-key checks are clean. The database is then deleted.

This validates SQLite as a query accelerator, not as a second source of
mathematical truth. New queries may improve visibility, but their answers
inherit—not manufacture—the authority of returned records.

> **Freeze evidence, not ontology.**
