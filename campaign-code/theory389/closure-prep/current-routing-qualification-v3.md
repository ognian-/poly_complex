# Closure helper v3 final input conventions

Use `finish_campaign_v3.py`; all stage names and the read-only default from the
original README remain. V1 and v2 sealed artifacts are preserved.

V3 retains the exact current-contract adjudication-note and coordinate routing
from v2. It corrects two documentary checks without changing the mathematical
scope or publication:

- Work evidence is an append-only manifest with the exact predecessor manifest
  pin plus the13 new work rows. Earlier rows are preserved through the parent;
  duplicating them in the new-row list is rejected. The actual published
  Theory389 manifest passes this check.
- The existing independent receipt is
  `campaign-code/theory389/review-publication/local-binding-review-v1.json`.
  It and the frozen root local decision are mandatory separate inputs, both
  checked by the exact conservation predicate and both pinned in the final
  validation. The earlier decision need not reference a future independent
  review. V2's contrary extra requirement is superseded prospectively.

`selfcheck_v3.py` passes60 bounded checks, including the duplicate-key regression,
all earlier routing/partition controls, wrong work parent, duplicate historical
rows, wrong work range and the independent later-review case. These are
engineering checks; no actual closure, authoritative write, commit, push, goal
completion or Theory390 opening is claimed.
