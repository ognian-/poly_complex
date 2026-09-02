# Work 834 — Higher proof cells govern reflective compression

Status: complete. Date: 2026-09-02.

[apoly/presentation_campaign_review.py](apoly/presentation_campaign_review.py)
attacks all twenty-four charter controls and packs the clean-room queue only
through certified coherence. Canonical evidence is in
[evidence/presentation-campaign-review-v1.json](evidence/presentation-campaign-review-v1.json).

## Duplicate output is not enough

The two sign-opposite search derivations remain two items until an explicit
higher cell verifies that their Fox product-syzygy equations differ by the
invertible scalar `-1`. With that cell, seven derivations pack to six semantic
items while retaining both endpoints and their proof relation. Marking the
cell unverified restores all seven.

This is a small but genuine refinement of reflection: higher cells can encode
why two discovery routes agree, allowing compression without erasing proof
provenance. Equal outputs, labels, or search scores do not cause packing.

All twenty-four preregistered mutations are caught. The attacks cover word
loss, abelian and determinant blindness, invalid homology, missing syzygy
transport, branch provenance, partial folds, metric dependence, search
promotion, finite completeness, and frozen negative ontology.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m presentation_campaign_review
```

All 13 review checks and all 24 adversarial attacks pass. Archive SHA-256:
`c46ac3dd44b5fdc31de48c865afc22e3aaebaf294766e5d0d1abe15fb34cd22f`.
Report digest:
`0d20736c759a3ded982992d88515a380d8b3dc8a9f6f147b57d4a1f07ae05e8b`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
