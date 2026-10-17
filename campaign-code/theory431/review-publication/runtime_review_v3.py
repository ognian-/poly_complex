"""Independent bounded candidate/public runtime review. Writes reviewer evidence only."""
from pathlib import Path
from hashlib import sha256
import argparse,copy,concurrent.futures,json,subprocess,sys,time
ROOT=Path(__file__).resolve().parents[3]
OWN=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
import checked_source_service as core
import checked_source_service_qualified as qualified

def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((ROOT/p).read_bytes())
def write(p,x):
 p=OWN/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2)+'\n');return pin(p)
def need(v,m):
 if not v:raise AssertionError(m)
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--version',type=int,required=True);ap.add_argument('--config');ap.add_argument('--run-label',default='r2');a=ap.parse_args()
 rel=f'campaign-code/theory431/publication-engineering/service-inputs-v{a.version}/candidate-service-contracts.json';raw=read(rel);initial_pin=pin(rel)
 rows={r['id']:r for r in raw['services']};need(len(rows)==14,'14 unique services')
 cases=[]
 def add(label,ident,q,code=0,child='PASS',nested=None):cases.append(dict(label=label,service=ident,request=copy.deepcopy(q),expected_code=code,expected_child=child,expected_nested=nested))
 for ident,row in rows.items():
  q=read(row['changed']['path']);add(ident+'-independent-changed',ident,q,nested='REFINE'if'joint-seven-rule'in ident else None)
  hostile=copy.deepcopy(q);hostile['receiver']='unprovided-original-geometric-receiver';add(ident+'-wrong-receiver',ident,hostile,2,None)
 flex='t431-DGR-flex-map-constructor-checked-v1';pipeline='t431-DGR-map-period-pipeline-checked-v1';theta='t431-actual-canonical-theta-products-v1';recorder='t431-integral-joint-seven-rule-recorder-checked-v1'
 q=read(rows[flex]['changed']['path']);q.update(profile='zeroone',map_pair=[1,3]);add('fresh-zeroone-map-pair-1-3',flex,q)
 q=read(rows[pipeline]['changed']['path']);q.update(profile='zeroone',map_pair=[1,3]);add('fresh-zeroone-composition',pipeline,q)
 q['checker_budget']=1;add('fresh-zeroone-useful-partial',pipeline,copy.deepcopy(q),child='REFINE')
 q.update(checker_budget=2,sixth_root_branch='unprovided-branch');add('fresh-zeroone-unprovided-branch-partial',pipeline,copy.deepcopy(q),child='REFINE')
 q=read(rows[theta]['changed']['path']);q.update(left=[2,1],right=[3,0]);add('fresh-theta-products',theta,copy.deepcopy(q));q['schema']=None;add('theta-explicit-null-refused',theta,q,2,None)
 for n in [3,4]:
  q=read(rows[theta]['changed']['path']);q.update(tensor_power=n,left=[9*n-1,n-1],right=[9*n-3,0]);add('fresh-theta-tensor-power-'+str(n),theta,q)
 q=read('campaign-code/theory431/integral-history/requests/recorder-reject-dependent.json');add('recorder-retains-nested-reject',recorder,q,nested='REJECT')
 def one(c):
  req=write('requests/'+a.run_label+'/'+c['label']+'.json',c['request']);start=time.monotonic()
  if a.config:
   argv=['python3','-B','apoly/checked_source_service_context_429.py','--config',a.config,'execute',c['service'],'--input',req['path']]
   p=subprocess.run(argv,cwd=ROOT,capture_output=True,text=True,timeout=310);code=p.returncode
   result=json.loads(p.stdout or p.stderr)
  else:
   result,code=core.execute(rows[c['service']],c['request']);argv=None
  need(code==c['expected_code'],c['label']+' exit '+str(code))
  if code==0:
   wrapper=result['output'];child=wrapper['child_output']
   need(result['status']=='checked'and wrapper['status']=='checked',c['label']+' checked')
   need(wrapper['child_status']==child['status']==c['expected_child'],c['label']+' child status preserved')
   if c['expected_nested']:need(child['result']['original_result']['status']==c['expected_nested'],c['label']+' nested original result')
   if c['expected_child']=='REFINE':need(child.get('partial_construction')or child.get('preserved_construction')or child.get('first_stage')or child.get('construction'),c['label']+' missing actual partial')
   if a.config:
    context=result['admitted_service_context'];need(context['child_output_preserved']is True and context['guards'],c['label']+' admitted guards')
   need(result['automatic_promotions']==wrapper['automatic_promotions']==child['automatic_promotions']==0,c['label']+' authority')
  else:need(result['status']in ['guard-rejected','rejected'],c['label']+' rejection')
  p=write(('public-'if a.config else'candidate-')+f'v{a.version}-{a.run_label}/'+c['label']+'.json',dict(case=c,request_pin=req,argv=argv,returncode=code,output=result,elapsed_seconds=time.monotonic()-start,automatic_promotions=0))
  return dict(label=c['label'],result=p,status='PASS')
 with concurrent.futures.ThreadPoolExecutor(max_workers=3)as pool:results=list(pool.map(one,cases))
 checks=[]
 for hostile in [b'{"schema":"x","schema":"y"}',b'{"x":NaN}',b'{"x":Infinity}']:
  try:qualified.strict_input(hostile);ok=False
  except ValueError:ok=True
  need(ok,'strict JSON hostile');checks.append(dict(raw=hostile.decode(),rejected=True))
 need(pin(rel)==initial_pin,'candidate stable')
 out=write(('public-'if a.config else'candidate-')+f'runtime-review-v{a.version}-{a.run_label}.json',dict(schema='Theory431IndependentPublicationRuntimeReview-v1',status='PASS',candidate_contracts=pin(rel),configuration=pin(a.config)if a.config else None,case_count=len(results),cases=results,strict_json=checks,load_budget_checks=[dict(service=r['id'],timeout=r['timeout_seconds'],valid=type(r['timeout_seconds'])is int and 1<=r['timeout_seconds']<=300)for r in rows.values()],mathematical_reproof_claimed=False,automatic_promotions=0,implementation=pin(__file__)))
 print(json.dumps(out))
if __name__=='__main__':main()
