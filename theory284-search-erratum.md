# Theory284 — source-role pin gate correction, without changing frozen results

The independent Hodge/cycle reviewer found that the opt-in v1 manual-role
gate could accept a nonempty pointer lacking both digests when a supplied
review also lacked them: Python compared `None == None`. It never created
a native binding, but it violated the stated mandatory-address contract.

The frozen four real role occurrences contain both pins and all four were
rejected for applicability, so the recorded search result and zero-binding
verdict do not change. Original code, attempts, reviews and hashes remain.

Use `apoly/theory284_search_v2.py:source_role` for future attestation checks.
It requires both source and payload SHA256 strings before comparing the
manual review. Its driver and Gamma recurrence helper are unchanged imports;
no new rankings or discovery claims are attached to this repair. New tests
retain the exact original failure, reject absent/malformed hashes and retain
the distinction between scoped attestation and native realization. The
independent reviewer checks this correction before publication.

This is a concrete authority-gate defect discovered by cross-review, not an
excuse to replay the historical atlas. `automatic_promotions=0` throughout.
