Use `opening_v2.py`, `check_v2.py`, and the four `*-template-v2.json` files.
The original README otherwise describes the same bounded workflow. Version 1
remains frozen preparation evidence; no version has opened the campaign.

Version 2 explicitly permits an honest split between the original blind exposure
and a later dependency rebase onto the final Theory428 closure. The root blind
admission still identifies campaign 429, its original advisory packet, and an
admitted manifest. That manifest may be a root-owned envelope with:

```json
{
  "freeze_kind": "conditioned-dependency-rebase",
  "root_adjudicated": true,
  "adjudicated_by": "root",
  "automatic_promotions": 0,
  "this_is_not_a_new_blind_pass": true,
  "original_blind_history_preserved": true,
  "corpus_read_before_rebase": false,
  "repository_commit": "THE_FINAL_CLEAN_THEORY428_COMMIT",
  "client_count": 4,
  "original_blind_manifest": {"path": "...", "bytes": 0, "sha256": "..."},
  "original_blind_advisory": {"path": "...", "bytes": 0, "sha256": "..."},
  "original_exposure_commit": "THE_ACTUAL_ORIGINAL_BLIND_EXPOSURE_COMMIT",
  "artifacts": []
}
```

The placeholders are illustrative, not admissible pins. Root supplies actual
dependency-comparison evidence in `artifacts`. The helper checks the original
manifest, all its artifacts and optional script, its original commit, four-client
coverage, and its own no-corpus-before-freeze assertion. It never rewrites that
manifest or claims the rebase was a new blind pass. The enclosing root admission
binds the envelope to the exact clean predecessor baseline.

Use these projection commands once the real closed successor exists:

```sh
python3 -B campaign-code/theory429/opening-engineering/opening_v2.py project --version 1
python3 -B campaign-code/theory429/opening-engineering/check_v2.py --projection campaign-code/theory429/opening-engineering/projection-v1/coverage-v1.json --output campaign-code/theory429/opening-engineering/projection-check-v1.json
```

Use `opening_v2.py prepare` and `opening_v2.py install` with the same arguments
shown in the original README. Both pin version 2 explicitly. The live frontier
pointer remains excluded from admission dependencies; its frozen predecessor
copy is the relevant dependency epoch.
