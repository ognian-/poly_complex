#!/usr/bin/env python3
"""Independent, bounded preparation review. Never projects, stages, or installs."""
import copy
from datetime import datetime, timezone
from hashlib import sha256
import importlib
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
OWN = 'campaign-code/theory431/review-opening/'
HELP = 'campaign-code/theory431/opening-engineering/'
sys.path.insert(0, str(ROOT / HELP))
import opening_v1 as h
import check_v2 as checker
import targeted_controls_v1 as controls

checks, pins = [], {}

def pin(path):
    raw = (ROOT / path).read_bytes()
    p = dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())
    if path in pins:
        assert pins[path] == p, 'Changed review input: ' + path
    pins[path] = p
    return p

def read(path):
    pin(path)
    return json.loads((ROOT / path).read_text())

def check(label, condition):
    assert condition, label
    checks.append(dict(check=label, passed=True))

def reject(label, call):
    try:
        call()
    except ValueError as error:
        checks.append(dict(check=label, passed=True, rejected=True, reason=str(error)))
    else:
        raise AssertionError('Expected rejection: ' + label)

cfg = read(HELP + 'configuration-v1.json')
seal = read(HELP + 'preparation-seal-v1.json')
for item in seal['artifacts'] + seal['dependencies'] + seal['source_implementation']:
    check('Exact sealed input: ' + item['path'], pin(item['path']) == item)
for name in ['opening_v1.py', 'check_v2.py']:
    check('Byte-identical reviewed430 helper: ' + name,
          (ROOT / HELP / name).read_bytes() ==
          (ROOT / 'campaign-code/theory430/opening-engineering' / name).read_bytes())
prior_controls = (ROOT / 'campaign-code/theory430/opening-engineering/targeted_controls_v1.py').read_text()
expected_controls = prior_controls.replace('from check_v1 import', 'from check_v2 import').replace(
    'campaign-code/theory430/root/forbidden-opening-control.json',
    'campaign-code/theory431/root/forbidden-opening-control.json')
check('Targeted-control differences limited to latest checker and owned path',
      (ROOT / HELP / 'targeted_controls_v1.py').read_text() == expected_controls)
prior_review = read('campaign-code/theory430/review-opening-admission/advisory-v1.json')
check('Prior430 admission review passed with explicit guards', prior_review['status'] == 'PASS-WITH-EXPLICIT-GUARDS')
check('Campaign/batch bound', (cfg['campaign'], cfg['predecessor'], cfg['successor'], cfg['campaign_index']) == (431, 430, 432, 4)
      and cfg['authorized_campaigns'] == list(range(428, 434)) and cfg['completed_campaigns'] == [428, 429, 430]
      and cfg['successor_after_batch'] == 434 and cfg['automatic_promotions'] == 0)
check('Actual predecessor successor path required', cfg['source_scope'] == 'planning/after-theory430/scope-v1.json')

# Reinvoke bounded read-only controls without their script entrypoint writers.
preflight = checker.preflight()
targeted = controls.run()
check('Independent invocation of implementer preflight', preflight['status'] == 'PASS-PREPARATION-ONLY')
check('Independent invocation of targeted controls', targeted['status'] == 'PASS')
for p in preflight['inputs'] + targeted['inputs']:
    check('Reinvoked input stays pinned: ' + p['path'], pin(p['path']) == p)

assembly = read(cfg['preclosure_observation']['assembly']['path'])
questions = read(assembly['outputs']['complete-discovery-handoff']['path'])['questions']
by_id = {q['id']: q for q in questions}
check('Actual preclosure question IDs unique', len(by_id) == len(questions) == 1484)
source_question_paths = [
    'campaign-code/theory430/root/new-discovery-questions-v2.json',
    'campaign-code/theory430/analytic/new-discovery-questions-v1.json',
    'campaign-code/theory430/geometry/new-persistent-questions-v1.json',
    'campaign-code/theory430/integral-history/new-discoveries-v1.json']
