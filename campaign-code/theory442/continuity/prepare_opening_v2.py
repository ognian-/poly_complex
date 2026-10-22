#!/usr/bin/env python3
"""Stage one append-only feedback refinement before freezing the execution scope.

No canonical mutation. Reuses the reviewed segmented ledger and detour checks;
root installs the exact staged opening event separately after review.
"""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import detour_gate_v1 as previous
from segmented_ledger_v1 import LedgerSnapshot, prepare_append, encode

BASE='campaign-code/theory442/continuity/'
OUT=BASE+'opening-registration-v1/'
def read(name): return json.loads((ROOT/name).read_text())
def pin(name):
 raw=(ROOT/name).read_bytes();return dict(path=name,bytes=len(raw),sha256=sha256(raw).hexdigest())
def write(name,value,raw=False):
 path=ROOT/name;data=value if raw else encode(value)
 path.parent.mkdir(parents=True,exist_ok=True)
 assert not path.exists() or path.read_bytes()==data,'Choose additive version: '+name
 if not path.exists():path.write_bytes(data)
 return pin(name)

catalog=read(BASE+'feedback-question-supplement-v1.json')
prior=read('campaign-code/theory441/continuity/staged-v1/successor-execution-scope.json')
scope=read(BASE+'execution-scope-v1.json')
snapshot=LedgerSnapshot(ROOT,prior['opening_prefix']['manifest'])
events=list(snapshot.iter_events());assert len(events)==6077
canonical,cache,before=previous.load_canonical()
items=canonical.project(events)
event=dict(schema='ResearchCommitmentEvent-v1',event='change',sequence=6078,
 scope_id='theory442-feedback-opening',
 reason='Register the complete accepted manuscript-feedback supplement as explicit subquestions of the existing three paper parents before execution scope freeze. This refines the promised question set; it is not a mathematical result, attempt, parent registration or closure.',
 evidence=[pin(BASE+'feedback-question-supplement-v1.json')]+list(catalog['feedback'].values()),
 changes=dict(lines=[],inputs=[],commitment_ids=sorted(previous.ACTIVE)),
 question_refinements=[dict(question_id=q['question_id'],commitment_id=q['commitment_id'],facet=q['facet'],question=q['question'],completion_test=q['completion_test'],disposition=q['disposition']) for q in catalog['questions']],
 mathematical_execution_claimed=False,new_parent_registrations=0,automatic_promotions=0)
event_pin=write(OUT+'event.json',event)
raw=encode(event);write(OUT+'events.jsonl',raw,raw=True)
append=prepare_append(snapshot,raw)
overlay_root=OUT+'staged-publication/'
output_pins=[write(overlay_root+name,data,raw=True) for name,data in append.outputs.items()]
manifest_pin=write(OUT+'manifest-pin.json',append.manifest_ref)
affected=previous.affected_ids(items,event)&set(prior['deferred_commitment_ids'])
watch=deepcopy(prior['inherited_deferred_watch_changes'])
for cid in sorted(affected):watch.setdefault(cid,[]).append(6078)

conservation=read(prior['conservation_scope']['path'])
conservation.update(scope_id='theory442-paper-detour-opening-conservation',opening_event_count=6078,
 opening_prefix=append.snapshot.prefix(),feedback_registration=event_pin,
 predecessor_conservation_scope=prior['conservation_scope'])
conservation_pin=write(BASE+'opening-conservation-scope-v2.json',conservation)

