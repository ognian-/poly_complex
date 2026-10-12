"""Lossless references plus narrow receiver targets; creates no admission."""
from pathlib import Path
from hashlib import sha256
import copy,json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory387/'
def read(p): return json.loads((R/p).read_bytes())
def pin(p):
    p=Path(p);p=p.relative_to(R) if p.is_absolute() else p
    b=(R/p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def phrase(x):
    return ' '.join(x) if isinstance(x,list) else str(x)
targets=read(D+'root/record-target-policy-v1.json')['targets']
rows=[]
for lane in ['integral-history','geometry','analytic']:
    ap=D+'continuity-prep/assignment-'+lane+'-v1.json';assignment=read(ap)
    tests={t['original_ordinal']:(i,t['original_test']) for i,t in enumerate(assignment['tests'])}
    if lane=='integral-history':
        cp=D+lane+'/candidate-records-v1.json'
    elif lane=='geometry':cp=D+lane+'/candidate-records-v1.json'
    else:cp=D+lane+'/proposed-records-v1.json'
    for ci,old in enumerate(read(cp)['records']):
        n=old.get('test_ordinal',old.get('ordinal'))
        if n is None:n=int(old['id'].split('-')[2])
        ti,t=tests[n];parents=targets[str(n)]
        bindings=[dict(commitment_id=b['commitment_id'],facet_id=b['facet_id'])
            for b in t['existing_bindings'] if b['commitment_id'] in parents]
        ev=copy.deepcopy(old.get('evidence',old.get('source_receipts',[])))
        proof=pin(D+lane+('/derivations-v1.md' if lane=='geometry' else '/primary-proofs-v1.md'))
        ev += [proof,pin(cp)]
        remaining=old.get('remaining_operand',old.get('residual',t['missing_producer_and_reopening_trigger']))
        rows.append(dict(id=old['id'],statement=phrase(old.get('statement',old.get('result'))),
            integration_lane=lane,test_ordinal=n,parents=parents,
            watched_facets=sorted({b['facet_id'] for b in bindings}),existing_bindings=bindings,
            parent_question_guards=[dict(commitment_id=p,guard='Only the displayed scoped receiver is constructed; the original parent completion test remains.') for p in parents if not any(b['commitment_id']==p for b in bindings)],
            evidence=list({r['path']:r for r in ev}.values()),written_proof=proof,
            prospective_test=dict(manifest=pin(ap),json_pointer='/tests/'+str(ti)+'/original_test',full_record_preserved=True),
            original_candidate=dict(manifest=pin(cp),json_pointer='/records/'+str(ci),full_record_preserved=True),
            remaining_operand=phrase(remaining),guards=[t['broader_nonclaim'],
                'Historical source/receiver guards and all original completion tests remain; shared families are not independent binding experiments.'],
            source_proximity_does_not_create_edges=True,callable_services=[]))
for old in read(D+'root/metric-candidate-records-v1.json')['records']:
    q=copy.deepcopy(old);q['integration_lane']='root';rows.append(q)
for q in rows:
    q.update(schema='ReviewedTypedMathematics-v1',campaign='Theory387',
        record_kind='scoped-result',authority_class='root-review-pending',
        status='candidate-awaiting-independent-review-and-root-admission',root_adjudicated=False,
        root_adjudication_required=True,semantic_executable=False,native_ports=0,
        native_input_inferred=False,receiver_scope_binding=False,full_parent_closed=False,
        original_completion_tests_pending=True,automatic_promotions=0)
assert len(rows)==len({r['id'] for r in rows})==61
out=dict(records=rows,root_adjudicated=False,automatic_promotions=0,
    selection_status='Review draft only. Two independent-review discoveries are separate and will be admitted only after root reconstruction.')
p=R/D/'root/selected-records-draft-v1.json';data=json.dumps(out,indent=2,sort_keys=True,ensure_ascii=False)+'\n'
if p.exists():assert p.read_text()==data,'immutable draft; use a new version'
else:p.write_text(data)
print(json.dumps(dict(status='DRAFT-ONLY',records=len(rows),automatic_promotions=0)))
