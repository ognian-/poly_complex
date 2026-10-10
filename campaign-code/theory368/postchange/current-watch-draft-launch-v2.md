# Inactive Theory368 current metadata arm

This is a root-reviewed launch plan, not an execution receipt. No metadata query, Source call, index activation, warm-cache access, publication, or global write has run. Use `current-watch-draft-prepare-v4.py`, `current-watch-draft-common-v3.py`, and `current-watch-draft-run-v3.py`; the earlier versions and inactive v2/v3/v4 decks remain historical evidence. The package-v1 runner used a finalization-only whole-ledger835 check; package-v2 removes that stale tip dependency while preserving and verifying the exact835 historical prefix. It never infers completion from appended events.

The frozen base inventory contains the exact original 293 requests and 44 root-admitted scientific component queries. The 44 science queries serve 42 new logical facet aliases; the base logical map therefore contains 335 slots. All four accepted reopening directions and every descriptor parent binding are mandatory before actual execution. They receive separate `supplement` and `supplement-binding` queries. The exact supplemental portfolio determines the additional count; no assumed count is reported as execution. Every full context remains pinned, including each original question, scientific component, new direction, and parent binding.

## Required actual input

Create a new root-owned input JSON from `current-watch-draft-UNEXECUTED-input-v5.json`. Set `adjudicated_by="root"` and `actual_receipts_verified_for_preparation=true` only after checking actual evidence. Preserve `automatic_promotions=0` and `required_supplement_direction_count=4`. Supply these byte pins:

- `old_complete_Source293`: the actual complete, closed v2 old-data Source293 receipt. The helper verifies its qualified runtime `theory368_batch_planned_live_search`, reading the frozen Theory367 data; the old portfolio's baseline backend is not the execution backend.
- `configuration`: the actual installed configuration, `backend="theory368_live_search_current"`, `current_context_publication="theory368-publication.json"`, and actual atlas/grammar/coordinate manifest paths in `data`.
- `root_scientific_adjudication`: the frozen root v2 scientific adjudication (44 components, SHA256 `07b108e57864ce05eccfb643ec0f916adb27978af70f969c4e689b3c94a16dee`).
- `publication`: root's actual publication receipt with `status="PASS"`, `adjudicated_by="root"`, `actual_append_only_publication_completed=true`, the same scientific adjudication pin, and `automatic_promotions=0`. Its `actual_supplement_bindings` must bind the exact `descriptor` and `root_supplement_adjudication` pins and attest `complete_publication_with_supplement_verified=true`. A root receipt may wrap the canonical publication with these actual attestations and pins; do not relabel an inactive design as publication.
- `installed_search`: actual completed installation checks, with `actual_installed_search_checks_completed=true`, backend, configuration/publication/scientific pins, and `complete_index_digest`.
- `closed_current_operator`: actual current operator receipt with `status="PASS"`, backend, configuration/publication pins, `actual_instance_closed=true`, `all_actual_owners_closed=true`, `complete_metadata_index_digest`, and exact `existing_closed_warm_cache`. Its index digest must equal the installed receipt's digest.

Set `expected_complete_metadata_index_digest` to that actual complete rows/features/postings/concepts digest. Copy the operator's `existing_closed_warm_cache` object exactly: `root_digest` is the current atlas manifest byte SHA256; `database`, `entry_owner`, `cache_owner`, and `lease` each contain absolute literal `path`, `bytes`, and `sha256`. The database must be an existing `index.sqlite` in the atlas-digest directory; `.entry.json` and `.lease` must be its sibling witnesses. The cache is read only and immutable. This arm cannot build or adopt a cache.

All output directories, including both supplemental kinds, have already been created under `postchange/current-watch-output-v1/queries/`. The runner exclusively creates its freeze, compressed raw results, and final receipt there. It refuses an occupied run; preserve failures rather than overwriting them.

## Freeze all supplemental queries

After root has reviewed the populated four-direction descriptor and frozen the actual supplement adjudication:

```bash
python campaign-code/theory368/postchange/current-watch-draft-prepare-v4.py \
  --draft-additional-portfolio ACTUAL_DESCRIPTOR_JSON \
  --supplement-root-review ACTUAL_SUPPLEMENT_REVIEW_JSON --tag root-supplement-v1
```

This creates an explicitly **unreviewed** portfolio. Root checks it and saves a new immutable portfolio with `adjudicated_by="root"` and `root_query_portfolio_reviewed=true`. The rest of the payload stays exact. Its schema is `Theory368AdditionalCurrentMetadataPortfolio-v2`; `descriptor` and `root_supplement_adjudication` are byte pins; `direction_count=4`; `bound_parent_query_count` equals every descriptor binding; `request_count` equals direction plus binding queries. Root pins that file in the actual input's `additional_metadata_portfolio`.

The deterministic recipe uses the literal direction `question`. Each parent query concatenates the binding's `original_question`, `receiver_interpretation`, and `next_probe` with single spaces, while retaining the original question and exact full binding separately. The validator rejects omitted bindings, duplicate requests, altered context, changed queries, unreviewed portfolios, or any promotion/native budget. Supplement queries are separate from the frozen 44-component base scientific inventory.

## Prepare, review, then launch

Only after the installed current operator and all other owners have actually closed:

```bash
python campaign-code/theory368/postchange/current-watch-draft-prepare-v4.py \
  --prepare ACTUAL_ROOT_INPUT_JSON --tag root-current-v1
```

Preparation checks all actual receipts and warm-cache witnesses before any index activation. It performs no queries and produces an execution plan plus an unsealed ready template. Root saves a new ready JSON with `authorized_by="/root"`, `root_reviewed=true`, `exact_function_AST_closure_reviewed=true`, `current_closed_owner_and_cache_witnesses_reviewed=true`, and `arm_execution_authorized=true`; retain exact plan and runner pins. Launch in a fresh process while no live owner is active:

```bash
python campaign-code/theory368/postchange/current-watch-draft-run-v3.py \
  --ready ACTUAL_ROOT_READY_JSON
```

The runner never imports repository Source, search-owner, or index modules. It activates only 16 individually pinned original public definitions after the gates. The reviewed AST closure includes the lexical metadata projection, deterministic lexical index, annotations, manifest readers, index seal, and standalone metadata query. The original module top levels and owner classes never run. It reads the existing SQLite through `mode=ro&immutable=1`, takes an existing shared read lease, preserves every eligible pool and exact display-family group, checks public top1, and seals the complete index at start and end. There is no fallback, cache write, Source/native execution, or promotion.

On success, `current-watch-output-v1/receipt.json` binds the actual current368 backend, actual request count, all raw pins, both index digests, base 335 logical aliases, and supplementary aliases. Its metadata raw tags satisfy `continuity-draft-finalize-helper-v2.py`: `standalone_metadata_only=true`, `full_Source_called=false`, `native_checker_calls=native_constructor_calls=0`. Root must execute and review the selected full Source watches separately; this metadata receipt does not replace them. Finalization preserves the base 63 parents/987 interpretations, then root's supplement extension must carry all four new directions and their complete bindings before successor freeze.
