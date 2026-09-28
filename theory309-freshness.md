# Theory309 — publication-review freshness correction

The independent reviewer found a real defect in the first service boundary:
the original no-argument lru_cache could return a previously checked receiver
after its packet or producer changed. Correct current packet bytes and the
finite mathematical theorem were unaffected; a warm future execution was
not protected by the direct service's advertised checks.

The committed original service and packet are preserved. Current interfaces
now call theory309_selection_v2.py, which has no receiver cache, authenticates
one read of the reviewed packet against its fixed SHA256, and rechecks every
source/producer hash on each call. The interface dependency pins also name
the integral producer. Four regression tests compare v1/v2 outputs on valid
fixtures, reject warm source drift and forged packets, and isolate v2 from
the legacy cache. No user or mirrored source file is altered by the tests.

The original uncommitted local probe/test receipts are retained as
theory309-pre-freshness-native-probes.json and
theory309-pre-freshness-tests.json. They demonstrate the original frozen
bytes only, not current-source freshness. Uncommitted publication drafts
were regenerated with the corrected service and updated main adjudication;
no historical campaign manifest or committed mathematical evidence changed.
The corrected current receipts are theory309-native-probes.json,
theory309-tests.json and theory309-validation.json.
