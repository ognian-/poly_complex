"""Normalize advisory records for review; no admission, closure or publication."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory389/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 p=Path(p);p=p.relative_to(R) if p.is_absolute() else p;b=(R/p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def refs(x):
 if isinstance(x,list):return [v for y in x for v in refs(y)]
 if isinstance(x,dict):
  if 'path'in x and 'sha256'in x:
   p=Path(x['path'])
   if p.is_absolute() and not p.is_relative_to(R):return []
   q=pin(p);assert q['sha256']==x['sha256'];return [q]
  return [v for y in x.values() for v in refs(y)]
 return []
prior=read('campaign-code/theory388/root/successor-test-portfolio-v1.json')['tests']
old={r['id']:r for r in read('campaign-code/theory388/root/selected-records-input-v2.json')['records']}
assign=read(D+'continuity-prep/complete-assignment-v1.json');sup={t['ordinal']:t for t in assign['supplementary_tests']}
rows=[]
for lane,path,key in [('integral-history','integral-history/advisory-records-v1.json','records'),('geometry','geometry/per-test-results-v1.json',None),('analytic','analytic/proposed-records-v1.json','records'),('root','root/root-candidate-records-v1.json','records')]:
 path=D+path;pack=read(path);pack=pack[key] if key else pack
 for i,r in enumerate(pack):
  ns=r.get('test_ordinals',[r.get('test_ordinal') or next((n for n,t in sup.items() if t['id']==r.get('supplement_id')),None)]);assert all(type(n)is int for n in ns),(r['id'],ns)
  inherited=[prior[n-1] for n in ns if n<=59]
  consumed=sorted({ident for t in inherited for ident in t['consumes_record_ids']})
  ps=r.get('parents') or sorted({p for ident in consumed for p in old[ident]['parents']} | {p for n in ns if n>59 for p in sup[n]['question']['comparison_parent_ids']})
  proof=r.get('written_proof')
  if not proof and lane=='geometry':proof=pin(D+'geometry/geometry-proofs-v1.md')
  evidence=refs(r.get('evidence',[]))+[pin(path)]
  if proof:evidence+=refs(proof)
  ev=list({p['path']:p for p in evidence}.values())
  rows.append(dict(id=r['id'],title=r.get('title',r['id'][5:].replace('-',' ')),integration_lane=lane,test_ordinals=ns,consumes_record_ids=consumed,
   parents=ps,statement=r.get('statement',r.get('claim',r.get('new_receiver_local_result'))),remaining_operand=r.get('remaining_operand',r.get('residual',r.get('remaining_exact_predicate'))),
   guards=r.get('guards',[])+[r.get('hostile_control',r.get('hostile_controls',''))],evidence=ev,written_proof=proof,
   original_candidate={'manifest':pin(path),'json_pointer':('/'+key if key else '')+'/'+str(i)},
   callable_services=r.get('callable_services',[]),source_application_results=r.get('source_application_results',[]),
   authority_class='root-review-pending',root_adjudicated=False,automatic_promotions=0,full_parent_closed=False,semantic_executable=False,native_ports=0))
assert len(rows)==len({r['id'] for r in rows})==73
assert {n for r in rows for n in r['test_ordinals']}==set(range(1,68))
assert {i for r in rows for i in r['consumes_record_ids']}==set(old)
for r in rows:assert r['parents'] and r['statement'] and r['remaining_operand'],r['id']
out={'schema':'Theory389NormalizedAdvisoryCatalogue-v1','records':rows,'root_adjudicated':False,'automatic_promotions':0,'all67_test_advisories_present':True,'all62_predecessor_records_consumed_as_inputs':True}
p=R/D/'root/candidate-catalogue-v1.json';p.write_text(json.dumps(out,indent=2,sort_keys=True,ensure_ascii=False)+'\n')
print(json.dumps({'records':len(rows),'tests':67,'consumed':len(old),'status':'ADVISORY-ONLY'}))
