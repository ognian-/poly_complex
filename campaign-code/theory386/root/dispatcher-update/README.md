# Current receiver qualification migration

The Theory386 analytic source audit finds that the ancillary parts of immutable
`t384-angular` and `t385-angular` belong to a depolarizing receiver, rather than
the original cyclic pinching with the same reference. Their scalar calculations
and finite matrix arithmetic remain historical evidence. Independent mathematical
review and root admission of the exact correction are still required.

`apoly/checked_source_service_qualified.py` uses registry schema
`CheckedSourceServiceRegistry-v2`, preserving every inherited service row.
The manifest additionally pins a root-admitted qualification document, with an
exact service-record hash for each required correction. Qualified invocations
retain historical checker output separately and partition current output into
unchanged scalar fields and separately scoped receiver fields. Discovery exposes
the current qualification alongside the historical contract. Neither path promotes
a result or constructs a missing receiver.

The historical dispatcher rejects the V2 current registry, so its old literal
command cannot silently ignore current qualifications. Frozen V1 configurations
and their pinned code remain historical entry points. The maintained manual must
use the new dispatcher for current service discovery/execution.

Seventeen synthetic tests cover actual subprocess execution, legacy rejection,
unadmitted/missing/duplicate/unknown/stale corrections, wrong version and hashes,
tampered evidence, guard rejection and preservation of unaffected output.
Actual admitted-service, discovery, changed-input and tamper tests remain required
in the fresh independent runtime review.

Publication uses `publication-prep/run_publication_v2.py`, whose serializer
selects the versioned callable/search entry points and requires the two root-admitted
receiver-qualification documents in the current configuration. The sealed V1 engineering
preparation remains historical evidence; no current alias has yet changed.

The related reviewed-record correction uses
`apoly/reviewed_frontier_qualified.py` and
`apoly/current_atlas_search_qualified.py`. Their current views expose the corrected
statement and guards, the preserved historical statement/guards, and the exact
root-admitted qualification bound to the historical record hash. The underlying
record bytes and native Source backend remain unchanged. The legacy reviewed
owner rejects the new configured entry point instead of ignoring the correction.
Seventeen synthetic search tests cover hash/identity/admission checks, detached
returned metadata, permanent rejection after mutation, and current-view behavior.
Full public current-config checks remain a fresh-runtime obligation.
