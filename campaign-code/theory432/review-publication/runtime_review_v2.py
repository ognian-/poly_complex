"""Candidate integration checks; no synthetic admission or mathematical promotion."""
from pathlib import Path
from hashlib import sha256
from itertools import product
import argparse, concurrent.futures, copy, json, subprocess, sys, time

ROOT=Path(__file__).resolve().parents[3]
OWN=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
import checked_source_service as core
import checked_source_service_qualified as qualified
import checked_source_service_context_429 as public

def pin(path):
 p=Path(path);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(path):return json.loads((ROOT/path).read_bytes())
def write(path,value):
 p=OWN/path;p.parent.mkdir(parents=True,exist_ok=True)
 b=(json.dumps(value,sort_keys=True,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode()
 if p.exists() and p.read_bytes()!=b:raise ValueError('Immutable reviewer output conflict: '+str(p))
 if not p.exists():p.write_bytes(b)
 return pin(p)
def need(ok,reason):
 if not ok:raise ValueError(reason)

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--version',type=int,default=1)
 ap.add_argument('--run-label',default='public-v2');ap.add_argument('--config');ap.add_argument('--admitted-contracts');a=ap.parse_args()
 contracts=f'campaign-code/theory432/publication-engineering/service-inputs-v{a.version}/candidate-service-contracts.json'
 initial=pin(contracts);rows={r['id']:r for r in read(contracts)['services']};need(len(rows)==12,'Twelve exact services')
 specification=read(f'campaign-code/theory432/publication-engineering/service-inputs-v{a.version}/service-specifications.json')
 if a.config:
  need(a.admitted_contracts,'Concrete root service admission required')
  admitted=read(a.admitted_contracts)
  need(admitted['root_adjudicated']is True and admitted['adjudicated_by']=='root'and admitted['automatic_promotions']==0,'Actual root service admission')
  admitted_rows={r['id']:r for r in admitted['services']}
  need(set(admitted_rows)==set(rows),'Same twelve root-admitted identities')
  for ident,row in rows.items():
   allowed={'root_adjudicated','authority'}
   need({k:v for k,v in row.items()if k not in allowed}=={k:v for k,v in admitted_rows[ident].items()if k not in allowed},'Unreviewed root service behavior delta')
  all_rows,_,_,quals=public.load(ROOT/a.config)
  need(all(next(r for r in all_rows if r['id']==ident)==row for ident,row in admitted_rows.items()),'Exact admitted rows in full registry')
  need(len(quals)==2,'Exactly two historical corrections')
  baseline=read('theory431-search-current-v1.json');inherited=json.loads(core.read_pin(baseline['checked_source_services']['manifest']))['services']
  need(len(all_rows)==len(inherited)+12 and all_rows[:len(inherited)]==inherited,'Exact inherited registry prefix plus twelve services')
  old_quals=read('campaign-code/theory431/root/checked-service-receiver-qualifications-v2.json')['qualifications']
  need(quals=={q['service_id']:q for q in old_quals},'Exact inherited historical corrections')
  rows=admitted_rows
 else:all_rows=None

 cases=[]
 def add(label,ident,q,code=0,status='PASS'):
  cases.append(dict(label=label,service=ident,request=copy.deepcopy(q),expected_code=code,expected_child_status=status))
 for ident,row in rows.items():
  add(ident+'-changed',ident,read(row['changed']['path']))
  q=read(row['changed']['path']);q['receiver']='unprovided-original-geometric-receiver'
  add(ident+'-wrong-receiver',ident,q,2,None)
 pham='t432-Pham-integral-cycle-constructor-checked-v1'
 pipeline='t432-Pham-equations-pairing-pipeline-checked-v1'
 gamma='t432-gamma-checked-v1'
 q=read(rows[gamma]['positive']['path']);q.update(alpha='4',selection_shape='2',normalizer_lower_bound='1/1000')
 add('gamma-insufficient-certificate-typed-rejection',gamma,q,2,None)
 q['normalizer_lower_bound']='1/1000000';add('gamma-weaker-certified-bound',gamma,q)
 q=read(rows[pipeline]['changed']['path']);q['checker_budget']=1
 add('pipeline-useful-partial-budget-one',pipeline,q,status='REFINE')
 q['checker_budget']=2;q['coefficient_requirement']='effective'
 add('pipeline-useful-partial-signed-effective-guard',pipeline,q,status='REFINE')
 # Dense exact integer input exercises the old 128 KiB wrapper boundary through
 # the public core, which canonicalizes JSON and therefore removes padding.
 q=read(rows[pham]['positive']['path'])
 coefficients={b:int.from_bytes(sha256(bytes(b)).digest()[:12],'big') for b in product(range(7),repeat=3)}
 q['degree']=str(sum(coefficients.values()))
 q['signature']=[str(sum((-1)**sum(e)*coefficients.get(tuple((d[j]-e[j])%8 for j in range(3)),0)
                         for e in product(range(2),repeat=3)))
                 for aa in product(range(7),repeat=5)
                 for d in [(aa[0],(aa[2]-aa[1])%8,(aa[4]-aa[3])%8)]]
 need(131072<len(core.canonical(q))<=rows[pham]['max_input_bytes'],'Dense input straddles old cap')
 add('pham-dense-large-valid-input',pham,q)
 # Exact service cap must remain effective even though the wrapper-wide cap grows.
 q=read(rows[gamma]['positive']['path']);q['extra']='x'*32768
 cases.append(dict(label='analytic-exact-byte-budget',service=gamma,request=q,expected_core_rejection='Supplied receiver exceeds byte budget'))

 def one(c):
  request=write('requests/'+a.run_label+'/'+c['label']+'.json',c['request']);start=time.monotonic()
  if 'expected_core_rejection' in c:
   try:core.execute(rows[c['service']],c['request']);raise AssertionError('Budget was accepted')
   except ValueError as e:need(str(e)==c['expected_core_rejection'],'Exact budget guard');result=dict(status='guard-rejected',reason=str(e));code=2
   argv=None
  elif a.config:
   argv=['python3','-B','apoly/checked_source_service_context_429.py','--config',a.config,'execute',c['service'],'--input',request['path']]
   proc=subprocess.run(argv,cwd=ROOT,capture_output=True,text=True,timeout=310)
   result=json.loads(proc.stdout or proc.stderr);code=proc.returncode
  else:result,code=core.execute(rows[c['service']],c['request']);argv=None
  if 'expected_code' in c:need(code==c['expected_code'],c['label']+' return code '+str(code))
  if code==0:
   wrapper=result['output'];child=wrapper['child_output']
   need(result['status']==wrapper['status']=='checked','Checked wrapper status')
   need(wrapper['child_status']==child['status']==c['expected_child_status'],'Child status preserved')
   need(result['automatic_promotions']==wrapper['automatic_promotions']==child['automatic_promotions']==0,'Authority boundary')
   if c['expected_child_status']=='REFINE':need(child.get('partial_construction'),'Useful partial retained')
   if a.config:need(result['admitted_service_context']['child_output_preserved'] is True,'Public context preserves child')
  else:need(result['status'] in ['guard-rejected','rejected'],'Typed rejection')
  evidence=write(a.run_label+'/'+c['label']+'.json',dict(case={k:v for k,v in c.items() if k!='request'},request=request,returncode=code,output=result,argv=argv,elapsed_seconds=time.monotonic()-start,automatic_promotions=0))
  return dict(label=c['label'],evidence=evidence,status='PASS')
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:results=list(pool.map(one,cases))
 strict=[]
 row=rows[gamma]
 for label,raw in [('duplicate',b'{"schema":"x","schema":"y"}'),('nan',b'{"x":NaN}'),('infinity',b'{"x":Infinity}')]:
  try:qualified.strict_input(raw);raise AssertionError('Strict public parser accepted '+label)
  except ValueError:pass
  path=OWN/'requests'/a.run_label/(label+'.json');path.write_bytes(raw)
  proc=subprocess.run([sys.executable,'-B',str(ROOT/row['implementation']['path']),gamma,str(path)],cwd=ROOT,capture_output=True,text=True,timeout=10)
  output=json.loads(proc.stdout);need(proc.returncode==2 and output['status']=='guard-rejected','Strict wrapper parser '+label)
  strict.append(dict(label=label,request=pin(path),output=output,returncode=proc.returncode))
 need(pin(contracts)==initial,'Candidate contracts stable')
 need(all(1<=r['timeout_seconds']<=300 for r in rows.values()),'Public outer timeout bounds')
 need(all(1<=r['timeout_seconds']<=280 for r in specification['services'].values()),'Child timeout bounds')
 result=write(a.run_label+'-review.json',dict(schema='Theory432PublicationEngineeringRuntimeReview-v1',status='PASS',candidate_contracts=initial,configuration=pin(a.config) if a.config else None,root_service_admission=pin(a.admitted_contracts)if a.admitted_contracts else None,actual_full_loader=pin(public.__file__)if a.config else None,full_registry_loaded=all_rows is not None,full_registry_service_count=len(all_rows) if all_rows else None,cases=results,case_count=len(results),strict_json=strict,strict_json_case_count=len(strict),mathematical_reproof_claimed=False,synthetic_admission_created=False,automatic_promotions=0,implementation=pin(__file__)))
 print(json.dumps(result))
if __name__=='__main__':main()
