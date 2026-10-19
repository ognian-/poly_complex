#!/usr/bin/env python3
"""Additional Wave46 facet gate. Canonical commitment closure is also mandatory.
This checks evidence consistency, not mathematical pertinence or truth.
"""
import argparse
import json
from hashlib import sha256
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]

def need(ok,msg):
    if not ok: raise ValueError(msg)

def check(inventory,attempts,successor):
    facets={f['facet_id']:f for f in inventory['facets']}
    rows=attempts['rows']; seen={r['facet_id']:r for r in rows}
    need(len(seen)==len(rows) and set(seen)==set(facets),'Every exact facet requires one authoritative current assessment')
    pending=[]
    for fid,f in facets.items():
        r=seen[fid]
        need(r.get('commitment_id')==f['commitment_id'],'Wrong child receiver')
        need(r.get('kind')==f['kind'],'Triage/receiver-transfer conflation')
        need(r.get('automatic_promotions')==0 and r.get('adjudicated_by')=='root','Root adjudication required')
        need(r.get('question_addressed')==f['question'] and r.get('completion_test_addressed')==f['completion_test'],'Question/completion predicate changed')
        for k in ['source_statement_location','source_hypotheses','actual_receiver','receiver_local_assessment','reopening_conditions','next_action']:
            need(bool(r.get(k)),'Missing substantive field '+k+': '+fid)
        need(r.get('outcome') in ['partial','blocked','closed'],'Invalid outcome')
        need(r.get('atlas_disposition') in ['published','candidate','bounded-obstruction','unchanged'],'Missing honest atlas disposition')
        need(r.get('evidence'),'No substantive evidence')
        for ref in r['evidence']:
            path=ROOT/ref['path'];need(path.resolve().is_relative_to(ROOT) and path.is_file(),'Evidence outside repository/missing')
            raw=path.read_bytes();need(len(raw)==ref['bytes'] and sha256(raw).hexdigest()==ref['sha256'],'Changed evidence')
        need(r.get('broader_parent_closed') is False,'Local child cannot close parent')
        if f['kind']=='receiver-transfer':
            need(r.get('transfer_disposition') in ['constructed','bounded-obstruction','pending-producer'],'Receiver-local transfer assessment required')
            need(r.get('receiver_guards_addressed'),'Receiver guards omitted')
        else:
            need(r.get('triage_disposition') in ['receiver-followup','bounded-nonmatch','pending-producer'],'Source triage disposition required')
            if r.get('triage_disposition')=='receiver-followup':need(r.get('registered_receiver_followup_ids'),'Triage transfer debt dropped')
        if r['outcome']=='blocked' or r.get('triage_disposition')=='pending-producer' or r.get('transfer_disposition')=='pending-producer':need(r.get('registered_producer_ids') and r.get('exact_missing_input'),'Unregistered blocker')
        if r['outcome']!='closed':pending.append(fid)
        else:need(r.get('completion_explanation'),'Unsupported scoped closure')
    need(set(successor['pending_facet_ids'])==set(pending),'Successor loses or invents unfinished facets')
    need({facets[f]['commitment_id'] for f in pending} <= set(successor['carried_commitment_ids']),'Pending facet lost its canonical child commitment')
    carried=set(successor['carried_commitment_ids'])
    for r in rows:
        need(set(r.get('registered_producer_ids',[])+r.get('registered_receiver_followup_ids',[])) <= carried,'Producer/receiver followup is not carried in canonical successor')
    return {'status':'PASS','facets':len(facets),'pending_facets':len(pending),'automatic_promotions':0,'mathematical_authority':'Root receiver-local adjudication; schema gate alone never promotes'}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ['inventory','attempts','successor']:p.add_argument('--'+k,required=True)
    a=p.parse_args();print(json.dumps(check(*[json.loads(Path(getattr(a,k)).read_text()) for k in ['inventory','attempts','successor']]),indent=2))
