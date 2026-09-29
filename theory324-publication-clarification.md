# Theory324 active metadata v2

Independent publication review caught an ambiguous guard after the v1 publisher
had completed: "keep graded acyclic pair" could wrongly suggest that the
diagonal pair is weight-graded acyclic. The proved statement is the opposite:
it is acyclic as an underlying complex and must remain for weight-graded
comparison. Active specification and mechanism contracts v2 spell this out.
The mathematical proof, code and native results were already correct.

The v1 atlas/grammar/coordinate publication, specification, contracts and manual
snapshot are preserved. Its exact publisher remains `apoly/theory324_publish.py`
with its original recorded digest. The explicit `theory324_publish_v2.py`
builds the active metadata revision from the same frozen Theory323 parent,
without concatenating both versions or counting their identical record IDs
twice. Active records/works retain the same identities; only the schema guard
and operational snapshot references change. This is versioned correction of
metadata, not retroactive rewriting of a theorem or deletion of evidence.

The maintained CLI reads the v2 atlas/grammar/coordinate paths from
`search-current.json` and supplies them explicitly to the frozen backend.
The bare backend `CURRENT` constant remains v1 to preserve its reviewed code
closure. Direct API callers must pass the current config's `data` explicitly.
CLI tests assert actual v2 data, not only the backend name. The manual's
resource-aware Sage launcher now invokes the guarded Theory324 CLI.

Earlier star-collision receipt v1 is likewise retained with exact draft prose
and code under `evidence/theory324-specialization-draft-v1.*`; active mathematical
receipt v2 includes the reviewed upper-tail hypothesis. No old result is erased.
All counts refer to the single active snapshot. `automatic_promotions=0`.
