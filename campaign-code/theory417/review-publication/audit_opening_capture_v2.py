#!/usr/bin/env python3
"""Independent read-only opening audit. Writes only this review directory.

The positive installed load_capture run substitutes an explicit in-memory
root-support fixture because this is pre-adoption review, not root adoption.
All captured opening files and predecessor artifacts remain actual pinned bytes.
"""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
from collections import Counter
import json,sys,gzip,importlib.util
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3]
D='campaign-code/theory417/';O=D+'review-publication/'
sys.path.insert(0,str(R/D/'publication-prep'))
import campaign_context_v1 as context
from compact_questions_v1 import resolve_questions,current_contexts,context_inventory

def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b) if p.endswith('.gz') else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,j):
 assert p.startswith(O);(R/p).write_text(json.dumps(j,sort_keys=True,indent=2)+'\n');return pin(p)
def need(x,msg):
 if not x:raise ValueError(msg)
def checkpin(ref):
 b=(R/ref['path']).read_bytes()
 if ref['path']=='discovery-frontier/commitments-v1.jsonl':b=b[:ref['bytes']]
 need(len(b)==ref['bytes'] and sha256(b).hexdigest()==ref['sha256'],'stale pin: '+ref['path'])
def tree(j):
 if type(j)is dict:
  if {'path','bytes','sha256'}<=j.keys():checkpin(j)
  for v in j.values():tree(v)
 elif type(j)is list:
  for v in j:tree(v)
cap_path=D+'publication-engineering/opening-capture-advisory-v1.json';cap=read(cap_path)
scope=read(cap['execution_scope']['path']);op=read(scope['operative_binding_view']['path'])
rows=context_inventory(scope)['contexts'];pairs=[(r['commitment_id'],r['facet_id'])for r in rows]
hist={tuple(p)for p in op['all_historical_pairs']};pending={tuple(p)for p in op['operative_pairs']};completed={tuple(p)for p in op['completed_local_pairs']}
counts=dict(parents=len(resolve_questions(scope)),bindings=len(pending),facets=len({f for c,f in pending}),completed_inputs=len(completed),contexts=len(pairs),pending_contexts=sum(p in pending for p in pairs),completed_contexts=sum(p in completed for p in pairs))
need(not pending&completed and hist==pending|completed==set(pairs),'independent opening pair partition')
need(all(cap['counts'][k]==v for k,v in counts.items()),'independent count derivation differs')
need(all(len(op[k])==len(set(map(tuple,op[k]))) for k in ('all_historical_pairs','operative_pairs','completed_local_pairs')),'duplicate opening pairs')
tree(cap)
portfolio=read(cap['current_execution_test_portfolio']['path']);old=read(cap['inputs']['portfolio']['path'])
need(len(portfolio['tests'])==len(old['tests'])==cap['counts']['mandatory_tests'],'test population differs')
need({t['source']['json_pointer']for t in portfolio['tests']}=={'/tests/'+str(i)for i in range(len(old['tests']))},'test semantic identity omission')
need(all(t['source']['manifest']==cap['inputs']['portfolio']for t in portfolio['tests']),'test exact source manifest differs')
checks=[dict(name='independent binding/context/test counts and every captured pin',passed=True,expectation='accept')]
original_support=context.load_support;original_read=context.read_pinned

def run(mutate_capture=None,mutate_document=None):
 c=deepcopy(cap);virtual={}
 if mutate_document:
  key,fn=mutate_document;path=c[key]['path'];doc=read(path);fn(doc);virtual[path]=doc
  raw=json.dumps(doc,sort_keys=True).encode();c[key]=dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
 if mutate_capture:mutate_capture(c)
 virtual[O+'in-memory-capture-v1.json']=c
 def vr(root,ref):
  if ref['path']in virtual:return deepcopy(virtual[ref['path']])
  return original_read(root,ref)
 context.read_pinned=vr;context.load_support=lambda root:R and dict(capture={'path':O+'in-memory-capture-v1.json'})
 try:return context.load_capture(R)
 finally:context.read_pinned=original_read;context.load_support=original_support

def accept(name,fn):
 result=fn();checks.append(dict(name=name,passed=True,expectation='accept'));return result
