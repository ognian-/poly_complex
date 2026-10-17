"""Independent read-only check of the exact staged Theory430 logical closure.

This review does not install outputs, replay mathematical proofs, or grant
mathematical authority. Only the sibling review receipt is written.
"""
from pathlib import Path
from hashlib import sha256
import json

ROOT = Path(__file__).resolve().parents[3]
OWN = Path(__file__).resolve().parent
checks = []
pins = {}

def check(name, passed, detail=None):
    checks.append(dict(name=name, passed=bool(passed), detail=detail))

def pin(path):
    p = Path(path)
    p = p if p.is_absolute() else ROOT / p
    b = p.read_bytes()
    r = dict(path=str(p.relative_to(ROOT)), bytes=len(b), sha256=sha256(b).hexdigest())
    pins[r['path']] = r
    return r

def read(path):
    pin(path)
    return json.loads((ROOT / path).read_bytes())

def checked(ref):
    check('pin:' + ref['path'], pin(ref['path']) == ref)
    return read(ref['path'])

stage = read('campaign-code/theory430/publication-engineering/closure-stage-v1.json')
check('stage-only-authority', stage['schema'] == 'Theory430StagedLogicalClosure-v1'
      and stage['automatic_promotions'] == 0
      and stage['actual_root_evidence_check_still_required'] is True
      and stage['clean_push_or_goal_completion_inferred'] is False)
admission = checked(stage['root_admission'])
check('root-admitted-bounded-closure', admission['root_adjudicated'] is True
      and admission['adjudicated_by'] == 'root' and admission['automatic_promotions'] == 0
      and admission['all_original_parents_pending'] is True
      and admission['new_whole_binding_closures'] == 0)
for ref in [stage['implementation'], *stage['dependencies'], *stage['inputs']]:
    check('stage-input:' + ref['path'], pin(ref['path']) == ref)

outputs = stage['outputs']
bydest = {r['destination']: r for r in outputs}
check('unique-stage-destinations', len(bydest) == len(outputs))
fixed = {'theory430-commitment-adjudication-v1.json',
         'campaign-code/theory430/root/question-continuity-addenda-v1.json',
         'planning/after-theory430/scope-v1.json',
         'campaign-code/theory430/executed-scope-v1.json',
         'campaign-code/theory430/root/continuity-conservation-v1.json'}
check('exact-nonledger-destinations', {r['destination'] for r in outputs if not r['ledger_output']} == fixed)
for r in outputs:
    got = pin(r['staged']['path'])
    check('staged-output:' + r['destination'], got == r['staged']
          and dict(got, path=r['destination']) == r['expected']
          and got['bytes'] < 100_000_000
          and r['staged']['path'].startswith('campaign-code/theory430/publication-engineering/closure-v1/'))
    check('destination-uninstalled:' + r['destination'], not (ROOT / r['destination']).exists())

def staged(ref):
    row = bydest[ref['path']]
    check('virtual-destination:' + ref['path'], row['expected'] == ref)
    return read(row['staged']['path'])

assembly = checked(admission['continuity_assembly'])
continuity = checked(admission['root_continuity_admission'])
check('substantive-admission-not-mechanical-promotion', continuity['root_adjudicated'] is True
      and continuity['all_2272_receiver_passes_substantive'] is True
      and continuity['all_original_predicates_preserved'] is True
      and continuity['assembly'] == admission['continuity_assembly'])
public = checked(admission['public_execution_review'])
check('actual-public-admission-current-version', public['status'] == 'PASS-WITH-EXPLICIT-GUARDS'
      and public['root_adjudicated'] is True and public['current_configuration'] == admission['new_configuration']
      and public['current_manual'] == admission['new_manual'])
for key in ['independent_public_review', 'admitted_byte_review', 'helper_version_clarification']:
    checked(public[key])
for ref in public['root_manual_probes']:
    checked(ref)
cfg = checked(admission['new_configuration'])
check('active-config-alias-exact', (ROOT / 'search-current.json').read_bytes() == (ROOT / admission['new_configuration']['path']).read_bytes())
check('active-manual-alias-exact', pin(admission['new_manual']['path']) == admission['new_manual']
      and (ROOT / 'search-manual.md').read_bytes() == (ROOT / admission['new_manual']['path']).read_bytes())

