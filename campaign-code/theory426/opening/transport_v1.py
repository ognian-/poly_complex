#!/usr/bin/env python3
"""Theory426-only staging over reviewed logical ledger and recursive portfolio APIs.
No publication or pointer mutation. Installation requires exact root admission and
independent review of this source, then root's exact staged-preview admission.
"""
from pathlib import Path
from hashlib import sha256
import argparse,copy,json,sys
ROOT=Path(__file__).resolve().parents[3]
OWN='campaign-code/theory426/opening/'
DEPS={
 'campaign-code/theory425/publication-engineering/common_v1.py':'d3ec9f0f3d87816c9f98013a3d5a6290b224b0fa2ada1fb89f5ff5b1deb5de66',
 'campaign-code/theory425/publication-engineering/materialize_successor_v1.py':'d93f1da0aabb2a6d368c4023c608afa90905e11b4da6dc9764870222740daf38',
 'campaign-code/theory424/ledger-engineering/segmented_ledger_v1.py':'bf5ef2774c3af611e501d867bf81789fd98d2f38e00909fba67b1293a0abd8c1',
 'campaign-code/theory424/ledger-engineering/research_commitments_segmented_v1.py':'43f9bb13cd6e6e20e9503e5c90c567d2204de0b7804d121d75328855fb0cdf94'}
for p,h in DEPS.items():
 if sha256((ROOT/p).read_bytes()).hexdigest()!=h:raise ValueError('Changed dependency: '+p)
sys.path.insert(0,str(ROOT/'campaign-code/theory425/publication-engineering'))
from common_v1 import Store,pin,need,canonical,location,ref
sys.path.insert(0,str(ROOT/'campaign-code/theory424/ledger-engineering'))
import segmented_ledger_v1 as L
import research_commitments_segmented_v1 as C
SELF=OWN+'transport_v1.py'
SCOPE=OWN+'scope-v1.json'
CURRENT_CONTRACT_FIELDS=['paper_to_execution_allocation','campaign_success_criteria','campaign_hostile_controls','campaign_nonclaims','campaign_goal','campaign_goal_status','goal_continuation','mathematical_scope','primary_frontier','successor_campaign','successor_opened','complete_successor_freeze_pending']

def current_headers(scope,old,contract,contract_pin):
 """Replace operative headers only; original question and operand payloads survive."""
 historical=CURRENT_CONTRACT_FIELDS+['blind_halo','prospective_research_contract','prospective_campaign_contract','campaign_opened']
 scope['historical_theory425_opening_metadata']={k:copy.deepcopy(old.get(k))for k in historical}
 for k in CURRENT_CONTRACT_FIELDS:
  need(k in contract,'Missing prospective current field: '+k);scope[k]=copy.deepcopy(contract[k])
 need(contract['campaign_goal_status']=='active','Enclosing goal must remain active')
 need(contract['successor_campaign']==427 and contract['successor_opened']is False and contract['complete_successor_freeze_pending']is True,'Current426 successor must remain unopened427')
 scope['prospective_research_contract']=copy.deepcopy(contract_pin)
 scope['prospective_campaign_contract']=copy.deepcopy(contract_pin)
 scope['campaign_opened']=True

def write(path,value,raw=False):
 need(path.startswith(OWN),'Write outside owned staging')
 data=value if raw else canonical(value);need(len(data)<100_000_000,'Physical cap')
 p,_=location(path);p.parent.mkdir(parents=True,exist_ok=True)
 need(not p.exists() or p.read_bytes()==data,'Immutable output conflict: '+path)
 if not p.exists():p.write_bytes(data)
 return pin(path)

