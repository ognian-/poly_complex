#!/usr/bin/env python3
"""Record independent source review and compare the bounded adapter receipt.

No apply path, global writes, checker invocation, source read or research credit.
"""
from hashlib import sha256
from pathlib import Path
import ast
import json

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
PREFIX = 'campaign-code/theory416/'
ENG = PREFIX + 'publication-engineering/'
OWN = PREFIX + 'opening-continuity/'


def pin(path):
    b = (ROOT/path).read_bytes()
    return dict(path=path, bytes=len(b), sha256=sha256(b).hexdigest())


def read(path):
    return json.loads((ROOT/path).read_bytes())


def write(name, obj):
    path = OUT/name
    raw = (json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',', ':'))+'\n').encode()
    assert not path.exists() or path.read_bytes() == raw
    path.write_bytes(raw)
    return pin(str(path.relative_to(ROOT)))


advisory = read(OWN+'advisory-packet-v1.json')
for ref in read(OWN+'seal-v1.json')['files']:
    assert pin(ref['path']) == ref
capture = read(ENG+'predecessor-input-pins-v1.json')
validation = read(ENG+'adapter-validation-v1.json')
mapping = dict(tests='tests', parents='pending_parents', pending_bindings='pending_pairs',
    completed_bindings='completed_input_pairs', historical_bindings='all_historical_pairs',
    pending_facets='pending_facets', historical_contexts='contexts', active_contexts='pending_contexts',
    completed_contexts='completed_contexts', literal_source_actions='literal_sources',
    supplemental_sources='supplemental_sources', source_consumers='source_consumer_pairs',
    source_identities='source_identities', discovery_identities='discovery_identities',
    discovery_consumers='discovery_consumer_pairs')
assert capture['reconstructed_counts'] == validation['actual_predecessor_reconstructed']
assert all(capture['reconstructed_counts'][k] == advisory['counts'][v] for k,v in mapping.items())
assert capture['repository_commit'] == advisory['actual_clean_baseline_commit']
assert capture['context_role_map'] == advisory['complete_inputs']['current_context_roles']
assert capture['additional_context_roles']['current_producer_precedence'] == advisory['complete_inputs']['current_producer_precedence']
assert capture['roles']['successor_portfolio'] == advisory['complete_inputs']['complete_successor_portfolio']
assert capture['roles']['continuity_advisory'] == advisory['complete_inputs']['sealed_continuity_advisory']
assert capture['campaign_index'] == 3 and capture['same_active_enclosing_goal_required'] is True
assert capture['new_active_goal_required'] is False
assert validation['status'] == 'PASS-ADVISORY' and validation['hostile_controls_passed'] == 17
assert validation['actual_opening_performed'] is False and validation['actual_fresh_blind_pass_claimed'] is False
assert validation['full_preview_uses_only_nonpersisted_fixtures'] is True
assert validation['fixture_preview_summary']['status'] == 'PREVIEW-ONLY'
assert validation['fixture_preview_summary']['qualification_count'] == capture['qualification_count'] == 96
assert len(capture['inputs']) == 93

helper_names = ['capture_predecessor_v1.py', 'predecessor_invariants_v1.py',
    'prepare_baseline_advisory_v1.py', 'prepare_opening_scope_v1.py',
    'verify_predecessor_v1.py', 'opening_completeness_v1.py',
    'opening_count_partition_v1.py', 'test_opening_adapters_v1.py']
for name in helper_names:
    ast.parse((ROOT/ENG/name).read_text())
for name in ['opening_completeness_v1.py', 'opening_count_partition_v1.py']:
    assert (ROOT/ENG/name).read_bytes() == (ROOT/'campaign-code/theory415/publication-engineering'/name).read_bytes()
helpers = read(ENG+'operational-helper-inventory-v1.json')
assert helpers['new_checker'] is False and helpers['existing_historical_admission_retained'] is True
assert helpers['helpers']['cached_canonical_wrapper']['path'].endswith('theory397/commitment-checker-cache/research_commitments_cached_v2.py')
for ref in helpers['helpers'].values():
    assert pin(ref['path']) == ref