suc = staged(stage['successor'])
opening = checked(admission['opening_scope'])
check('successor431-unopened-batch-still-active', suc['campaign'] == 'Theory431'
      and suc['campaign_index'] == 4 and suc['completed_campaigns'] == [428,429,430]
      and suc['remaining_authorized_campaigns'] == [431,432,433]
      and suc['campaign_opened'] is False and suc['successor_opened'] is False
      and suc['goal_complete'] is False and suc['enclosing_goal_still_active'] is True)
check('all-current-counts-exact', suc['counts'] == assembly['counts'])
check('all-original-parents-retained', suc['carried_commitment_ids'] == opening['carried_commitment_ids'] and len(suc['carried_commitment_ids']) == 63)
check('all-contexts-preserved', suc['current_context_projection']['original_complete_context_inventory'] == opening['current_context_projection']['original_complete_context_inventory']
      and suc['current_context_projection']['all5353_contexts_preserved'] is True
      and suc['current_context_projection']['active5067_completed286'] is True)
mapping = {'portfolio':'successor-test-portfolio', 'source_followups':'source-followups',
           'source_consumer_probes':'source-consumer-probes', 'current_coverage':'complete-receiver-coverage',
           'complete_binding_handoff':'complete-binding-supplement', 'complete_receiver_routing':'literal-routing-repair',
           'complete_literal_variants':'literal-variant-adjudications', 'new_discovery_handoff':'complete-discovery-handoff',
           'mandatory_discussion_consumer_results':'discussion-consumer-results', 'qualification_continuity':'qualification-continuity'}
check('all-current-handoffs-exact', all(suc['complete_current_inputs'][k] == assembly['outputs'][v] for k,v in mapping.items()))
check('current-completed-and-qualified-operands-exact', suc['complete_current_inputs']['current_qualifications'] == cfg['reviewed_frontier']['current_receiver_qualifications']
      and suc['completed_scoped_operand_metadata'] == admission['current_completed_scoped_operands'])
check('successor-current-search-and-public-execution', suc['current_search_configuration'] == admission['new_configuration']
      and suc['current_manual'] == admission['new_manual']
      and suc['current_public_execution_input_qualification'] == admission['public_execution_review'])
check('all-mandatory-addenda-retained', suc['mandatory_successor_addenda'] == admission['successor_addenda']
      and len(suc['mandatory_successor_addenda']) == 3)
check('fresh-opening-and-source-budget-preserved', suc['prospective_research_contract'] is None
      and suc['prospective_campaign_contract'] is None and suc['paper_to_execution_allocation']['minimum_fraction'] == .25
      and suc['paper_to_execution_allocation']['target_fraction_range'] == [.45,.6])
questions = checked(suc['complete_current_inputs']['new_discovery_handoff'])['questions']
closed = [r for r in questions if r['question_closed']]
check('exact-three-local-question-completions', len(questions) == 1484 and sum(len(r['tests']) for r in questions) == 8953
      and len(closed) == 3 and sum(len(r['tests']) for r in closed) == 8
      and all(r['full_parent_closed'] is False and r['broader_parent_closed'] is False for r in closed))
check('new-local-completion-only-original-CM3', any(r['id'] == 't429-root-original-quaternion-polarized-carrier-next' and r['tests'] == [83,88,89] for r in closed))
check('CM15-all-seven-consumers-still-pending', any(r['id'] == 't430-original-doubled-carrier-CM15-direction'
      and r['tests'] == [17,38,60,68,83,88,89] and r['question_closed'] is False for r in questions))

old = checked(stage['base_manifest'])
new = staged(stage['closing_manifest'])
pointer_raw = (ROOT / 'discovery-frontier/commitments-current-v1.json').read_bytes()
check('canonical-ledger-still-base', json.loads(pointer_raw)['manifest'] == stage['base_manifest']
      and sha256(pointer_raw).hexdigest() == stage['expected_alias_sha256'])
check('proposed-alias-exact-closing-manifest', json.loads(stage['new_alias'])['manifest'] == stage['closing_manifest'])
check('segmented-exact-old-prefix', new['segments'][:-1] == old['segments'] and new['parent_manifest'] == stage['base_manifest'])
last = new['segments'][-1]
lastrow = bydest[last['path']]
raw = (ROOT / lastrow['staged']['path']).read_bytes()
events = [json.loads(line) for line in raw.splitlines()]
check('new-segment-exact-64-events', len(events) == 64 and last['events'] == 64
      and sha256(raw).hexdigest() == last['sha256'] == stage['suffix_sha256']
      and len(raw) == last['bytes'] < 100_000_000
      and new['logical']['events'] == old['logical']['events'] + 64 == 4965)
