"""Seal only the owned final independent continuity advisory artifacts."""
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[4]
OWN = Path(__file__).resolve().parent


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, sha256=sha256(raw).hexdigest(), bytes=len(raw))


def write(name, value):
    destination = OWN / name
    assert not destination.exists(), name
    destination.write_text(json.dumps(value, sort_keys=True, indent=2) + '\n')


receipt = json.loads((OWN / 'final-continuity-receipt-v2.json').read_text())
assert receipt['status'] == 'PASS'
review = OWN / 'independent-final-review-v2.md'
assert not review.exists()
review.write_text('''# Independent Theory365 continuity review

The final independent review passes. All 63 original full questions, completion tests, original actions and complete historical records remain in the successor. The readable successor also states every full question and its live next action. All 118 inherited facet IDs and 256 full variants, 771 historical attachments, 454 operative attachments, six candidate packets, CP1–9, P1–9 and five projector actions are conserved. All 30 first ledger discovery variants and their 30 root-reviewed forms retain their full records, attachments and guards; the successor contains 148 facet IDs, 362 full variants and 106 operative IDs. No broad parent or broader new question closes.

All 168 prospective actual source requests match their frozen proposals and full contexts. All 205 later actual current branches are saved, returned and independently checked: 63 exact original questions, 76 operative facets, six candidates, nine CP tests, nine Prym tests, five actions, 30 new facets and seven external paper IDs. Search supplies no proof or native producer. The reviewer instantiated no Source and replayed no mathematics.

All 33 new source entries have matching physical/snapshot pins; 27 selected line spans equal their primary source lines and four selected byte anchors match. All 30 work/evidence recovery addresses and typed atlas/grammar delta pins/counts are consistent. The original 635-event ledger prefix remains byte-identical; 707 final events include all 63 partial root attempts after the watched change. Old mathematical records and deltas remain unchanged.

The review found a live-action routing omission for t356-source-cube-prior: a frozen historical draft action listed clock/EML tasks without naming the original Fermat metric/volume/source-cube response map. Root preserved that historical evidence and added the precise missing receiver map to the successor's live action. All parents with no new facet now use their operative opening operand. This routing clarification admits no theorem.

Both proposed cross-line routes remain full pending records inside existing facets: wrap2 modulo3 local-system comparison and closed-moment relative pi2/area/Maslov computation. Every affected parent and final attempt preserves the full route, first test, guards and evidence. Route paths and producer inputs are present in watch_inputs and revisit_triggers. No route is an admitted native construction or a Property-T/Floer theorem.

Official successor validation and executed-scope closure checks both pass. The adaptable conservation checker also passes. Those checks establish record consistency and scheduling; root mathematics alone decides admission and whether the original question was answered.

The first extra checker failed because a higher-history advisory row uses the typed field parent while geometry rows use commitment_id. The v1 code, failure receipt and stderr remain frozen; v2 accepts both schemas and checks the original question. It passes with 631 verified pins. This was a checker schema error, not a missing mathematical record. The exact prepared prefinal script is separately frozen with a version amendment. A first inline manifest writer had an unmatched parenthesis and executed no writes; this versioned sealing script corrected the plumbing.
''')
write('seal-inline-failure-v1.json', {
    'schema': 'Theory365ReviewManifestWriterFailure-v1',
    'status': 'CORRECTED_BY_VERSIONED_SEAL_SCRIPT',
    'automatic_promotions': 0,
    'exception_type': 'SyntaxError',
    'failure': "unmatched ')' in first inline manifest writer",
    'writes_executed_by_failed_writer': 0,
    'authority': 'Review artifact plumbing failure; no mathematical checker or evidence failure',
})

files = [
    'final_continuity_v1.py', 'final-continuity-receipt-v1.json',
    'final-continuity-v1.log', 'final-continuity-v1.stderr',
    'final_continuity_v2.py', 'final-continuity-receipt-v2.json',
    'final-continuity-v2.log', 'final-continuity-v2.stderr',
    'final-coverage-v1.json', 'final-coverage-v1.log', 'final-coverage-v1.stderr',
    'official-validate-v1.json', 'official-validate-v1.stderr',
    'official-closure-v1.json', 'official-closure-v1.stderr',
    'prefinal-findings-v1.json', 'prefinal-script-version-amendment-v1.json',
    'frozen-prefinal-v1/final_continuity_v1.py',
    'independent-final-review-v2.md', 'seal-inline-failure-v1.json',
    'seal_final_review_v2.py',
]
summary_keys = [
    'original_parent_questions', 'broad_parent_closures', 'old_facet_ids',
    'old_full_facet_variants', 'successor_facet_ids', 'successor_full_facet_variants',
    'prospective_actual_branches', 'current_actual_branches', 'current_branch_counts',
    'exact_original_current_contexts', 'retained_pending_cross_line_routes',
    'opening_ledger_events', 'closing_ledger_events', 'verified_pins',
    'exact_primary_line_spans', 'exact_primary_byte_spans',
    'fine_grain_work_records_checked',
]
commands = {
    'independent': 'PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory365/review/continuity/final_continuity_v2.py',
    'conservation': 'PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory365/review/continuity/audit_conservation_v1.py --successor planning/after-theory365/scope-v1.json --closing-scope campaign-code/theory365/execution-scope-v2.json --discovery-book theory365-discovery-candidates-v2.json --output campaign-code/theory365/review/continuity/final-coverage-v1.json',
    'validate': 'PYTHONDONTWRITEBYTECODE=1 python3 apoly/research_commitments.py validate --scope planning/after-theory365/scope-v1.json',
    'closure': 'PYTHONDONTWRITEBYTECODE=1 python3 apoly/research_commitments.py closure --scope campaign-code/theory365/execution-scope-v2.json',
}
write('manifest-v2.json', {
    'schema': 'Theory365IndependentFinalContinuityManifest-v2',
    'status': 'PASS_FINAL_ADVISORY',
    'created_utc': datetime.now(timezone.utc).isoformat(),
    'parent_manifest': pin(str((OWN / 'manifest-v1.json').relative_to(ROOT))),
    'automatic_promotions': 0,
    'authority': 'Independent continuity/source-provenance/order consistency; root receiver-local mathematics alone promotes',
    'baseline_commit': 'f327d1b241c78a07a5a02bc30fb1e30521afd296',
    'mathematical_publication_commit': '80500a19f',
    'files': [pin(str((OWN / name).relative_to(ROOT))) for name in files],
    'summary': {key: receipt[key] for key in summary_keys},
    'official_validation': 'PASS',
    'official_closure': 'PASS',
    'adaptive_conservation': 'PASS_RECORD_CONSERVATION',
    'source_backend_instances': 0,
    'mathematical_replays': 0,
    'native_checker_calls': 0,
    'global_writes': 0,
    'commits_made': 0,
    'recurrent_lane_role': 'Fresh bounded independent continuity/skeptical review; substantive benchmark/corpus/trajectory lanes were assigned to other root agents',
    'historical_failures_preserved': ['v1 checker schema assumption', 'inline manifest writer syntax error before execution'],
    'material_findings': ['cube-prior receiver-action omission corrected in qualified successor; historical evidence remains immutable'],
    'limits': receipt['limits'],
    'commands': commands,
})
print('PASS final independent continuity manifest sealed; global writes/commits=0')