def admission(s,path):
 a=s.read(path)
 need(a.get('schema')=='Theory426OpeningAdmission-v1' and a.get('root_adjudicated')is True and a.get('adjudicated_by')=='root' and a.get('automatic_promotions')==0,'Explicit root opening admission required')
 need(a['implementation']==pin(SELF),'Helper changed')
 need(a['all_complete_successor_obligations_admitted']is True and a['predecessor_clean_push_verified']is True,'Complete scope and clean push admission required')
 need(a['goal_complete']is False and a['completed_campaigns']==[424,425],'Wrong enclosing goal state')
 need(type(a['baseline_commit'])is str and len(a['baseline_commit'])==40 and all(c in '0123456789abcdef' for c in a['baseline_commit']),'Actual commit required')
 for k in ['successor','clean_closure','blind_admission','prospective_contract','helper_review','predecessor_pointer']:
  s.observe(a[k])
 for p in a['predecessor_authority_inputs']:s.observe(p)
 review=s.checked(a['helper_review'])
 need(review.get('status') in ['PASS','PASS-WITH-EXPLICIT-GUARDS'] and review.get('implementation')==a['implementation'],'Independent exact helper review required')
 scope=s.checked(a['successor']);need(scope['campaign']=='Theory426' and scope['successor_opened']is False,'Expected unopened426')
 need(scope['counts']['current_discoveries']==1261 and scope['counts']['current_discovery_consumer_pairs']==7324,'Late addendum counts missing')
 need(scope['mandatory_successor_addenda_must_be_materialized']is True,'Late addendum missing')
 return a,scope

def prepare(path,version):
 s=Store();a,old=admission(s,path)
 # Pin every explicit current operand without expanding old immutable history.
 for key in ['current_search_configuration','current_manual','current_execution_test_portfolio','completed_scoped_operand_metadata']:
  s.observe(old[key])
 for p in old['mandatory_successor_addenda']:s.observe(p)
 for v in old['complete_current_inputs'].values():
  for p in (v if type(v)is list else [v]):s.observe(p)
 snap=L.LedgerSnapshot(ROOT);snap.verify_prefix(old['opening_prefix'],old['opening_event_count'])
 need(snap.manifest['logical']['events']==old['opening_event_count'],'Unreconciled events after predecessor closure')
 canonical_checker,cache_module,_=C.load_canonical();events=list(snap.iter_events())
 canonical_checker.validate_scope(events,old);items=canonical_checker.project(events)
 scope_id='theory426-complete-execution-scope-v1'
 event=dict(schema='ResearchCommitmentEvent-v1',sequence=len(events)+1,event='change',scope_id=scope_id,
  reason='Open the complete reviewed425 successor under the same424–427 goal after blind benchmark freeze.',
  evidence=[a['successor'],a['clean_closure'],a['blind_admission'],a['prospective_contract']],
  changes=dict(lines=sorted({line for cid in old['carried_commitment_ids']for line in items[cid]['lines']}),inputs=['Theory426-complete-successor-opening'],commitment_ids=old['carried_commitment_ids']),automatic_promotions=0)
 plan=L.prepare_append(snap,L.encode(event))
 scope=copy.deepcopy(old)
 scope.update(scope_id=scope_id,campaign='Theory426',campaign_index=3,opening_event_count=len(events)+1,
  opening_prefix=plan.snapshot.prefix(),previous_successor=a['successor'],actual_clean_baseline_commit=a['baseline_commit'],
  completed_campaigns_in_batch=[424,425],blind_halo=a['blind_admission'],prospective_campaign_contract=a['prospective_contract'],
  execution_status='Theory426 open; all inherited questions, facets, sources and late addenda remain mandatory.',
  campaign_scope_achieved=False,goal_scope_achieved=False,goal_complete=False,enclosing_goal_still_active=True,
  opening_root_admission=pin(path),opening_independent_helper_review=a['helper_review'])
 contract=s.checked(a['prospective_contract'])
 current_headers(scope,old,contract,a['prospective_contract'])
 scope['closure_evidence']={};scope['closure_evidence_status']='Not executed; predecessor closure evidence remains at exact previous_successor.'
 out={SCOPE:canonical(scope),**plan.outputs}
 overlay={**plan.outputs,SCOPE:out[SCOPE]}
 staged=L.LedgerSnapshot(ROOT,plan.manifest_ref,overlay=overlay)
 check=C.run(staged,'validate',SCOPE);need(check['status']=='PASS','Canonical staged scope validation failed')
 rows=[]
 for dest,raw in out.items():
  sp=write(OWN+f'staged-v{version}/'+dest,raw,True)
  rows.append(dict(destination=dest,staged=sp,expected=L.pin_bytes(dest,raw),ledger_output=dest!=SCOPE))
 s.finish();snap.finish()
 result=dict(schema='Theory426OpeningStage-v1',status='STAGED-CANONICAL-PASS-ROOT-INSTALLATION-REQUIRED',implementation=pin(SELF),root_admission=pin(path),
  base_manifest=snap.manifest_ref,opening_manifest=plan.manifest_ref,new_alias=plan.alias.decode(),outputs=rows,
  canonical_staged_validation=check,inputs=list(s.pins.values()),dependencies=[pin(p)for p in DEPS],
  unchanged_complete_counts=scope['counts'],scope=L.pin_bytes(SCOPE,out[SCOPE]),automatic_promotions=0,goal_complete=False)
 return write(OWN+f'stage-v{version}.json',result)

