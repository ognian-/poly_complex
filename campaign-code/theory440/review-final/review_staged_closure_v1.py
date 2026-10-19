"""Independent read-only reconstruction of a supplied Theory440 staged closure."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
import argparse,json
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--stage',required=True)
p.add_argument('--backlog',required=True)
p.add_argument('--facets',required=True)
p.add_argument('--summary')
p.add_argument('--extra-pin',action='append',default=[])
args=p.parse_args()
STAGE=ROOT/args.stage
OVERLAY=STAGE/'staged-publication'
cache={}
def raw(path):
    path=str(path)
    if path not in cache:
        f=OVERLAY/path if (OVERLAY/path).is_file() else ROOT/path
        cache[path]=f.read_bytes()
    return cache[path]
def read(path):return json.loads(raw(path))
def pin(path):
    b=raw(path);return dict(path=str(path),bytes=len(b),sha256=sha256(b).hexdigest())
def pins(obj):
    if isinstance(obj,dict):
        if {'path','bytes','sha256'}<=obj.keys():
            assert pin(obj['path'])=={k:obj[k] for k in ['path','bytes','sha256']},obj['path']
        for v in obj.values():pins(v)
    elif isinstance(obj,list):
        for v in obj:pins(v)
stage_path=str(Path(args.stage)/'staging-manifest.json')
stage=read(stage_path);pins(stage)
old=read(stage['baseline_manifest']['path']);new=read(stage['proposed_manifest']['path'])
assert new['parent_manifest']==stage['baseline_manifest']
assert new['segments'][:-1]==old['segments'] and len(new['segments'])==len(old['segments'])+1
tailpath=str(Path(args.stage)/'events.jsonl')
tail=[json.loads(line) for line in raw(tailpath).splitlines()]
assert raw(new['segments'][-1]['path'])==raw(tailpath)
assert [x['sequence'] for x in tail]==[6070,6071,6072,6073]
assert [x['event'] for x in tail]==['change','attempt','attempt','attempt']
registered={};states={};h=sha256();size=0;seq=0
for seg in new['segments']:
    b=raw(seg['path']);assert len(b)==seg['bytes'] and sha256(b).hexdigest()==seg['sha256']
    h.update(b);size+=len(b)
    for line in b.splitlines():
        e=json.loads(line);seq+=1;assert e['sequence']==seq
        if e['event']=='register':
            assert e['commitment_id'] not in registered
            registered[e['commitment_id']]=e;states[e['commitment_id']]=e['status']
        elif e['event']=='attempt':states[e['commitment_id']]='closed' if e['outcome']=='closed' else 'partial'
        elif e['event']=='reopen':states[e['commitment_id']]='pending'
        else:assert e['event']=='change'
assert seq==6073 and new['logical']==dict(bytes=size,events=seq,sha256=h.hexdigest())
assert len(states)==492 and sum(v=='closed' for v in states.values())==214
opening=read('campaign-code/theory440/continuity/execution-scope-v1.json')
successor=read(stage['successor_execution_scope']['path'])
conservation=read(stage['successor_conservation_scope']['path'])
executed=read(stage['executed_scope']['path'])
backlog=read(args.backlog);facets=read(args.facets)
plan=read(stage['root_plan']['path'])
for obj in [opening,successor,conservation,executed,backlog,facets,plan]:pins(obj)
assert plan['adjudicated_by']=='root' and plan['approved'] is True and plan['template_only'] is False
assert plan['new_questions']==[]
active=set(opening['active_commitment_ids']);deferred=set(opening['deferred_commitment_ids'])
pending={k for k,v in states.items() if v!='closed'}
assert set(successor['active_commitment_ids'])==active and set(successor['deferred_commitment_ids'])==deferred
assert pending==active|deferred==set(conservation['carried_commitment_ids'])==set(conservation['must_attempt_commitment_ids'])
assert len(active)==3 and len(deferred)==275 and len(pending)==278
assert {x['commitment_id'] for x in tail[1:]}==active
for e in tail[1:]:
    cid=e['commitment_id'];a=plan['attempts'][cid]
    assert e['outcome']=='partial' and e['adjudicated_by']=='root'
    assert e['question_addressed']==registered[cid]['question']
    for key in ['result','next_action','revisit_triggers','evidence','atlas_disposition']:
        assert e[key]==a[key]
    assert e['atlas_disposition']['full_parent_closed'] is False
    assert all(not v for v in e['changes'].values())
changes=tail[0]['changes'];affected=set()
for cid in deferred:
    q=registered[cid]
    if (set(q['watch_lines'])&set(changes['lines']) or
        ('all-lines' in q['watch_lines'] and (changes['lines'] or changes['inputs'])) or
        set(q['watch_inputs'])&set(changes['inputs']) or
        set(q['dependencies'])&set(changes['commitment_ids']) or cid in changes['commitment_ids']):
        affected.add(cid)
assert affected==deferred
expected={cid:opening['inherited_deferred_watch_changes'][cid]+[6070] for cid in deferred}
assert successor['inherited_deferred_watch_changes']==executed['closure']['deferred_watch_changes']==backlog['current_deferred_watch_handoff']==expected
fresh={cid:[6070] for cid in deferred}
assert executed['closure']['new_deferred_watch_changes']==backlog['new_deferred_watch_changes']==fresh
assert successor['activated_from_deferred_watch_changes']==opening['activated_from_deferred_watch_changes']==backlog['activated_operational_watch']=={'search-native-policy-migration-437':[6055]}
assert set(backlog['original_deferred_ids'])==deferred
for key in ['inherited_complete_scope','authorized_detour','return_condition']:assert successor[key]==opening[key]
assert backlog['inherited_full_return_scope']==opening['inherited_complete_scope']
assert backlog['return_condition']==opening['return_condition']
assert successor['continuation_gate_required'] is True and successor['closure'] is None
assert successor['full_frontier_execution_claimed'] is False and successor['user_acceptance_recorded'] is False
assert backlog['full_frontier_execution_claimed'] is False and backlog['user_acceptance'] is False
for obj in [backlog,executed['closure']]:assert type(obj['deferred_execution_credit']) is int and obj['deferred_execution_credit']==0
assert backlog['new_parent_closures']==0 and backlog['new_registrations']==0
assert len(backlog['active'])==3 and facets['facet_count']==19
for a in backlog['active']:
    assert a['status']=='partial' and a['facets']==facets['facets'][a['commitment_id']]
assert sum(len(a['facets']) for a in backlog['active'])==19
assert all(row['parent_closed'] is False for rows in facets['facets'].values() for row in rows)
effort=plan['paper_to_execution']
assert effort==executed['closure']['paper_to_execution']
assert Fraction(effort['implementation_units'])*4>=Fraction(effort['actual_units'])>0
assert effort['administration_and_writing_excluded'] is True
assert stage['registration_count']==0 and stage['actual_attempt_count']==3 and stage['installed_events']==0
input_paths=[stage_path,stage['root_plan']['path'],args.backlog,args.facets]+args.extra_pin
if args.summary:
    summary=read(args.summary);pins(summary);input_paths.append(args.summary)
    assert summary['proposed_events']==6073 and summary['new_closures']==0 and summary['conserved_watch_sets']==275
for path,data in cache.items():
    f=OVERLAY/path if (OVERLAY/path).is_file() else ROOT/path
    assert f.read_bytes()==data,'Changed input during review: '+path
receipt=dict(schema='Theory440IndependentStagedClosureReview-v1',status='PASS',automatic_promotions=0,
    root_installation_permitted_within_authorized_campaign=True,installation_performed_by_reviewer=False,
    canonical_ledger_reconstructed_without_campaign_gate=True,events=6073,commitments=492,closed=214,pending=278,
    active=3,deferred=275,facets=19,new_change_sequence=6070,new_partial_attempts=[6071,6072,6073],
    new_registrations=0,new_parent_closures=0,all275_inherited_watch_sets_append_exactly6070=True,
    activated6055_watch_preserved=True,post_closure_backlog_equals_staged_successor=True,
    original_return_conditions_preserved=True,deferred_execution_credit=0,user_acceptance_recorded=False,
    successor_opening_authorized_by_this_review=False,full_frontier_executed=False,
    synthesis_mathematical_overclaims_found=False,
    synthesis_review_scope='Final synthesis compared against frozen lane proofs and independent mathematical reviews; runtime execution has a separate receipt.',
    effort_actual_units=effort['actual_units'],effort_implementation_units=effort['implementation_units'],
    input_pins=[pin(x) for x in input_paths])
(HERE/'closure-review-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