def reject(name,fn):
 try:fn()
 except (ValueError,AssertionError,KeyError,TypeError)as e:checks.append(dict(name=name,passed=True,expectation='reject',error=str(e)))
 else:raise AssertionError('hostile accepted: '+name)
def setkey(k,v):return lambda j:j.__setitem__(k,v)
actual=accept('installed load_capture with actual pinned documents and explicit support-adoption fixture',run)
for k,v in [('campaign',416),('previous_campaign',415),('successor_campaign',419),('automatic_promotions',False),('automatic_promotions',1),('previous_checked_service_count',277),('first_work_number',42515),('opening_ledger_suffix_events',2),('opening_ledger_suffix_sha256','0'*64),('ledger_events',4056),('previous_ledger_suffix_events',2),('authorized_campaigns',[414,415,416]),('requested_campaign_count',5),('campaign_index',3)]:
 reject('capture mutation '+k,lambda k=k,v=v:run(setkey(k,v)))
for key,field,value in [('actual_opening_execution','status','PREVIEW'),('actual_opening_execution','scope',cap['complete_predecessor_scope']),('actual_opening_execution','validation',cap['baseline']),('opening_validation','status','FAIL'),('opening_helper_adoption','root_adjudicated',False),('opening_helper_adoption','adjudicated_by','reviewer'),('opening_helper_adoption','automatic_promotions',1)]:
 reject('actual opening mutation '+key+'/'+field,lambda k=key,f=field,v=value:run(mutate_document=(k,setkey(f,v))))
reject('opening advisory cannot replace exact root opening role',lambda:run(setkey('authoritative_opening_roles',cap['opening_qualification'])))
reject('changed actual opening apply digest',lambda:run(lambda c:c['actual_opening_execution'].__setitem__('sha256','0'*64)))
# These explicitly document inherited non-general schemas, without certifying them.
limitations=[]
for name,fn in [('capture schema metadata is not independently gated by installed loader',lambda:run(setkey('schema','incorrect'))),('opening helper promotion Boolean compares equal to zero in installed loader',lambda:run(mutate_document=('opening_helper_adoption',setkey('automatic_promotions',False))))]:
 try:fn()
 except (ValueError,AssertionError,KeyError,TypeError):checks.append(dict(name=name,passed=True,expectation='reject'))
 else:limitations.append(name)
need(cap['schema']=='Theory417PublicationOpeningCapture-v1' and type(read(cap['opening_helper_adoption']['path'])['automatic_promotions'])is int,'actual schema/promotion type invalid')
cp=put(O+'opening-capture-checks-v2.json',dict(schema='Theory417IndependentOpeningCaptureChecks-v1',automatic_promotions=0,checks=checks,limitations=limitations))
report=dict(schema='Theory417IndependentOpeningCaptureReview-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,independent_of_primary=True,scope='Actual opening capture and immutable prefix/count semantics; no root support adoption or mathematical authority.',capture=pin(cap_path),capture_helper=pin(D+'publication-engineering/prepare_support_advisory_v1.py'),installed_loader=pin(D+'publication-prep/campaign_context_v1.py'),audit_program=pin(O+'audit_opening_capture_v2.py'),checks=cp,counts=counts,positive_checks=sum(c['expectation']=='accept' for c in checks),hostile_checks=sum(c['expectation']=='reject'for c in checks),actual_root_support_adopted=(R/D/'root/publication-support-v1.json').exists(),positive_fixture_kind='Actual pinned capture and predecessor files; only load_support replaced by an explicit in-memory root-adoption fixture.',preserved_history=True,all_captured_pins_exact=True,all89_test_semantic_source_pointers_complete=True,limitations=limitations,remaining_requirements=['Final helper pin review after engineering adaptation','Actual root support adoption','Actual selected records and root binding admission','Actual successor and official commitment checks','Actual public library/native/search/manual review'],substantive_research_effort=0,protected_paper_to_execution_effort=0,effort_note='Publication audit is administrative and earns no research or source implementation credit.')
put(O+'opening-capture-advisory-v2.json',report)
print(json.dumps({k:report[k]for k in ('status','counts','positive_checks','hostile_checks','limitations')}))
