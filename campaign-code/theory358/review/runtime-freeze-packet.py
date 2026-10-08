"""Freeze completed independent runtime evidence, including rejected attempts."""
from pathlib import Path
from hashlib import sha256
import json

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    p = ROOT / path
    return {'path': str(path), 'sha256': sha256(p.read_bytes()).hexdigest(), 'bytes': p.stat().st_size}


def save(name, value):
    p = OUT / name
    assert not p.exists(), 'Immutable freeze already exists'
    p.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')
    return pin(p.relative_to(ROOT))


plan = read('campaign-code/theory358/review/runtime-plan.json')
changes = [p for p, h in plan['pins'].items() if pin(p)['sha256'] != h]
assert changes == ['search-manual.md'], changes
assert (ROOT / 'search-manual.md').read_bytes() == (ROOT / 'theory358-search-manual-v2.md').read_bytes()
summary = read('campaign-code/theory358/review/runtime-execution-summary.json')
assert summary['new_positive_checker_calls'] == 19 and summary['old27_native_positive_replays'] == 0
assert summary['all_original_plan_pins_unchanged_before_root_manual_v2_update'] is True
native = read('campaign-code/theory358/review/runtime-cli-native-supplement.json')
assert native['positive_checker_calls'] == 0
docs = read('campaign-code/theory358/review/runtime-documented-recipe-supplement-v2.json')
assert len(docs['results']) == 6 and docs['native_checker_calls'] == 0
grammar = read('campaign-code/theory358/review/runtime-documented-grammar-output-sort.json')['result']
assert any(row['declaration']['output_sort'] == 'ActualSNCTripleTorusConstruction358' for row in grammar['matches'])
coordinate = read('campaign-code/theory358/review/runtime-documented-coordinate-debt.json')['result']
assert any(row['declaration']['id'] == 'coord-t358a-period-weight-debt' for row in coordinate['matches'])
interfaces = read('campaign-code/theory358/review/runtime-documented-interfaces-supplied.json')['result']
assert interfaces['matched_interfaces'] == ['actual-snc-triple-torus'] and interfaces['checker_calls'] == 0
paper = read('campaign-code/theory358/review/runtime-documented-query-paper-id.json')['result']['literature_candidates']
assert any(row['base_id'] == '2610.00335' for lib in paper['libraries'] for row in lib['paper_leads']['matches'])
assert paper['original_slots']['matching_slot_references'] == 1
context = read('campaign-code/theory358/review/runtime-context-comparison-v2.json')
assert len(context['comparisons']) == 4 and context['native_checker_calls'] == 0
save('runtime-final-boundary.json', {
    'schema': 'Theory358IndependentFinalRuntimeBoundary-v1',
    'original_plan_changes_after_verified_boundary': changes,
    'maintained_manual_equals_immutable_v2': True,
    'original_manual_snapshot': pin('theory358-search-manual.md'),
    'corrected_manual_snapshot': pin('theory358-search-manual-v2.md'),
    'config': pin('search-current.json'),
    'active_service': pin('apoly/theory358_services.py'),
    'backend': pin('apoly/theory358_live_search_current.py'),
    'all_other_original_plan_pins_unchanged': True,
    'exact_documented_grammar_coordinate_interface_selectors_verified': True,
    'bare_paper_id_lead_and_original_slot_preserved': True,
    'automatic_promotions': 0})
members = [pin(p.relative_to(ROOT)) for p in sorted(OUT.glob('runtime-*')) if p.is_file()]
assert members and all(ref['bytes'] < 100_000_000 for ref in members)
manifest = {
    'schema': 'Theory358IndependentActiveRuntimeFreeze-v1', 'members': members,
    'external_pins': [pin(path) for path in [
        'search-current.json', 'theory358-search-current.json',
        'theory358-search-manual.md', 'theory358-search-manual-v2.md',
        'campaign-code/theory358/search/cli-state-pinned-v2.json',
        'apoly/theory358_services.py', 'apoly/theory358_live_search_current.py',
        'adjudication/theory358/manifest.json', 'adjudication/theory358/records.jsonl',
        'theory358-runtime-dependencies.json']],
    'active_dependency_literal_sha256': plan['active_boundary']['dependency_sha256'],
    'new_positive_profiles': 19, 'old_positive_constructor_replays': 0,
    'positive_checker_calls': 19, 'source_card_hostile_checker_calls': 1,
    'zero_budget_checker_calls': 0, 'original_source_questions': 64,
    'declared_context_source_questions': 4,
    'successful_cli_commands': 14,
    'initial_state_pin_and_context_token_guard_failures_preserved': True,
    'authority': 'Advisory independent physical runtime, exact selector and source-query review; no atlas/ledger mutation or broad benchmark closure',
    'automatic_promotions': 0,
    'all_member_files_below_100MB': True,
    'largest_member_bytes': max(ref['bytes'] for ref in members)}
ref = save('runtime-freeze.json', manifest)
save('runtime-freeze-pointer.json', {'freeze': ref, 'automatic_promotions': 0})
print(json.dumps({'freeze': ref, 'member_files': len(members),
                  'largest_member_bytes': manifest['largest_member_bytes']}), flush=True)
