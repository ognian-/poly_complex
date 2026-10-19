#!/usr/bin/env python3
"""Read-only logical-ledger preparation; writes only owned immutable artifacts.
No install, live pointer, atlas, grammar or mathematical promotion operation.
"""
import argparse
import copy
import importlib
import json
from hashlib import sha256
from pathlib import Path
import sys
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
OWN = Path(__file__).resolve().parent
CFG = json.loads((OWN/'configuration-v1.json').read_text())
sys.path.insert(0,str(ROOT/'campaign-code/theory424/ledger-engineering'))
import segmented_ledger_v1 as L
import research_commitments_segmented_v1 as C

def need(ok, msg):
    if not ok: raise ValueError(msg)

def pin(path):
    path=Path(path); raw=path.read_bytes()
    return L.pin_bytes(path.relative_to(ROOT).as_posix(),raw)

def write(path, data):
    path=Path(path); need(path.resolve().is_relative_to(OWN), 'Output outside owned directory')
    raw=data if isinstance(data,bytes) else L.encode(data)
    need(len(raw)<L.CAP,'Output cap')
    need(not path.exists() or path.read_bytes()==raw,'Immutable output conflict: '+str(path))
    path.parent.mkdir(parents=True,exist_ok=True)
    if not path.exists(): path.write_bytes(raw)
    return pin(path)

def checked(ref):
    p=ROOT/ref['path']; need(pin(p)==ref,'Changed input '+ref['path'])
    return json.loads(p.read_bytes())

