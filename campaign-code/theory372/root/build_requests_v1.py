"""Root opening checks and prospective requests; no mathematical promotion."""
from pathlib import Path
from hashlib import sha256
import importlib.util
import json

R = Path(__file__).resolve().parents[3]
def read(p): return json.loads((R/p).read_bytes())
def canon(x): return (json.dumps(x, sort_keys=True, ensure_ascii=False, separators=(',', ':'), allow_nan=False)+'\n').encode()
def pin(p):
    b=(R/p).read_bytes()
    return dict(path=p, bytes=len(b), sha256=sha256(b).hexdigest())
def freeze(p,x):
    b=canon(x); assert len(b)<100_000_000
    f=R/p;f.parent.mkdir(parents=True,exist_ok=True);f.open('xb').write(b)
    return pin(p)

scope=read('campaign-code/theory372/execution-scope-v1.json')
prior=read('planning/after-theory371/scope-v1.json')
assert scope['questions']==prior['questions']
assert len(scope['questions'])==63
seal=read('campaign-code/theory372/continuity-prep/delivery-seal-v2.json')
spec=importlib.util.spec_from_file_location('opening_reader',R/'campaign-code/theory372/continuity-prep/read_inventory_v1.py')
reader=importlib.util.module_from_spec(spec);spec.loader.exec_module(reader)
inv=read('campaign-code/theory372/continuity-prep/operative-inventory-v1.json')
for ref in inv['documents'].values(): assert pin(ref['path'])==ref
fullpairs={(q['commitment_id'],f['facet_id']) for q in scope['questions'] for f in q['current_facet_receiver_interpretations']}
assert len(fullpairs)==1609 and len({f for c,f in fullpairs})==402
assignments={lane:reader.lane_payload(lane) for lane in ['analytic','geometry','integral-history']}
actualpairs=[(x['original_operative_row']['commitment_id'],x['original_operative_row']['facet_id']) for a in assignments.values() for x in a['incidences']]
assert len(actualpairs)==len(set(actualpairs))==1609 and set(actualpairs)==fullpairs
assert sum(len(a['source_actions']) for a in assignments.values())==46
assert sum(len(x['complete_context_occurrences']) for a in assignments.values() for x in a['incidences'])==4525
for row in read('campaign-code/theory372/continuity-prep/historical-pin-qualifications-v1.json')['rows']:
    for key in ['draft','current_final','qualification']:assert pin(row[key]['path'])==row[key]
requests=[]
for i,q in enumerate(scope['questions']):
    requests.append(dict(request_id='parent:'+q['commitment_id'],kind='parent',identity=q['commitment_id'],
        query=q['question']+' '+str(q.get('current_parent_remaining_operand','')),
        parent_ids=[q['commitment_id']], original_completion_test=q['completion_test'],
        question_origin=dict(manifest=pin('campaign-code/theory372/execution-scope-v1.json'),json_pointer=f'/questions/{i}')))
for fid in sorted({f for c,f in fullpairs}):
    contexts=[(q,f) for q in scope['questions'] for f in q['current_facet_receiver_interpretations'] if f['facet_id']==fid]
    parents=sorted({q['commitment_id'] for q,f in contexts})
    q,f=contexts[-1]
    query=f.get('explicit_prospective_request') or f.get('question') or fid.replace('-',' ')+' '+str(f.get('current_remaining_operand',''))
    requests.append(dict(request_id='facet:'+fid,kind='facet',identity=fid,query=query,parent_ids=parents,
        full_contexts_in_pinned_inventory=True,context_occurrences=len(contexts),authority='Lexical proposal only; exact receiver guards remain unchanged'))
assert len(requests)==465
out=freeze('campaign-code/theory372/root/prospective-requests-v1.json',dict(
    schema='Theory372RootProspectiveRequestInventory-v1',complete_scope=pin('campaign-code/theory372/execution-scope-v1.json'),
    full_context_inventory=pin('campaign-code/theory372/continuity-prep/operative-inventory-v1.json'),
    requests=requests, source_actions=46, parents=63, facets=402, receiver_bindings=1609, automatic_promotions=0))
freeze('campaign-code/theory372/root/opening-coverage-adjudication-v1.json',dict(
    schema='Theory372RootOpeningCoverageAdjudication-v1',status='PASS',adjudicated_by='root',automatic_promotions=0,
    scope_questions_exactly_equal_predecessor=True,complete_original_parent_count=63,distinct_facets=402,
    operative_bindings=1609,full_context_occurrences=4525,literal_source_actions=46,
    all_lane_materializations_root_checked=True,historical_four_draft_final_qualifications_byte_checked=True,
    no_old_mathematics_replayed=True,complete_inventory=pin('campaign-code/theory372/continuity-prep/operative-inventory-v1.json'),
    source_first_requests=out,mathematical_authority_or_campaign_closure_claimed=False))
print(json.dumps(dict(status='OPENING-COVERAGE-PASS',requests=out)))
