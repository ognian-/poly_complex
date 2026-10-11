"""Root-only explicit admission; no constructor or search result promotes a record."""
from pathlib import Path
import copy,json,hashlib
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
    p=str(Path(p).relative_to(R)) if Path(p).is_absolute() else p
    b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def freeze(p,x):
    b=(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode();f=R/p
    if f.exists():assert f.read_bytes()==b,p
    else:f.write_bytes(b)
    return pin(p)
review=read('campaign-code/theory377/root/reviewed-mathematics-freeze-v1.json')
assert review['root_adjudicated'] and not review['unresolved_blocking_issues']
w=read('campaign-code/theory377/root/explicit-root-whitelist-v1.json')
allowed=set(w['accepted_record_ids']);assert len(allowed)==len(w['accepted_record_ids'])
scope=read('campaign-code/theory377/execution-scope-v1.json')
parents={q['commitment_id'] for q in scope['questions']};assert len(parents)==63
note=pin('campaign-code/theory377/root/mathematical-adjudication-v1.md')
records=[]
for spec in w['candidate_sources']:
    for x in read(spec['path'])['records']:
        ident=x['id']
        if ident not in allowed:continue
        kind=spec['record_kind']
        if kind=='from-record':kind=x['record_kind']
        o=w.get('operative_record_qualifications',{}).get(ident,{})
        statement=x.get('statement',x.get('claim',x.get('question')))
        remaining=(x.get('question',statement) if kind=='pending-question' else
                   x.get('remaining_operand',x.get('residual',x.get('residuals'))))
        if isinstance(remaining,list):remaining=' '.join(remaining)
        statement=o.get('statement',statement);remaining=o.get('remaining_operand',remaining)
        assert isinstance(statement,str) and isinstance(remaining,str),(ident,statement,remaining)
        guards=copy.deepcopy(x.get('guards',[]))
        if isinstance(guards,str):guards=[guards]
        assert isinstance(guards,list) and all(isinstance(g,str) for g in guards)
        guards+=o.get('additional_guards',[])
        guards+=['All exact receiver/source/coefficient/domain/variance qualifications of the root adjudication remain operative; no broader original completion test is closed.']
        ev=[]
        for p in x.get('evidence',[]):
            actual=pin(p['path']);assert actual['sha256']==p['sha256'] and actual['bytes']==p['bytes'];ev.append(actual)
        ev += [pin(spec['path']),note]+review['reviews']
        ev += [pin(p) for p in o.get('additional_evidence_paths',[])]
        r=dict(schema='ReviewedTypedMathematics-v1',id=ident,campaign='Theory377',
            integration_lane=spec['lane'],record_kind=kind,parents=copy.deepcopy(o.get('parents',x['parents'])),
            statement=statement,remaining_operand=remaining,guards=guards,evidence=ev,
            status='pending' if kind=='pending-question' else 'scoped-accepted',
            authority_class='accepted-research-question' if kind=='pending-question' else w['authority_by_id'][ident],
            original_advisory_authority=x.get('authority_class',x.get('advisory_authority_class')),
            original_advisory_record=copy.deepcopy(x),
            origin='Explicit root receiver-local decision after fresh skeptical review; no first-origin or automatic promotion.',
            root_adjudication_required=False,full_parent_closed=False,original_completion_tests_pending=True,
            semantic_executable=False,native_ports=0,receiver_scope_binding=False,native_input_inferred=False,
            automatic_promotions=0)
        assert r['parents'] and set(r['parents'])<=parents
        records.append(r)
assert {r['id'] for r in records}==allowed
assert len(records)==len(allowed)
# Each unfinished operand receives explicit existing binding targets or an
# explicitly accepted new question. Do not manufacture one duplicate question
# for every result.
links=[]
for r in records:
    if r['record_kind']!='scoped-result':continue
    decision=w['residual_targets'][r['id']]
    assert decision.get('existing_bindings') or decision.get('new_pending_records'),r['id']
    links.append(dict(scoped_record=r['id'],literal_remaining_operand=r['remaining_operand'],
        existing_bindings=decision.get('existing_bindings',[]),
        new_pending_records=decision.get('new_pending_records',[]),
        completed_subtests=decision.get('completed_subtests',[]),
        remaining_operands=decision.get('remaining_operands',[]),
        parent_question_guards=decision.get('parent_question_guards',[]),
        cross_line_guard_bindings=decision.get('cross_line_guard_bindings',[]),
        next_action=decision.get('next_action'),
        root_residual_decision=pin('campaign-code/theory377/root/root-residual-decisions-v1.json'),
        full_parent_closed=False,root_manual_disposition=True))
freeze('campaign-code/theory377/root/selected-records-input-v1.json',dict(records=records,explicit_root_whitelist=pin('campaign-code/theory377/root/explicit-root-whitelist-v1.json'),automatic_promotions=0))
freeze('campaign-code/theory377/root/residual-handoff-v1.json',dict(rows=links,standalone_pending=[r['id'] for r in records if r['record_kind']=='pending-question' and r['id'] not in {i for z in links for i in z['new_pending_records']}],literal_residual_reuse_not_question_omission=True,all_original_parents_pending=True,automatic_promotions=0))
coords=[[r['id'],r['id'],dict(actual_receiver=r['statement'],open_comparison=r['remaining_operand'])] for r in records if r['record_kind']=='scoped-result']
freeze('campaign-code/theory377/root/coordinate-specs-v1.json',dict(coordinates=coords,automatic_promotions=0))
print(json.dumps(dict(status='ROOT-SELECTION-FROZEN',scoped=len(coords),pending=len(records)-len(coords),records=len(records))))