def prepare(out):
    for ref in CFG['dependencies']: checked(ref) if ref['path'].endswith('.json') else need(pin(ROOT/ref['path'])==ref,'Changed dependency '+ref['path'])
    base=checked(next(p for p in CFG['dependencies'] if p['path']==CFG['source_scope']))
    pointer=checked(next(p for p in CFG['dependencies'] if p['path']=='research-frontier-current.json'))
    snap=L.LedgerSnapshot(ROOT)
    snap.verify_prefix(base['opening_prefix'],base['opening_event_count'])
    need(snap.manifest['logical']['events']==base['opening_event_count'],'Unreconciled live ledger growth')
    canonical,_,_=C.load_canonical()
    prior=list(snap.iter_events()); items=canonical.project(prior)
    need(len(items)==78 and sum(x['status']!='closed' for x in items.values())==63,'Prior ledger counts')
    canonical.validate_scope(prior,base)
    broad=base['carried_commitment_ids']; need(len(broad)==63,'Broad parents')
    need(base['counts']['tests']==89 and base['counts']['literal_variants']==601 and base['counts']['historical_contexts']==5353,'Inherited tests/variants/context inventory changed')
    supplements=[checked(x) for x in pointer['pending_discussion_supplements']]
    need(len(supplements)==2 and len(pointer['mandatory_successor_addenda'])==7,'Both supplements/seven addenda required')
    sources=[(supplements[0]['receiver_leads'],'receiver-transfer'),(supplements[0]['source_triage'],'source-triage'),(supplements[1]['source_triage'],'source-triage')]
    inventory=[]; events=[]; contexts=[]; variants=[]
    for source,kind in sources:
        need(pin(ROOT/source['path'])==source,'Changed source question metadata')
        for lineno,line in enumerate((ROOT/source['path']).read_text().splitlines(),1):
            row=json.loads(line); cid=row['id']; parents=row['parent_commitment_ids']
            need(cid not in items and parents and set(parents)<=set(broad),'Unknown parent/duplicate child '+cid)
            exact={'manifest':source,'line':lineno,'full_record_preserved':True}
            vv=row.get('question_variants',[])
            if kind=='receiver-transfer':
                need(vv,'Receiver has no variants')
                question='For every retained variant, adjudicate this exact source transfer: '+ ' | '.join(v['question'] for v in vv)
                action=' | '.join(v['first_test'] for v in vv)
            else:
                question=row.get('question','What substantive mechanism, hostile control or bounded non-match does the exact pinned source supply to the actual pending receiver portfolio?')
                action=row['first_test']
            facet_ids=[]
            for n,v in enumerate(vv if vv else [row],1):
                fid=cid+('-variant-'+str(n) if vv else '-source-triage')
                facet_ids.append(fid)
                facet={'facet_id':fid,'commitment_id':cid,'parent_commitment_ids':parents,'kind':kind,'variant_index':n-1 if vv else None,'exact_item':exact,'question':v.get('question',question),'completion_test':row['completion_test'],'first_test':v.get('first_test',action),'guards':copy.deepcopy(v.get('guards',row.get('guards',[]))),'falsifier':v.get('falsifier'),'status':'pending','question_closed':False,'cannot_close_parent':True,'reopening':row['reopening'],'automatic_promotions':0}
                variants.append(facet)
            for c in row.get('screening_contexts',row.get('contexts',[])):
                contexts.append({'child_commitment_id':cid,'context':copy.deepcopy(c),'exact_item':exact})
            inventory.append({'id':cid,'kind':kind,'parent_commitment_ids':parents,'exact_item':exact,'source_archive':row['source_archive'],'source_version':row.get('version','Unversioned retrieval snapshot; exact archive digest identifies bytes'),'facet_ids':facet_ids,'original_record':row,'status':'pending','question_closed':False,'source_execution_credit':0,'mathematical_execution_credit':0,'automatic_promotions':0})
            lines=sorted(set(x for p in parents for x in items[p]['lines']))
            events.append(dict(schema='ResearchCommitmentEvent-v1',sequence=len(prior)+len(events)+1,event='register',commitment_id=cid,status='pending',question=question,next_action=action,completion_test=row['completion_test'],lines=lines or ['search'],dependencies=parents,watch_lines=sorted(set(lines+['literature','search','all-lines'])),watch_inputs=[row['source_archive']['sha256'],row['reopening']],origin=[source],facets=facet_ids,parent_commitment_ids=parents,source_bound_kind=kind,source_item=exact,guards=['Every retained variant must receive a substantive pass; no source-proximity promotion.','Child completion never closes its broader parent.'],automatic_promotions=0))
    need(len(inventory)==251 and len({x['id'] for x in inventory})==251,'251 unique items')
    need(sum(x['kind']=='receiver-transfer' for x in inventory)==56 and len(variants)==270,'56 receiver items/75 variants+195triage facets')
    need(sum(x['kind']=='source-triage' for x in inventory)==195,'195 triage items')
    need({x['id'] for x in inventory if x['kind']=='receiver-transfer'}==set(supplements[0]['mandatory_question_ids']),'Receiver IDs differ')
    need({x['id'] for x in inventory if x['kind']=='source-triage'}==set(supplements[0]['mandatory_source_triage_ids']+supplements[1]['mandatory_source_triage_ids']),'Triage IDs differ')
    inv=write(out/'paper-item-inventory-v1.json',dict(schema='Theory434SourceBoundObligations-v1',items=inventory,facets=variants,contexts=contexts,inherited_context_inventory=base['current_context_projection']['original_complete_context_inventory'],automatic_promotions=0))
    suffix=b''.join(L.encode(e) for e in events)
    suffixpin=write(out/'registration-events-v1.jsonl',suffix)
    plan=L.prepare_append(snap,suffix)
    proposed=list(plan.snapshot.iter_events()); projected=canonical.project(proposed)
    need(len(projected)==329 and sum(x['status']!='closed' for x in projected.values())==314,'329 total/314 pending')
    scope=copy.deepcopy(base)
    # Historical counts and routing/input tables keep their exact established meaning.
    scope.update(scope_id='theory434-complete-execution-scope-v1',opening_event_count=len(proposed),opening_prefix=plan.snapshot.prefix(),carried_commitment_ids=broad+[x['id'] for x in inventory],must_attempt_commitment_ids=broad+[x['id'] for x in inventory],campaign_opened=False,successor_opened=False,registration_preparation_only=True,root_adjudicated=False,adjudicated_by=None)
    scope['execution_batches'].append(dict(name='wave46-source-bound-children',commitment_ids=[x['id'] for x in inventory],all_retained_variants_mandatory=True))
    scope['historical_theory433_mandatory_addenda']=copy.deepcopy(base['mandatory_successor_addenda'])
    scope['mandatory_successor_addenda']=copy.deepcopy(pointer['mandatory_successor_addenda'])
    scope['wave46_registration']={'inventory':inv,'registration_suffix':suffixpin,'consumed_supplements':copy.deepcopy(pointer['pending_discussion_supplements']),'counts':dict(historical_total_commitments=78,historical_pending_broad_parents=63,new_source_bound_children=251,current_total_commitments=329,current_pending_commitments=314,receiver_items=56,receiver_variants=75,source_triage_items=195,additional_facets=270),'closure_gate':'Run canonical segmented closure AND check_paper_coverage_v1.py; every pending facet passes substantively and is carried forward.','automatic_promotions':0}
    scope['theory434_goal_binding']={'status':'ROOT-MUST-BIND-CURRENT-AUTHORIZED-GOAL','historical_active_goal':copy.deepcopy(base.get('active_goal'))}
    canonical.validate_scope(proposed,scope)
    plan.snapshot.verify_prefix(scope['opening_prefix'],len(proposed)); plan.snapshot.finish(); snap.finish()
    scopepin=write(out/'scope-proposal-v1.json',scope)
    staged={}
    for path,raw in plan.outputs.items(): staged[path]=write(out/'logical-ledger-overlay'/path,raw)
    alias=write(out/'logical-ledger-overlay'/'alias-proposal.json',plan.alias)
    receipt={'schema':'Theory434OpeningContinuityProposal-v1','status':'PASS-PREPARATION-ONLY-ROOT-REVIEW-REQUIRED','automatic_promotions':0,'baseline_commit':CFG['baseline_commit'],'configuration':pin(OWN/'configuration-v1.json'),'scope':scopepin,'inventory':inv,'suffix':suffixpin,'base_manifest':snap.manifest_ref,'proposed_manifest':plan.manifest_ref,'staged_outputs':staged,'staged_alias':alias,'pending_commitments':314,'total_commitments':329,'historical_broad_parents':63,'paper_items':251,'receiver_variants':75,'triage_items':195,'inherited_execution_tests':89,'mandatory_addenda':7,'live_writes':False,'root_remaining':['Review all output bytes and helper; adopt registration via L.prepare_append/current snapshot and L.install under root_lock.','Bind actual authorized goal, authorization, prospective contract, frozen blind halo, role assignments and effort contract before execution scope freeze.','Update frontier pointer only after root adoption; legacy inherited discovery/source count fields remain historical portfolio counts.']}
    write(out/'proposal-v1.json',receipt)
    return receipt

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',default=str(OWN/'prepared-v1'));a=p.parse_args()
    print(json.dumps(prepare(Path(a.out)),indent=2))