gate=(HERE/'detour_gate_v1.py').read_text()
gate=gate.replace('OPENING_COUNT = 6077','OPENING_COUNT = 6078')
gate=gate.replace("gate_path = 'campaign-code/theory442/continuity/detour_gate_v1.py'", "gate_path = 'campaign-code/theory442/continuity/detour_gate_v2.py'")
gate=gate.replace("for key in ('opening_event_count', 'opening_prefix', 'conservation_scope',\n                'inherited_complete_scope'", "for key in ('inherited_complete_scope'")
gate=gate.replace("                'inherited_deferred_watch_changes', 'activated_from_deferred_watch_changes'):", "                'activated_from_deferred_watch_changes'):")
gate=gate.replace('original_deferred=275, events=6077','original_deferred=275, events=6078')
needle="    need(scope['opening_event_count'] == OPENING_COUNT, 'Wrong reviewed event prefix')\n"
addition="""    # Exactly one reviewed opening refinement extends the historical boundary.
    snapshot.verify_prefix(prior['opening_prefix'], 6077)
    opening_event = decode(read_pin(root, scope['feedback_registration']))
    all_events = list(snapshot.iter_events())
    need(len(all_events) >= OPENING_COUNT and all_events[6077] == opening_event and
         opening_event['event'] == 'change' and opening_event['sequence'] == 6078 and
         opening_event['scope_id'] == 'theory442-feedback-opening' and
         opening_event['mathematical_execution_claimed'] is False and
         opening_event['new_parent_registrations'] == 0 and
         opening_event['changes'] == dict(lines=[], inputs=[], commitment_ids=sorted(ACTIVE)),
         'Opening must append exactly the accepted feedback refinement, not an attempt or parent')
    old_items = canonical.project(all_events[:6077])
    changed_deferred = affected_ids(old_items, opening_event) & set(prior['deferred_commitment_ids'])
    opening_watch = deepcopy(prior['inherited_deferred_watch_changes'])
    for cid in sorted(changed_deferred):
        opening_watch.setdefault(cid, []).append(6078)
    need(scope['inherited_deferred_watch_changes'] == opening_watch,
         'Opening refinement lost a deferred dependency watch')
"""
assert needle in gate;gate=gate.replace(needle,needle+addition)
needle="    need({q['question_id'] for q in feedback['questions']} ==\n"
addition="""    expected_refinements = [dict(question_id=q['question_id'], commitment_id=q['commitment_id'],
        facet=q['facet'], question=q['question'], completion_test=q['completion_test'],
        disposition=q['disposition']) for q in feedback['questions']]
    need(opening_event['question_refinements'] == expected_refinements and
         supplement['feedback_question_supplement'] in opening_event['evidence'],
         'Canonical opening refinement does not bind every exact feedback question')
"""
assert needle in gate;gate=gate.replace(needle,addition+needle)
needle="    validate_effort(root, closure['paper_to_execution'], snapshot.overlay)\n"
addition="""    dispositions = decode(read_pin(root, closure['feedback_disposition'], snapshot.overlay))
    need(dispositions.get('adjudicated_by') == 'root' and
         dispositions.get('automatic_promotions') == 0,
         'Root adjudication of feedback dispositions is required')
    rows = dispositions['questions']
    by_id = {q['question_id']: q for q in rows}
    expected = {q['question_id']: q for q in feedback['questions']}
    need(len(rows) == len(by_id) and set(by_id) == set(expected),
         'Closure dropped or invented an accepted feedback question')
    pending_feedback = []
    for qid, original in expected.items():
        row = by_id[qid]
        need(row['commitment_id'] == original['commitment_id'] and
             row['facet'] == original['facet'] and
             row['question'] == original['question'] and
             row['completion_test'] == original['completion_test'],
             'Feedback closure silently narrowed the registered question')
        need(row['status'] in ('addressed', 'narrowed', 'partial', 'pending') and
             row.get('result') and row.get('next_action'), 'Missing actual feedback disposition')
        if original['disposition'] == 'required-revision':
            need(row['status'] in ('addressed', 'narrowed') and row.get('evidence'),
                 'Required paper revision lacks a checked repair or explicit claim narrowing')
        if row['status'] in ('addressed', 'narrowed', 'partial'):
            need(row.get('evidence'), 'Feedback disposition lacks actual evidence')
            for ref in row['evidence']:
                read_pin(root, ref, snapshot.overlay)
        if row['status'] != 'addressed':
            pending_feedback.append(qid)
    handoff_feedback = decode(read_pin(root, successor['feedback_question_handoff'], snapshot.overlay))
    handoff_rows = handoff_feedback['questions']
    need(len(handoff_rows) == len({q['question_id'] for q in handoff_rows}) and
         {q['question_id'] for q in handoff_rows} == set(pending_feedback),
         'Successor omitted an unfinished optional or narrowed feedback question')
    for row in handoff_rows:
        need(row == by_id[row['question_id']], 'Successor changed an unfinished feedback question')
"""
assert needle in gate;gate=gate.replace(needle,addition+needle)
# Load the historical helper under a unique name: importing this file as
# detour_gate_v2 must not resolve its helper import back to itself.
helper_import = "from detour_gate_v2 import (read_pin, all_pins, validate_effort, check_partition,\n    affected_ids, unique, load_canonical, validate_scope)"
helper_replacement = '''import importlib.util
_helper_spec = importlib.util.spec_from_file_location('theory435_reviewed_detour_helper',
    ROOT / 'campaign-code/theory435/continuity/detour_gate_v2.py')
_helper = importlib.util.module_from_spec(_helper_spec)
_helper_spec.loader.exec_module(_helper)
read_pin, all_pins, validate_effort, check_partition = (_helper.read_pin, _helper.all_pins,
    _helper.validate_effort, _helper.check_partition)
affected_ids, unique, load_canonical, validate_scope = (_helper.affected_ids, _helper.unique,
    _helper.load_canonical, _helper.validate_scope)'''
