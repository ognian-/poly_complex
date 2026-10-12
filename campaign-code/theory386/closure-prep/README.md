# Theory386 closure preparation

Root-only closure for one campaign and its complete, unopened Theory387
successor. This imports the current `../publication-prep` modules. The old
five-campaign completion gate has no authority over this new standalone goal.

After root has published and activated the campaign, independently reviewed the
publication, run the literal manual commands, reconciled protected effort and
obtained official continuity/closure checks:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory386/closure-prep/selfcheck_v1.py
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory386/closure-prep/finish_campaign_v1.py validate
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory386/closure-prep/finish_campaign_v1.py prepare-closure
```

The canonical manual review is
`campaign-code/theory386/review-runtime/manual-validation/review-v1.json`.
The helper derives output counts from frozen receipts. It does not assume37
records,18 services,50 successor tests, or any other output quota. At least a
quarter of actual substantive effort must be qualifying implementation.

Commit the synthesis and all prerequisites. With a genuinely clean tree:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory386/closure-prep/finish_campaign_v1.py observe-clean
```

Then commit and push the documentary receipt and updated frontier pointer,
confirm a clean tree, and run the read-only final check:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory386/closure-prep/finish_campaign_v1.py verify-final
```

Keep final-check stdout outside the repository if saving it. `verify-final`
checks exact validation/successor pins, the committed actual-clean receipt,
commit ancestry and equality of local HEAD, upstream and the live remote branch.
It makes no repository write or tool-goal transition. Only after it passes may
root complete the standalone tool goal. No Theory387 campaign is opened.