new_ids = []
for p in source_question_paths:
    packet = read(p)
    new_ids.extend(row['id'] for row in packet.get('questions', packet.get('rows', [])))
check('47 actual source question IDs retained', len(new_ids) == len(set(new_ids)) == 47 and set(new_ids) <= set(by_id))
check('All47 new question consumer joins complete', all(
    not by_id[qid]['question_closed'] and
    set(by_id[qid]['declared_primary_next_questions_by_consumer']) == {str(n) for n in by_id[qid]['tests']}
    for qid in new_ids))
cm_id = 't430-original-doubled-carrier-CM15-direction'
check('Accepted CM15 remains pending with seven exact consumers', by_id[cm_id]['question_closed'] is False
      and by_id[cm_id]['tests'] == [17, 38, 60, 68, 83, 88, 89])
closed_expected = {
    't428-octic-six-constant-plane-equations': [79, 88],
    't428-c49-quotient-towers-and-smaller-envelope': [83, 88, 89],
    't429-root-original-quaternion-polarized-carrier-next': [83, 88, 89]}
closed = [q for q in questions if q['question_closed']]
check('Three exact completed questions/eight consumers retained',
      {q['id']: q['tests'] for q in closed} == closed_expected and sum(len(q['tests']) for q in closed) == 8)
s = h.Store()
for q in closed:
    state = h.discovery_state(q)
    resolved = s.resolve(state['scoped_completion'])
    check('Scoped completion evidence resolves: ' + q['id'], resolved['id'] == q['id'])
    check('Broader parent stays pending and reopening is watched: ' + q['id'],
          q.get('full_parent_closed', False) is False and q.get('broader_parent_closed', False) is False
          and q['automatic_reopening'] is False and bool(q['reopening_conditions']))
s.finish()
for p in s.pins.values():
    pin(p['path'])
independent_counts = dict(historical_question_total=len(questions), completed_scoped_questions=len(closed),
    active_pending_questions=sum(not q['question_closed'] for q in questions),
    completed_question_consumers=sum(len(q['tests']) for q in closed),
    active_pending_question_consumers=sum(len(q['tests']) for q in questions if not q['question_closed']))
check('Independent lifecycle partition agrees', all(assembly['counts'][k] == n for k, n in independent_counts.items()))

# Changed hostile headers reach no real scope, ledger, or write operation.
fixture = dict(campaign='Theory431', campaign_opened=False, successor_opened=False, automatic_promotions=0,
    authorized_campaigns=list(range(428, 434)), completed_campaigns=[428, 429, 430], campaign_index=4,
    goal_complete=False, root_finalization_pending=False, complete_successor_freeze_pending=False,
    scope_id='after-theory430-complete-scope-v1')
class HeaderOnlyStore:
    def __init__(self, value): self.value = value
    def checked(self, ignored): return self.value
for label, patch in [
    ('Wrong actual successor campaign', dict(campaign='Theory430')),
    ('Already-opened successor', dict(campaign_opened=True)),
    ('Unfinished predecessor root finalization', dict(root_finalization_pending=True)),
    ('Unfinished successor evidence freeze', dict(complete_successor_freeze_pending=True)),
    ('Predecessor not completed in batch', dict(completed_campaigns=[428, 429])),
    ('Premature enclosing goal completion', dict(goal_complete=True)),
    ('Counterfeit scope name', dict(scope_id='prepared-not-closed430'))]:
    reject(label, lambda patch=patch: h.scope_inputs(HeaderOnlyStore(dict(fixture, **patch)),
           dict(path=cfg['source_scope'])))
reject('Preparation assembly cannot substitute final scope', lambda: h.scope_inputs(
    HeaderOnlyStore(fixture), cfg['preclosure_observation']['assembly']))
