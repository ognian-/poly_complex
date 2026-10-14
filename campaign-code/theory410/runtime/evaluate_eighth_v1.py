from pathlib import Path
from hashlib import sha256
from itertools import zip_longest
from collections import Counter
import json,gzip,subprocess,time
D=Path(__file__).resolve().parent;ROOT=D.parents[2];T=D/'trajectory'
def read(p):return json.loads((ROOT/p).read_bytes())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def check(p):assert pin(p['path'])==p
f=read(str((T/'frozen-eight-contract-cases-v1.json').relative_to(ROOT)));check(f['policy']);check(f['question']);check(f['configuration']);check(f['grammar']);policy=read(f['policy']['path']);old=read('campaign-code/theory409/root/runtime87/policy-v1.json');assert policy['contracts'][:7]==old['contracts'];contracts=policy['contracts'];check(contracts[7]['implementation']);rows=[]
for name in ['forward-full-scan','reverse-full-scan']:
 for c in f['cases']:
  vis=[i for i in range(8) if not(c['visibility']=='temporal'and i==7) and not(c['visibility']=='whole-lineage'and i!=0)];order=vis if name=='forward-full-scan'else vis[::-1];hits=[];positions=reads=comps=0
  for i in order:
   match=True
   for k in f['features']:
    a,b=c['request'][k].encode(),contracts[i][k].encode();same=True
    for x,y in zip_longest(a,b,fillvalue=-1):same=bool(same&(x==y))
    match=bool(match&same);comps+=1;positions+=max(len(a),len(b));reads+=len(a)+len(b)
   if match:hits.append(i)
  assert len(hits)<=1
  r=dict(case_id=c['id'],policy=name,literal_field_comparisons=comps,byte_positions_compared=positions,declared_utf8_byte_reads=reads,checker_calls=0,visible_contracts=vis,automatic_promotions=0)
  if not hits:r.update(status='bounded-abstention',reopening='Supply exact typed contract or restore the frozen visible action; no inferred marking/receiver or impossibility theorem.')
  elif hits[0]<7:r.update(status='historical-contract-retained-not-reexecuted',contract_index=hits[0],current_qualifications=policy['current410_status_annotations'],reopening='Replay only on changed dependency or receiver; historical missing-producer prose is not current absence.')
  elif c['kind']in ['partial','zero-budget']:r.update(status='typed-partial-not-executed',named_residual='Native composition, changed-family comparison and emitted principal functions remain; no extra checker budget supplied.')
  else:
   check(c['input']);p=subprocess.run(['python3','-B',contracts[7]['implementation']['path'],'--input',c['input']['path']],capture_output=True,cwd=ROOT,timeout=45);o=json.loads(p.stdout);assert o['automatic_promotions']==0 and p.returncode in[0,2]
   out=D/'outputs'/('eighth-'+name+'-'+c['id']+'.json.gz');out.write_bytes(gzip.compress(p.stdout,mtime=0));r.update(status='guard-rejected'if p.returncode==2 else'checked-equal'if o['equal_in_catalog_Chow']else'checked-unequal',checker_calls=1,checker_exit=p.returncode,checker_response_sha256=sha256(p.stdout).hexdigest(),checker_stdout_bytes=len(p.stdout),checker_stderr_bytes=len(p.stderr),output=pin(out),input=c['input'])
  rows.append(r)
for c in f['cases']:
 a,b=[r for r in rows if r['case_id']==c['id']]
 for k in ['status','literal_field_comparisons','byte_positions_compared','declared_utf8_byte_reads','checker_calls','checker_response_sha256','checker_stdout_bytes','checker_stderr_bytes']:assert a.get(k)==b.get(k),(c['id'],k)
counts=dict(Counter(r['status']for r in rows if r['policy']=='forward-full-scan'))
result=dict(schema='Theory410EighthContractEvaluation-v1',status='PASS-SELF-TESTED',independent_reconstruction=False,automatic_promotions=0,frozen_suite=pin(T/'frozen-eight-contract-cases-v1.json'),preserved_seven_contracts_exactly=True,old_seventeen_case_evaluation_consumed_as_provenance=pin('campaign-code/theory409/root/runtime87/evaluation-v1.json'),unchanged_historical_checkers_replayed=0,counts_per_policy=counts,actual_checker_calls=sum(r['checker_calls']for r in rows),rows=rows,equal_budget_comparison='Actual five-field UTF8 full-scan costs, output bytes/digests and checker calls agree under both scan orders.',executed_mathematical_families=1,operational_twins_independent=False,training_effective_sample_size=0,training=False,learned_policy=False,readiness_gate=False,leakage='Constructed after candidate math; masked temporal/lineage and prospective changed inputs test deterministic guard behavior, not learned generalization.',temporal_holdout='New eighth contract hidden; bounded abstention.',whole_lineage_holdout='All geometric-marking contracts hidden, including related historical routes; bounded abstention.',independent_review_required='Fresh root or reviewer reconstruction of matching and local Chow arithmetic, separate mathematical proof review.')
(T/'eighth-contract-evaluation-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print('PASS selftested21cases x2:',counts)