assert helper_import in gate
gate = gate.replace(helper_import, helper_replacement)
gate_pin=write(BASE+'detour_gate_v2.py',gate.encode(),raw=True)

supp=read(BASE+'paper-finalization-supplement-v1.json')
supp['complete_return_frontier']=conservation_pin
supp['canonical_feedback_registration']=event_pin
supp_pin=write(BASE+'paper-finalization-supplement-v2.json',supp)
contract=read(BASE+'prospective-contract-v1.json')
contract['canonical_summary'].update(events=6078,source='6077-event reviewed Theory441 closure plus exact opening feedback-refinement event6078. No new parents or mathematical attempts.')
contract['paper_finalization_supplement']=supp_pin
contract['canonical_feedback_registration']=event_pin
contract_pin=write(BASE+'prospective-contract-v2.json',contract)
scope.update(opening_event_count=6078,opening_prefix=append.snapshot.prefix(),
 conservation_scope=conservation_pin,continuation_gate=gate_pin,
 prospective_contract=contract_pin,inherited_deferred_watch_changes=watch,
 feedback_registration=event_pin)
scope_pin=write(BASE+'execution-scope-v2.json',scope)
template=read(BASE+'closure-plan-template-v1.json')
template.update(opening_scope=scope_pin,expected_manifest=append.manifest_ref,
 feedback_disposition=None,successor_feedback_handoff=None)
write(BASE+'closure-plan-template-v2.json',template)
stage=(HERE/'stage_closure_v1.py').read_text().replace('from detour_gate_v1 import','from detour_gate_v2 import').replace('continuity/execution-scope-v1.json','continuity/execution-scope-v2.json').replace("'campaign-code/theory442/continuity/detour_gate_v1.py'", "'campaign-code/theory442/continuity/detour_gate_v2.py'")
stage=stage.replace("previous_execution_scope=plan['opening_scope'], closure=None)","previous_execution_scope=plan['opening_scope'], feedback_question_handoff=plan['successor_feedback_handoff'], closure=None)")
stage=stage.replace("paper_to_execution=deepcopy(plan['paper_to_execution']),", "paper_to_execution=deepcopy(plan['paper_to_execution']), feedback_disposition=deepcopy(plan['feedback_disposition']),")
write(BASE+'stage_closure_v2.py',stage.encode(),raw=True)

import importlib.util
spec=importlib.util.spec_from_file_location('theory442_gate_v2_candidate',HERE/'detour_gate_v2.py')
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
receipt=module.check(ROOT,scope,append.snapshot,'opening',canonical=canonical)
append.snapshot.finish();assert cache.trail(cache.CHECKER)==before
receipt_pin=write(OUT+'opening-gate-receipt.json',receipt)
stage_manifest=dict(schema='Theory442FeedbackOpeningStaging-v1',status='STAGED-OPENING-GATE-PASS',
 baseline_manifest=snapshot.manifest_ref,proposed_manifest=append.manifest_ref,
 event=event_pin,feedback_supplement=pin(BASE+'feedback-question-supplement-v1.json'),
 scope=scope_pin,opening_gate=gate_pin,opening_gate_receipt=receipt_pin,
 staged_publication_directory=overlay_root.rstrip('/'),artifacts=output_pins,
 events_before=6077,events_after=6078,new_parent_registrations=0,new_mathematical_attempts=0,
 commitments=492,closed=214,pending=278,active=3,deferred=275,facets=19,
 feedback_subquestions=35,new_deferred_watches=sorted(affected),
 root_installation_required=True,installed_events=0,automatic_promotions=0)
write(OUT+'staging-manifest.json',stage_manifest)
print(json.dumps(dict(status=stage_manifest['status'],scope=scope_pin,events=6078,feedback_subquestions=35,new_deferred_watches=len(affected),installed_events=0),indent=2))