reject('Missing scoped completion rejected', lambda: h.discovery_state(dict(closed[0], scoped_completion=None)))
reject('Missing reopening conditions rejected', lambda: h.discovery_state(dict(closed[0], reopening_conditions=[])))
reject('Local completion cannot close full parent', lambda: h.discovery_state(dict(closed[0], full_parent_closed=True)))
for p in ['opening-admission-template-v1.json', 'installation-admission-template-v1.json', 'prospective-contract-template-v1.json']:
    template = read(HELP + p)
    check('Template has no root authority: ' + p, template['root_adjudicated'] is False and template['adjudicated_by'] is None)

for path in list(pins):
    pin(path)
result = dict(schema='Theory431OpeningIndependentPreparationReview-v1', status='PASS-WITH-EXPLICIT-GUARDS',
    campaign=431, independent_of_implementation_author=True, root_authority=False, root_adjudicated=False,
    automatic_promotions=0, implementation=pin(HELP+'opening_v1.py'), configuration=pin(HELP+'configuration-v1.json'),
    reviewer=pin(OWN+'audit_preparation_v1.py'), review_utc=datetime.now(timezone.utc).isoformat(),
    preparation_only=True, final_successor_scope_exists_at_review=(ROOT/cfg['source_scope']).exists(),
    actual_projection_performed=False, opening_performed=False, installation_performed=False,
    mathematical_execution_credit=0, paper_to_execution_credit=0, authoritative_mutations=[],
    bounded_controls=dict(independent_checks=len(checks), reinvoked_preflight_hostiles=len(preflight['hostile_controls']),
                         reinvoked_targeted_controls=len(targeted['controls'])),
    actual_preclosure_lifecycle=independent_counts, new430_question_ids=new_ids,
    accepted_CM15_consumers=by_id[cm_id]['tests'], completed_local_questions=closed_expected,
    checks=checks, evidence=list(pins.values()),
    effort=dict(campaign=431, measurement='Retrospective estimate, not elapsed-time telemetry',
                substantive_review_units=8, protected_paper_to_execution_units=0, charged_to_Theory430=False),
    explicit_guards=[
      'This reviews helper preparation and preclosure assembled-v2 continuity only. It neither admits the mathematical contents nor authorizes projection or opening.',
      'Root reports final430 assembly will be v3. Final installed planning/after-theory430/scope-v1.json and its exact current inputs, including updated DGR statement/residual, must supply the operative pins. Do not reuse assembled-v2 as the final handoff.',
      'After actual430 closure, root-authorized projection and exact reconstruction must verify all47 new questions, seven CM15 consumers, three completed local questions/eight consumers, complete inherited tests and literal obligations, current qualifications, sources and all mandatory addenda.',
      'Completed local questions remain inputs with watched reopening; they do not reopen automatically or close broader parents.',
      'The helper checks pinned root clean-closure/baseline/admission records and frozen ledger prefix. It does not itself execute git or independently establish clean HEAD/upstream/live-remote equality. Root must supply that actual postclosure observation.',
      'Root must separately admit actual helper review, full scope, fresh blind evidence or explicit conditioned rebase, active same enclosing goal, prospective contract, and exact staged installation; all authority templates remain false/null.',
      '184 completed scoped operands and fixed inherited invariants are configuration gates. If final admitted430 counts change, produce an append-only reviewed configuration revision; consistent growth counts otherwise come from actual final scope, not preclosure observation.' ])
out = ROOT / OWN / 'advisory-v1.json'
raw = (json.dumps(result, indent=2, sort_keys=True) + '\n').encode()
assert not out.exists() or out.read_bytes() == raw, 'Review output already exists'
out.write_bytes(raw)
print(json.dumps(dict(path=str(out.relative_to(ROOT)), status=result['status'], checks=len(checks),
                     preflight_hostiles=len(preflight['hostile_controls']), targeted_controls=len(targeted['controls']),
                     bytes=len(raw), sha256=sha256(raw).hexdigest())))
