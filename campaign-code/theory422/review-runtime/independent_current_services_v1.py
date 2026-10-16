from pathlib import Path
from hashlib import sha256
import json,sys,importlib.util,subprocess,copy
ROOT=Path.cwd();D=ROOT/'campaign-code/theory422';OUT=D/'review-runtime';sys.path.insert(0,str(D/'runtime'))
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((ROOT/p).read_text())
def digest(x):return sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
def module(p,n):
 s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
checks=[]
def ck(n,c):checks.append(dict(name=n,passed=bool(c)));assert c,n
m=module(D/'runtime/checked_candidates_v2.py','new_runtime');deps=read('campaign-code/theory422/runtime/candidate-dependencies-v2.json');prior=read('campaign-code/theory422/review-runtime/independent-checks-v1.json')['results'];results={}
for service in ['ns-differential','octic-family','fractional-reciprocal','gem-interval']:
 req=prior[service]['request'];result=m.compute(service,req);results[service]=dict(request=req,response=result);ck('Current '+service+' changed computation',result['status']=='CHECKED-INSTANCE'and result['schema']=='Theory422CheckedCandidateResponse-v2'and result['local_dependency_pins']==deps['services'][service])
ck('Current octic returns operative proof',results['octic-family']['response']['output']['proof']==pin(D/'root/octic-family-derivation-v2.md'))
base=read('campaign-code/theory422/runtime/base-requests-v1.json')['changed']['moment-arity4']
for g in ['11/13','-1/7','0']:
 req=dict(schema='Theory422CheckedServiceRequest-v1',service='moment-arity4',parameters=dict(base,g=g));out=m.compute('moment-arity4',req);results['moment-'+g]=dict(request=req,response=out);ck('Current moment '+g,out['status']==('REJECTED-SUPPLIED-LOWER-OPERATIONS'if g=='0'else'CHECKED-INSTANCE')and out['local_dependency_pins']==deps['services']['moment-arity4'])
req=dict(schema='Theory422CheckedServiceRequest-v1',service='moment-arity4',parameters=dict(base,g='11/13'))
for name,raw in [('nested-duplicate',json.dumps(req).replace('"g": "11/13"','"g":"11/13","g":"0"')),('bool-arity',json.dumps(dict(req,parameters=dict(base,g='11/13',arity=True)))),('nan',json.dumps(req).replace('"g": "11/13"','"g": NaN')),('fractional-noncanonical',json.dumps(dict(prior['fractional-reciprocal']['request'],parameters=dict(prior['fractional-reciprocal']['request']['parameters'],a='4/10'))))]:
 p=OUT/('hostile-'+name+'.json');p.write_text(raw);service=json.loads(raw)['service'];run=subprocess.run(['bash','campaign-code/theory361/run-python.sh','campaign-code/theory422/runtime/checked_candidates_v2.py',service,str(p.relative_to(ROOT))],capture_output=True,text=True,cwd=ROOT,timeout=30);response=json.loads(run.stdout);ck('Current CLI '+name,run.returncode==2 and response['status']=='REJECTED');results[name]=dict(request=pin(p),response=response,exit_code=run.returncode)
# Every logged outcome binds the actual current wrapper/dependency closure.
tests=read('campaign-code/theory422/runtime/service-tests-v3.json');partition={};valid=0
for t in tests['tests']:
 ck('Exact current request/response '+t['service']+' '+t['case'],pin(t['request']['path'])==t['request']and pin(t['response']['path'])==t['response'])
 ck('Actual current wrapper command '+t['service']+' '+t['case'],t['command'][2]=='campaign-code/theory422/runtime/checked_candidates_v2.py')
 out=read(t['response']['path']);ck('Current expected outcome '+t['service']+' '+t['case'],out['status']==t['actual']==t['expected']and t['passed']is True);partition[out['status']]=partition.get(out['status'],0)+1
 if out['status'] in ['CHECKED-INSTANCE','REJECTED-SUPPLIED-LOWER-OPERATIONS']:
  req=read(t['request']['path']);ck('Actual closure '+t['service']+' '+t['case'],out['local_dependency_pins']==deps['services'][t['service']]and out['request_sha256']==digest(req));valid+=1
ck('Exact current outcome partition',partition=={'CHECKED-INSTANCE':13,'REJECTED':30,'REJECTED-SUPPLIED-LOWER-OPERATIONS':1})
out=dict(schema='Theory422IndependentCurrentRuntimeChecks-v1',status='PASS',checks=checks,results=results,actual_current_test_partition=partition,current_wrapper=pin(D/'runtime/checked_candidates_v2.py'),current_dependency_manifest=pin(D/'runtime/candidate-dependencies-v2.json'),current_test_receipt=pin(D/'runtime/service-tests-v3.json'),automatic_promotions=0)
(OUT/'current-services-checks-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(checks=len(checks),passed=sum(c['passed']for c in checks),partition=partition),indent=2))
