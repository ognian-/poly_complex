"""Independent cheap parsed publication checks; no mathematical replay/promotion."""
import json,gzip,hashlib,collections,sys
from pathlib import Path
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent
cache={}; digests={}; failures=[];ref_checks=0;pointer_checks=0

def raw(p):return (R/p).read_bytes()
def pin(p):
 if p not in digests:
  b=raw(p);digests[p]={'path':p,'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
 return digests[p]
def read(p):
 if p not in cache:
  b=raw(p);cache[p]=json.loads(gzip.decompress(b) if p.endswith('.gz') else b)
 return cache[p]
def canonical(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def pointer(obj,s):
 for t in s.split('/')[1:]:
  t=t.replace('~1','/').replace('~0','~');obj=obj[int(t)]if isinstance(obj,list)else obj[t]
 return obj
def walk(o,at):
 global ref_checks,pointer_checks
 if isinstance(o,dict):
  if {'path','sha256','bytes'}<=o.keys():
   ref_checks+=1
   try:
    p=pin(o['path'])
    if any(o[k]!=p[k]for k in ['sha256','bytes']):failures.append([at,'manifest mismatch',o['path'],o,p])
   except Exception as e:failures.append([at,'manifest inaccessible',str(e)])
  if 'manifest'in o and 'json_pointer'in o:
   pointer_checks+=1
   try:
    value=pointer(read(o['manifest']['path']),o['json_pointer'])
    if 'canonical_sha256'in o and hashlib.sha256(canonical(value)).hexdigest()!=o['canonical_sha256']:failures.append([at,'canonical pointer mismatch'])
   except Exception as e:failures.append([at,'pointer invalid',str(e)])
  for k,v in o.items():walk(v,at+'/'+k)
 elif isinstance(o,list):
  for i,v in enumerate(o):walk(v,at+'/'+str(i))
def check(label,value):
 checks.append({'check':label,'passed':bool(value)})
 if not value:failures.append([label,'failed'])
checks=[]
suffix=sys.argv[1]if len(sys.argv)>1 else'v1'
selected_path=f'campaign-code/theory388/root/selected-records-input-{suffix}.json'
S=read(selected_path)['records']; ids={r['id']for r in S}; coords=read('campaign-code/theory388/root/coordinate-specs-v1.json')['coordinates'];P=read('campaign-code/theory388/root/record-target-policy-v1.json')['targets']
check('62 distinct selected records',len(S)==len(ids)==62)
check('62 unique coordinate IDs and exact selected correspondence',len(coords)==len({c[0]for c in coords})==len({c[1]for c in coords})==62 and {c[1]for c in coords}==ids)
check('all 57 requested tests explicitly represented',set(t for r in S for t in r['test_ordinals'])==set(range(1,58)))
check('all 46 zero-based literal source actions explicitly represented',set(a['source_action_ordinal']for r in S for a in r['source_action_results']if 'source_action_ordinal'in a)==set(range(46)))
check('no selected broad parent or original completion promoted',all(r['full_parent_closed']is False and r['automatic_promotions']==0 and r['original_completion_tests_pending']is True for r in S))
check('54 primary test target sets exactly root narrow policy',all(r['parents']==P[str(r['test_ordinal'])]for r in S if 'test_ordinal'in r))
reg_path='atlas-deltas/theory388/checked-source-services-v1.json';reg=read(reg_path);oldreg=read('atlas-deltas/theory387/checked-source-services-v1.json');new=reg['services'][134:];names={v['id']for v in new}
check('old134 service contracts byte-object preserved',reg['services'][:134]==oldreg['services'])
check('21 unique new services exactly referenced by selected records',len(new)==len(names)==21 and names=={s for r in S for s in r['callable_services']})
check('new checked services no native composability claim',all(v['native_composable']is False and v['native_source_port']is False and v['automatic_promotions']==0 for v in new))
qpath='campaign-code/theory388/root/reviewed-record-receiver-qualifications-v2.json';Q=read(qpath)['qualifications'];oldQ=read(read(qpath)['previous_qualifications']['path'])['qualifications']
check('old qualification prefix retained',Q[:len(oldQ)]==oldQ)
for q in Q[len(oldQ):]:
 hist=read(q['historical_record_manifest']['path'])['records'];rec=next(r for r in hist if r['id']==q['record_id'])
 check('historical K3 record preserved '+q['record_id'],q['historical_statement']==q['current_statement']==rec['statement'] and q['historical_guards']==rec['guards'] and hashlib.sha256(canonical(rec)).hexdigest()==q['historical_record_sha256'])
L=read('campaign-code/theory388/root/local-debt-lifecycle-v1.json');prev=read(L['prior_current_lifecycle']['path'])
check('94 inherited whole-binding completions preserved exactly',len(L['completed_bindings'])==94 and L['completed_bindings']==prev['completed_bindings'])
check('no new whole-binding completion',L['new_exact_local_discharges']==0)
for p in [selected_path,'campaign-code/theory388/root/coordinate-specs-v1.json','campaign-code/theory388/root/root-residual-decisions-v1.json','campaign-code/theory388/root/residual-handoff-v1.json',reg_path,qpath]:walk(read(p),p)
report={'schema':'Theory388PublicationParsedAudit-v1','root_adjudicated':False,'automatic_promotions':0,'checks':checks,'failures':failures,'input_files':[pin(p)for p in [selected_path,'campaign-code/theory388/root/coordinate-specs-v1.json',reg_path,qpath]],'reference_occurrences_checked':ref_checks,'unique_files_hashed':len(digests),'JSON_pointers_resolved':pointer_checks,'interpretation':'References and cross-file authority/coverage invariants only. Not independent mathematical validation.','status':'PASS'if not failures else'FAIL'}
(O/f'parsed-input-audit-{suffix}.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({k:report[k]for k in ['status','reference_occurrences_checked','unique_files_hashed','JSON_pointers_resolved','failures']},indent=2))
