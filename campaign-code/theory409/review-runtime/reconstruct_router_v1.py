from pathlib import Path
from hashlib import sha256
from collections import Counter
import json,subprocess
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):
 p=ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
f=read('campaign-code/theory409/root/runtime87/frozen-cases-v1.json');p=read(f['policy']['path']);old=read('campaign-code/theory408/root/runtime87/policy-v1.json');assert p['contracts'][:6]==old['contracts'];q=read(f['question']['path']);features=q['features'];assert features==['receiver','operand','coefficient','requested_capability','missing_producer'];baseline=read('campaign-code/theory409/root/runtime87/evaluation-v1.json')
rows=[]
for name in ['forward-full-scan','reverse-full-scan']:
 for c in f['cases']:
  indices=[i for i in range(7)if(c['visibility']!='temporal'or i<6)and(c['visibility']!='whole-lineage'or i==0)];indices=indices if name=='forward-full-scan'else indices[::-1]
  hits=[];chars=reads=0
  for i in indices:
   found=True
   for k in features:
    a=c['request'][k].encode();b=p['contracts'][i][k].encode();m=max(len(a),len(b));chars+=m;reads+=len(a)+len(b)
    dif=0
    for j in range(m):dif|=(a[j]if j<len(a)else 256)^(b[j]if j<len(b)else 256)
    found=bool(found and dif==0)
   if found:hits.append(i)
  assert len(hits)<=1
  r=dict(case_id=c['id'],policy=name,literal_field_comparisons=5*len(indices),byte_positions_compared=chars,declared_utf8_byte_reads=reads,checker_calls=0)
  if not hits:r['status']='bounded-abstention'
  elif hits[0]<6:r['status']='historical-written-partial'
  else:
   assert pin(c['input']['path'])==c['input'];x=subprocess.run(['python3','-B',p['contracts'][6]['implementation']['path'],'--input',c['input']['path']],cwd=ROOT,capture_output=True,timeout=45);out=json.loads(x.stdout);r.update(checker_calls=1,status='checked-complete-supplied-class'if x.returncode==0 else'exact-checker-rejection',checker_response_sha256=sha256(x.stdout).hexdigest(),checker_stdout_bytes=len(x.stdout),checker_stderr_bytes=len(x.stderr));assert out['automatic_promotions']==0
  prior=next(z for z in baseline['rows']if(z['case_id'],z['policy'])==(c['id'],name))
  assert all(prior.get(k)==v for k,v in r.items()),c['id'];rows.append(r)
mutations=[]
for k in features:
 x={key:p['contracts'][6][key]for key in features};x[k]+=' [changed]';hits=[i for i,c in enumerate(p['contracts'])if all(x[key]==c[key]for key in features)];assert not hits;mutations.append(dict(field=k,status='bounded-abstention',implicit_inference=False))
out=dict(schema='Theory409IndependentRouterReview-v1',status='PASS',automatic_promotions=0,source_policy=pin(f['policy']['path']),source_evaluation=pin('campaign-code/theory409/root/runtime87/evaluation-v1.json'),source_suite=pin('campaign-code/theory409/root/runtime87/frozen-cases-v1.json'),old_six_contracts_exact_prefix_preserved=True,all_five_caller_fields_preserved=True,counts_per_policy=baseline['counts_per_policy'],rows=rows,changed_field_controls=mutations,current_historical_status_annotations=p['current_historical_status_annotations'],qualifications=['Fixed current full40 producer closes the old missing integral cosets/full40 input on its stated marking. Historical missing-producer text remains immutable provenance.','No changed-marking, moving-family, Work2 or native receiver map is inferred. Historical6 contracts retain exact source-version domains.','Exact field matching and equal scan costs are bounded correctness comparisons, not general retrieval/ranking improvement or learned inference.'],native_ports_added=0,training_effective_sample_size=0)
(D/'router-independent-review-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independent17cases x2;10actualchecks;5field mutation abstentions')
