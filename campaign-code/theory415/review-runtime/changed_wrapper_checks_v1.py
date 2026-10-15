"""Fresh changed and hostile requests; primary runtime traces remain untouched."""
from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import copy,json,subprocess
R=Path.cwd();O=Path(__file__).resolve().parent
contracts=json.loads((R/'campaign-code/theory415/runtime/candidate-service-contract-proposals-v2.json').read_text())['services']
requests=[]
for s in contracts:
 q=json.loads((R/s['runtime_changed']['path']).read_text());f=s['family']
 if f in ('principal','catalog-principal'):q['divisor_coefficients']=[-3*x for x in q['divisor_coefficients']]
 if f=='classical-order':q['time']='9/8'
 if f=='selected-entropy':q.update(u='3/2',a='1',n=300)
 if f=='branch-poles':q.update(numerator=['3','0','-2','1'],pole_order=2)
 if f=='binary-multiplication':q.update(left=5,right=13)
 if f=='gem-interval':q.update(precision_bits=9,uniform_bit_prefixes=['101'*21,'011'*21,'110'*21])
 requests.append((s,'changed',q,0))
 bad=copy.deepcopy(q);bad['undeclared_promotion']=True
 requests.append((s,'extra-field',bad,2))
 duplicate=json.dumps(q)[:-1]+',"schema":'+json.dumps(q['schema'])+'}'
 requests.append((s,'duplicate-key',duplicate,2))
 if f=='binary-multiplication':
  short=copy.deepcopy(q);short['recorder_step_budget']=3;requests.append((s,'inner-partial',short,0))
 if f=='gem-interval':
  short=copy.deepcopy(q);short['uniform_bit_prefixes']=['0','1','0'];requests.append((s,'inner-partial',short,0))
frozen=[]
for s,label,q,expected in requests:
 p=O/f'wrapper-{s["family"]}-{label}-input-v1.json'
 p.write_text(q+'\n'if isinstance(q,str)else json.dumps(q)+'\n')
 frozen.append(dict(family=s['family'],case=label,input=str(p.relative_to(R)),expected_exit=expected))
(O/'wrapper-frozen-cases-v1.json').write_text(json.dumps(dict(schema='Theory415ReviewerWrapperCases-v1',cases=frozen,before_execution=True,automatic_promotions=0),indent=2)+'\n')
def run(item):
 s,label,q,expected=item;p=O/f'wrapper-{s["family"]}-{label}-input-v1.json'
 argv=(['./campaign-code/theory361/run-python.sh','-B']if s['environment']=='sage'else ['python','-B'])+[s['implementation']['path'],'--input',str(p.relative_to(R))]
 r=subprocess.run(argv,capture_output=True,text=True,timeout=180);assert not r.stderr,(s['family'],label,r.stderr)
 out=json.loads(r.stdout);assert r.returncode==expected,(s['family'],label,r.returncode,out)
 assert out['automatic_promotions']==0 and type(out['automatic_promotions'])is int
 if expected==0:
  assert out['native_composable']is False and out['schema']==s['output_schema']
  if s['family']=='binary-multiplication'and label=='changed':assert out['value']==65
  if label=='inner-partial':assert out['status']in ('BUDGET_EXHAUSTED','NEEDS_MORE_BITS'),out
 else:assert out['status']=='GUARD_REJECTED'
 p=O/f'wrapper-{s["family"]}-{label}-output-v1.json';p.write_text(r.stdout)
 return dict(family=s['family'],case=label,command=argv,exit_code=r.returncode,status=out['status'],output=dict(path=str(p.relative_to(R)),bytes=p.stat().st_size,sha256=sha256(p.read_bytes()).hexdigest()))
with ThreadPoolExecutor(max_workers=3)as pool:rows=list(pool.map(run,requests))
(O/'changed-wrapper-results-v1.json').write_text(json.dumps(dict(schema='Theory415IndependentChangedWrapperChecks-v1',status='PASS',checks=rows,automatic_promotions=0,primary_traces_reexecuted=False),indent=2)+'\n')
print(json.dumps(dict(status='PASS',cases=len(rows))))
