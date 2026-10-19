"""Independent publication/continuity candidate audit; read-only outside review."""
from pathlib import Path
from hashlib import sha256
import json
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
def read(p):return json.loads((ROOT/p).read_bytes())
def pin(p):
    raw=(ROOT/p).read_bytes()
    return dict(path=p,bytes=len(raw),sha256=sha256(raw).hexdigest())
refs={}
def pins(obj):
    if isinstance(obj,dict):
        if {'path','bytes','sha256'}<=obj.keys():
            assert pin(obj['path'])=={k:obj[k] for k in ['path','bytes','sha256']},obj['path']
            refs[(obj['path'],obj['sha256'])]=obj
        for v in obj.values():pins(v)
    elif isinstance(obj,list):
        for v in obj:pins(v)

oldq=read('campaign-code/theory440/runtime/publication/qualifications-candidate-v1.json')
newpath='campaign-code/theory440/root/receiver-qualifications-v2.json'
newq=read(newpath)
proposal=read('campaign-code/theory440/review-publication/guard-supersession-proposal-v2.json')
expected={(r['record_id'],r['previous_guard']):{k:r[k] for k in ['previous_guard','current_guard','reason','evidence']} for r in proposal['guard_replacements']}
assert len(newq['qualifications'])==22 and newq['root_adjudicated'] is True
byold={r['record_id']:r for r in oldq['qualifications']}
actual={}
for row in newq['qualifications']:
    rid=row['record_id'];old=byold[rid]
    assert row['inherited_qualification_context']==old['inherited_qualification_context']
    assert row['historical_record_sha256']==old['historical_record_sha256']
    prior=row['inherited_qualification_context']
    assert prior.get('current_statement',prior.get('statement')) in row['current_statement']
    retired=set()
    for change in row.get('superseded_guard_refinements',[]):
        actual[(rid,change['previous_guard'])]=change
        assert change['previous_guard'] not in row['current_guards']
        assert change['current_guard'] in row['current_guards']
        retired.add(change['previous_guard'])
    assert set(prior.get('current_guards',prior.get('guards',[])))<=set(row['current_guards'])|retired
    assert row['retained_residual']==row['current_remaining_operand']
    assert all(p in row['evidence'] for p in prior.get('evidence',[]))
    assert row['native_execution'] is False and row['automatic_promotions']==0
    if '-octic-' in rid:
        assert 'rank380' in row['current_remaining_operand']
        assert 'Kummer' not in row['current_remaining_operand']
        assert 'complementary plane' in row['current_statement']
    if '-moving-' in rid or '-curved-' in rid:
        assert 'Rational recipe descent' in row['current_remaining_operand']
assert actual==expected
pins(newq)

hpath='campaign-code/theory440/continuity/facet-handoff-candidate-v2.json'
spath='campaign-code/theory440/continuity/successor-mathematical-scope-candidate-v2.json'
bpath='campaign-code/theory440/continuity/discovery-backlog-candidate-v2.json'
cpath='campaign-code/theory440/continuity/closure-plan-candidate-v2.json'
h,s,b,c=map(read,[hpath,spath,bpath,cpath])
opening=read('campaign-code/theory440/continuity/execution-scope-v1.json')
portfolio=read('campaign-code/theory440/continuity/inherited-question-portfolio-v1.json')
assert h['facet_count']==19 and h['full_parent_closed'] is False
assert set(h['facets'])==set(opening['active_commitment_ids'])
facet_counts={}
for cid,rows in h['facets'].items():
    old={r['facet']:r for r in portfolio['active_commitments'][cid]['facets']}
    assert len(rows)==len(old) and {r['facet'] for r in rows}==set(old)
    facet_counts[cid]=len(rows)
    for row in rows:
        assert row['inherited_facet']==old[row['facet']]
        assert row['substantive_pass'] is True and row['parent_closed'] is False
        assert row['root_admission_pending'] is False and row['root_selected_record_ids']
        for field in ['result','residual','next_test','guard']:
            assert isinstance(row[field],str) and row[field].strip()
        assert row['source_packet_row']['facet']==row['facet']
assert sum(facet_counts.values())==19
assert len(h['new_questions_are_existing_facet_refinements'])==19
assert all(x['registration_required'] is False for x in h['new_questions_are_existing_facet_refinements'])
assert len(s['deferred_commitment_ids'])==275 and set(s['deferred_commitment_ids'])==set(opening['deferred_commitment_ids'])
assert s['inherited_deferred_watch_changes']==opening['inherited_deferred_watch_changes']
assert len(s['inherited_deferred_watch_changes'])==275
assert all(6066 in seq for seq in s['inherited_deferred_watch_changes'].values())
assert s['activated_from_deferred_watch_changes']==opening['activated_from_deferred_watch_changes']
assert s['deferred_execution_credit']==0 and s['user_acceptance'] is False
assert s['full_frontier_execution_claimed'] is False and s['new_parent_closures']==0
assert s['return_condition']==opening['return_condition']
assert b['total_commitments']==492 and b['closed_commitments']==214
assert b['complete_pending_count']==278 and b['total_deferred']==275
assert b['deferred_execution_credit']==0 and b['new_parent_closures']==0 and b['new_registrations']==0
assert set(c['attempts'])==set(opening['active_commitment_ids'])
assert all(x['outcome']=='partial' for x in c['attempts'].values())
assert c['new_questions']==[] and c['approved'] is False
for obj in [h,s,b,c]:pins(obj)
out=dict(schema='Theory440PublicationAndHandoffIndependentAudit-v1',status='PASS-SCOPED-CANDIDATES',inputs=[pin(p) for p in [newpath,hpath,spath,bpath,cpath]],qualification_rows=22,exact_guard_supersessions=5,complete_prior_row_contexts_preserved=True,facet_counts=facet_counts,total_facets=19,deferred_ids=275,exact_inherited_watch_sets_preserved=True,deferred_execution_credit=0,whole_pending_count=278,new_parent_closures=0,verified_unique_evidence_pins=len(refs),staged_ledger_checked=False,closure_approved=False,remaining='Actual root-approved staging and augmented watch conservation still require separate inspection.',automatic_promotions=0)
(HERE/'final-candidate-audit-v1.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(out,indent=2,ensure_ascii=False))