def install(stagepath,admissionpath,root_only):
 need(root_only,'Root-only operation')
 s=Store();m=s.read(stagepath);a=s.read(admissionpath)
 need(m.get('schema')=='Theory426OpeningStage-v1','Wrong staged schema')
 need(a.get('schema')=='Theory426OpeningInstallationAdmission-v1' and a.get('root_adjudicated')is True and a.get('adjudicated_by')=='root' and a.get('automatic_promotions')==0,'Explicit root staged-preview admission required')
 need(a['stage']==pin(stagepath) and a['implementation']==pin(SELF) and a['opening_admission']==m['root_admission'],'Preview/helper/admission mismatch')
 admission(s,m['root_admission']['path'])
 need(m['implementation']==pin(SELF),'Staged implementation changed')
 for p in m['dependencies']+m['inputs']:s.observe(p)
 outputs={};suffix=None
 for row in m['outputs']:
  s.observe(row['staged']);raw=(ROOT/row['staged']['path']).read_bytes();dest=row['destination']
  need(dest not in outputs and L.pin_bytes(dest,raw)==row['expected'],'Duplicate or changed staged output')
  need(row['staged']['path'].startswith(OWN+'staged-v') and row['staged']['path'].endswith('/'+dest),'Invalid staging path')
  need(row['ledger_output']==(dest!=SCOPE),'Incorrect output role')
  if dest!=SCOPE:need(dest.startswith(L.DIRECTORY+'/'),'Unexpected destination')
  if dest.endswith('.jsonl'):need(suffix is None,'Multiple opening suffixes');suffix=raw
  target,_=location(dest);need(not target.exists() or target.read_bytes()==raw,'Immutable destination conflict')
  outputs[dest]=raw
 need(SCOPE in outputs and len(outputs)==3 and suffix is not None,'Expected exactly scope, suffix and manifest')
 s.finish()
 with L.root_lock(ROOT)as lock:
  current=L.LedgerSnapshot(ROOT)
  if current.manifest_ref==m['opening_manifest']:
   need((ROOT/SCOPE).read_bytes()==outputs[SCOPE],'Installed scope mismatch');current.finish();result=dict(status='ALREADY-INSTALLED',manifest=current.manifest_ref)
  else:
   need(current.manifest_ref==m['base_manifest'],'Changed ledger head')
   plan=L.prepare_append(current,suffix)
   need(plan.manifest_ref==m['opening_manifest'] and plan.alias.decode()==m['new_alias'] and plan.outputs=={k:v for k,v in outputs.items()if k!=SCOPE},'Rebuilt ledger preview differs')
   s.finish()
   L.atomic_write(ROOT,SCOPE,outputs[SCOPE],immutable=True)
   result=L.install(plan,lock)
 check=C.run(L.LedgerSnapshot(ROOT,m['opening_manifest']),'validate',SCOPE)
 need(check['status']=='PASS','Actual canonical scope failed')
 s.finish()
 return dict(status='INSTALLED-CANONICAL-PASS',ledger=result,scope=pin(SCOPE),canonical=check,authoritative_frontier_pointer_not_modified=True,automatic_promotions=0,goal_complete=False)

if __name__=='__main__':
 p=argparse.ArgumentParser();sub=p.add_subparsers(dest='command',required=True)
 q=sub.add_parser('prepare');q.add_argument('--admission',required=True);q.add_argument('--version',type=int,default=1)
 q=sub.add_parser('install');q.add_argument('--stage',required=True);q.add_argument('--admission',required=True);q.add_argument('--root-only',action='store_true')
 a=p.parse_args();print(json.dumps(prepare(a.admission,a.version)if a.command=='prepare' else install(a.stage,a.admission,a.root_only),indent=2))