check('one-change-63-partial-attempts', events[0]['event'] == 'change'
      and {r['commitment_id'] for r in events[1:]} == set(opening['carried_commitment_ids'])
      and all(r['event'] == 'attempt' and r['outcome'] == 'partial' and r['full_parent_closed'] is False for r in events[1:])
      and [r['sequence'] for r in events] == list(range(4902,4966)))
legacy = old['segments'][0]
check('legacy-byte-identical-under100MB', pin(legacy['path']) == {k:legacy[k] for k in ['path','bytes','sha256']} and legacy['bytes'] == 99_934_546)
cons = staged(stage['conservation'])
check('conservation-prepared-only', cons['status'] == 'PREPARED-NOT-INSTALLED'
      and cons['all_original_parents_pending'] is True and cons['new_whole_binding_closures'] == 0
      and cons['canonical_coverage_predicates'] == stage['official_predicates']
      and cons['closing_events'] == 4965 and cons['completed_local_bindings'] == 158)
executed = staged(stage['executed_scope'])
check('executed-scope-inherited-plus-closure-evidence', {k:v for k,v in executed.items() if k != 'closure_evidence'} == {k:v for k,v in opening.items() if k != 'closure_evidence'}
      and executed['closure_evidence']['successor_scope'] == [stage['successor']])
effort = checked(admission['effort'])
check('effort-current-estimate-not-final-clock', effort['estimate_not_instrumented_clock'] is True
      and effort['future_review_and_execution_not_prepaid'] is True and effort['final_reconciliation_pending'] is True
      and effort['total_substantive_units'] == 457 and effort['protected_implementation_units'] == 116.9)

check('prepared-official-predicates-pass-bounded', stage['official_predicates']['status'] == 'PASS'
      and stage['official_predicates']['attempted'] == 63
      and set(stage['official_predicates']['pending']) == set(opening['carried_commitment_ids'])
      and stage['official_predicates']['automatic_promotions'] == 0)
completed = checked(admission['current_completed_scoped_operands'])
dgr = next(r for r in completed['rows'] if r['operand'] == 't430-root-original-DGR-polarized-comparison')
check('DGR-completed-supplements-currently-carried', dgr['consumer_test_ordinals'] == [83,88,89]
      and '3t²+2t³' in dgr['completed_scoped_claim'] and '52to54' in dgr['completed_scoped_claim']
      and 'irrelevant saturation' in dgr['completed_scoped_claim']
      and 'The a0 transcription, two specialized saturated ideals and named graded completions are completed local inputs.' in dgr['current_remaining_obligation']
      and dgr['full_parent_closed'] is False)
portfolio = checked(assembly['outputs']['successor-test-portfolio'])
check('all89-successor-tests-retain-current-operands', len(portfolio['test_occurrences']) == 89
      and all(t['overrides']['completed_scoped_operands'] == admission['current_completed_scoped_operands'] for t in portfolio['test_occurrences']))
check('DGR-obsolete-clause-precedence-all-three-consumers', all(
      any('completed local operands take precedence only over their exact obsolete missing clauses' in g for g in t['overrides']['current_guards'])
      for t in portfolio['test_occurrences'] if t['ordinal'] in [83,88,89]))
result = dict(schema='Theory430IndependentClosureStageReview-v2',
              supersedes_false_comparison=pin('campaign-code/theory430/review-publication/closure-stage-review-v1.json'),
              correction='Both opening and executed scope may have closure_evidence; compare all other fields on both sides. Prior failed receipt is retained. No staged publication byte changed.',
              status='PASS-STAGED-ONLY' if all(r['passed'] for r in checks) else 'FAIL',
              implementation=pin(__file__), stage=pin('campaign-code/theory430/publication-engineering/closure-stage-v1.json'),
              checks=len(checks), rows=checks, inputs=list(pins.values()),
              prepared_official_predicates=stage['official_predicates'],
              actual_installed_closure_review_pending=True, actual_canonical_closure_not_replayed=True,
              mathematical_admission='Root-only; this receipt checks transport, continuity and authority boundaries.',
              automatic_promotions=0)
out = OWN / 'closure-stage-review-v2.json'
assert not out.exists()
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(dict(status=result['status'], checks=len(checks), failures=[r for r in checks if not r['passed']], output=pin(out))))
