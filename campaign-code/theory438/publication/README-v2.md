# Theory438 additive publication preparation v2

Use `publish_admitted_v2.py`, `manual-input-v2.md` and
`admission-template-v2.json` for the pending mathematical publication. The exact
additive packet is pinned by `preparation-receipt-v2.json`. All v1 files remain
unchanged, including the four service bindings, executable wrapper, specifications,
author validation and independent wrapper review. No mathematical or service
constructor changed; those checks were not replayed.

The mathematical baseline remains `theory437-search-current-v2.json`, with4351
reviewed records and435 checked services. The runtime template is now exactly
`theory438-search-policy-v2.json` (SHA-256
`68b27df98942f58a2d97edbd67319ef5d8c4de9f87d2af5bea63ca6322344571`).
It changes only preparation-helper/recipe and migration metadata from policyv1.
The corrected helper removes an inherited private-review marker from a newly
prepared view and records its directly reused source configuration hash. Old
views and evidence are preserved.

Root's actual publication admission additionally supplies
`policy_metadata_admission`, pinned to
`campaign-code/theory438/root/policy-metadata-admission-v2.json`. The builder checks
its root authority, exact integer zero, policy configuration, helper and prior
configuration pins, and verifies the final policy runtime and preparation-review
pins. The staged configuration retains both root migration and metadata
admissions. A completed policy-runtime review does not certify the upcoming
mathematical438 configuration: that verification remains explicitly pending.

```sh
python3 -B campaign-code/theory438/publication/publish_admitted_v2.py \
  --admission campaign-code/theory438/root/publication-admission-v1.json --version 1
```

Only the preparation machinery is versioned here. No mathematics has been
published by this work, so the intended output destinations remain the438 v1
atlas/grammar/coordinate deltas and `theory438-search-current-v1.json`. Root may
choose a fresh staging version as needed. Final prepare/run recipes select the
same fresh sibling directory and final mathematical configuration, using the
v2 preparation helper. All limits, inherited contracts and authority boundaries
from `README.md` remain in force. Root selection, admission, independent final
configured-route verification, installation and alias activation remain separate.