contract_path = PREFIX+'root/prospective-research-contract-v1.json'
contract = read(contract_path)
assert contract['role_test_ordinals'] == advisory['role_test_ordinals']
assert contract['campaign_index'] == 3 and contract['campaign'] == 416

review = write('opening-helper-review-v1.json', dict(
    schema='Theory416IndependentOpeningHelperReview-v1', status='PASS-ADVISORY',
    automatic_promotions=0, root_adjudicated=False, root_adoption_required=True,
    substantive_research_effort=0, paper_execution_credit=0, new_mathematical_credit=0,
    reviewed_helper_sources=[pin(ENG+n) for n in helper_names],
    engineering_validation=pin(ENG+'adapter-validation-v1.json'),
    predecessor_capture=pin(ENG+'predecessor-input-pins-v1.json'),
    operational_helper_inventory=pin(ENG+'operational-helper-inventory-v1.json'),
    independent_continuity_inventory=pin(OWN+'advisory-packet-v1.json'),
    root_prospective_contract=pin(contract_path),
    exact_reconstructed_counts_agree=True, complete_current_role_pins_agree=True,
    original_helper_semantics_preserved=True, no_new_checker_or_approval_gate=True,
    blocking_findings=[],
    source_review_findings=[
      'Capture reads actual committed415bytes and exact current role pins. It identifies current context rolesv2, sealed continuityv3, producer precedencev3 and both inherited native components.',
      'The opening adapter invokes predecessor verification, requires root-owned fresh416blind and contract records, enforces the same active414–417goal and the protected quarter-effort condition.',
      'The execution portfolio copies every complete predecessor test and adds only an exact source reference; all89tests, full consumer fields, completed inputs and original predicates survive.',
      'Question resolution and all5353context occurrences are compared exactly before and after the planned scope update. New count/header fields preserve historical415values.',
      'Literal ownership routing retains all2299historical rows, including24already-completed rows. Operative pending state remains2275with155completed inputs. Historical ownership never discards current peer producers.',
      'Discovery routing compares the complete current consumer set with the exact inherited/additional portfolio union. All4330consumers and847source comparisons use final415pins.',
      'The96current record qualifications,27current producer qualification families and50historical receiver qualifications are different counts with distinct roles.',
      'Current context roles expose all27producer families,21metricconsumers and17original-delay consumers. The root prospective contract names the actual same-W genus-two correspondence explicitly.',
      'The apply path is explicitly selected; it locks and rechecks the ledger, appends only the exact opening suffix and atomically replaces the current pointer. Review and fixtures did not execute apply.',
      'The unchanged admitted397v2canonical-cache helper and historical review/admission are retained; future checker commands are marked not executed.'],
    limitations=['This is opening continuity and implementation review, not current mathematical execution or root adoption.',
      'The17hostile controls and nonpersisted preview are the engineering receipt; independent review compared source logic and exact input universes without replaying unchanged tests.',
      'Root still performs the real opening after admitting the actual fresh blind packet.'],
    all15_broad_gates_remain_open=True))
advisory.update(schema='Theory416OpeningContinuityAdvisory-v2',
    previous_advisory=pin(OWN+'advisory-packet-v1.json'),
    independent_opening_helper_review=review)
new_advisory = write('advisory-packet-v2.json', advisory)
seal = write('seal-v2.json', dict(schema='Theory416OpeningContinuitySeal-v2',
    automatic_promotions=0, root_adjudicated=False, root_adoption_required=True,
    substantive_research_effort=0, paper_execution_credit=0, new_mathematical_credit=0,
    advisory=new_advisory, previous_seal=pin(OWN+'seal-v1.json'),
    files=[pin(str(p.relative_to(ROOT))) for p in sorted(OUT.iterdir()) if p.is_file() and p.name!='seal-v2.json'],
    mutation_rule='Sealed bytes are immutable; corrections require a new version.'))
print(json.dumps(dict(status='PASS-ADVISORY', review=review, advisory=new_advisory, seal=seal),indent=2))
