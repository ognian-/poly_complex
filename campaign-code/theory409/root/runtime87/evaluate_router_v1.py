from pathlib import Path
from hashlib import sha256
from itertools import zip_longest
import json,subprocess,gzip,time
D=Path(__file__).parent;ROOT=D.parents[3]
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads(Path(p).read_text())
def check(r):assert pin(r['path'])==r
f=read(D/'frozen-cases-v1.json');check(f['policy']);check(f['question']);check(f['configuration']);check(f['grammar']);check(f['baseline']);p=read(f['policy']['path']);features=read(f['question']['path'])['features'];contracts=p['contracts'];check(contracts[-1]['implementation']);check(contracts[-1]['candidate']);rows=[]
def compare(a,b):
 aa=a.encode('utf8');bb=b.encode('utf8');ok=True
 for x,y in zip_longest(aa,bb,fillvalue=-1):ok=bool(ok & (x==y))
 return ok,max(len(aa),len(bb)),len(aa)+len(bb)
for policy in ['forward-full-scan','reverse-full-scan']:
 for case in f['cases']:
  vis=[i for i in range(len(contracts))if not(case['visibility']=='temporal'and i==6)and not(case['visibility']=='whole-lineage'and i!=0)]
  order=vis if policy=='forward-full-scan'else list(reversed(vis));matches=[];comparison_count=0;byte_positions=0;byte_reads=0
  for i in order:
   match=True
   for key in features:
    equal,positions,reads=compare(case['request'][key],contracts[i][key]);match=bool(match & equal);comparison_count+=1;byte_positions+=positions;byte_reads+=reads
   if match:matches.append(i)
  assert len(matches)<=1
  row=dict(case_id=case['id'],policy=policy,visibility=case['visibility'],visible_contracts=vis,literal_field_comparisons=comparison_count,byte_positions_compared=byte_positions,declared_utf8_byte_reads=byte_reads,automatic_promotions=0,checker_calls=0,family=case['family'],configuration=f['configuration'],grammar=f['grammar'])
  if not matches:row.update(status='bounded-abstention',reason='No exact supplied contract in this frozen visible slice; restore typed producer/visibility or supply exactreceiver/marking.',native_executed=False)
  elif matches[0]!=6:
   i=matches[0];assert case.get('historical_written_partial_only');row.update(status='historical-written-partial',record_id=contracts[i]['record_id'],current_status_annotation=p['current_historical_status_annotations'][i],native_executed=False)
  else:
   assert 'input'in case;check(case['input']);path=contracts[6]['implementation']['path'];t=time.monotonic();proc=subprocess.run(['python3','-B',path,'--input',case['input']['path']],cwd=Path.cwd(),capture_output=True,timeout=45);elapsed=time.monotonic()-t
   output=json.loads(proc.stdout);assert output['automatic_promotions']==0;assert (proc.returncode,output['status'])in[(0,'checked'),(2,'rejected')]
   row.update(status='checked-complete-supplied-class'if proc.returncode==0 else'exact-checker-rejection',checker_calls=1,checker_exit=proc.returncode,checker_response_sha256=sha256(proc.stdout).hexdigest(),checker_stdout_bytes=len(proc.stdout),checker_stderr_bytes=len(proc.stderr),checker_input=case['input'],checker_wall_seconds=elapsed,full134_class_identity=output.get('full134_class_identity',False),native_executed=False)
  rows.append(row)
for c in f['cases']:
 a,b=[r for r in rows if r['case_id']==c['id']]
 for key in ['status','literal_field_comparisons','byte_positions_compared','declared_utf8_byte_reads','checker_calls','checker_response_sha256','checker_stdout_bytes','checker_stderr_bytes']:assert a.get(key)==b.get(key),(c['id'],key)
counts={s:sum(r['status']==s for r in rows if r['policy']=='forward-full-scan')for s in sorted(set(r['status']for r in rows))};assert counts=={'bounded-abstention':6,'checked-complete-supplied-class':3,'exact-checker-rejection':2,'historical-written-partial':6}
out=dict(schema='Theory409SeventhContractEvaluation-v1',status='PASS',automatic_promotions=0,frozen_suite=pin(D/'frozen-cases-v1.json'),counts_per_policy=counts,rows=rows,equal_budget_comparison='Both fullscan orders execute all five supplied fields for every visible contract, every UTF8 position, and equal actual checker calls/input-output bytes. No ranking gain is claimed.',training_performed=False,learned_model_used=False,reinforcement_learning=False,readiness_gate='NOT-READY: one executed mathematical family and conditioned policy twins; no training or independent generalization evidence.',effective_executed_families=1,training_effective_sample_size=0,companion_cases_are_not_independent=True,leakage_audit='All requests are frozen after mathematical construction and before router execution; this is a conditioned correctness experiment, not a blind generalization test.',temporal_holdout='New full integral contract absent: bounded abstention.',whole_lineage_holdout='All geometric marking contracts absent: bounded abstention.',historical_status_qualified=True)
(D/'evaluation-v1.json').write_text(json.dumps(out,indent=2)+'\n')
canonical=[{k:v for k,v in r.items()if k!='checker_wall_seconds'}for r in rows]
b=(json.dumps(dict(schema='Theory409CanonicalContractTrajectories-v1',automatic_promotions=0,family_quotient='All new integral40 cases are one mathematical family; policytwins are not independent.',trajectories=canonical),sort_keys=True,separators=(',',':'))+'\n').encode();(D/'canonical-trajectories-v1.json.gz').write_bytes(gzip.compress(b,mtime=0))
print('PASS seventhcontract:',counts,'perpolicy;10actualcalls;exactequalcost')
