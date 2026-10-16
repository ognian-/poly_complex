from common422_v1 import *
import copy,subprocess,time,concurrent.futures
base={
 'ns-differential':dict(receiver='original-NS-C49-holomorphic-character-block',epsilon=1,j=1,k=0,coefficients=['1','-2','3/7','0']),
 'octic-family':dict(receiver='smooth-selected-octic-isogeny-branch-V1',r='1',s='0',sigma=1,tau=1),
 'moment-arity4':dict(receiver='original-moment-cellular',coefficient_ring='Q',g='2',arity=4),
 'fractional-reciprocal':read('campaign-code/theory422/analytic/fractional-prior-refusal-request-v1.json'),
 'gem-interval':read('campaign-code/theory422/analytic/gem-interval-request-v1.json')}
changed=copy.deepcopy(base)
changed['ns-differential'].update(j=0,k=1,coefficients=['3/17','0','-5/19','7'])
changed['octic-family'].update(r='11/17',s='-5/7',sigma=-1,tau=-1)
changed['moment-arity4']['g']='5/3'
changed['fractional-reciprocal'].update(u='2',a='3/7',s_real='0',s_imag='-1/3',absolute_error='1/10000')
changed['gem-interval']['selection_shape']=3
cases=[]
for service,req in base.items():
 for tag,body in [('valid',req),('changed',changed[service])]:cases.append((service,tag,dict(schema='Theory422CheckedServiceRequest-v1',service=service,parameters=body),'CHECKED-INSTANCE'))
 for tag in ['receiver','extra','boolean','noncanonical','duplicate','nonfinite']:
  body=copy.deepcopy(req);q=dict(schema='Theory422CheckedServiceRequest-v1',service=service,parameters=body)
  if tag=='receiver':body['receiver']='unprovided-larger-original-receiver'
  if tag=='extra':body['unprovided_cast']=True
  key={'ns-differential':'coefficients','octic-family':'r','moment-arity4':'g','fractional-reciprocal':'a','gem-interval':'global_error'}[service]
  if tag in ['boolean','noncanonical']:
   value=True if tag=='boolean' else '2/4'
   if key=='coefficients':body[key][0]=value
   else:body[key]=value
  raw=json.dumps(q)
  if tag=='duplicate':raw=raw[:-1]+', "service": '+json.dumps(service)+'}'
  if tag=='nonfinite':raw=raw[:-1]+', "nonfinite": NaN}'
  cases.append((service,tag,raw,'REJECTED'))
q=dict(schema='Theory422CheckedServiceRequest-v1',service='moment-arity4',parameters=dict(base['moment-arity4'],g='0'))
cases.append(('moment-arity4','zero-obstruction',q,'REJECTED-SUPPLIED-LOWER-OPERATIONS'))
for tag,g in [('dyadic-retained','-3/2'),('rational-negative','-7/11'),('rational-positive','13/17')]:
 cases.append(('moment-arity4',tag,dict(schema='Theory422CheckedServiceRequest-v1',service='moment-arity4',parameters=dict(base['moment-arity4'],g=g)),'CHECKED-INSTANCE'))
def run(row):
 service,tag,q,expected=row;name=service+'-'+tag+'-v2.json';p=D/'requests'/name;p.parent.mkdir(exist_ok=True)
 p.write_text(q if type(q)is str else json.dumps(q,indent=2))
 command=['bash','campaign-code/theory361/run-python.sh',str(D.relative_to(ROOT)/'checked_candidates_v2.py'),service,str(p.relative_to(ROOT))]
 start=time.time();r=subprocess.run(command,cwd=ROOT,capture_output=True,text=True,timeout=120)
 try:o=json.loads(r.stdout)
 except Exception:o=dict(status='INVALID-OUTPUT',stdout=r.stdout,stderr=r.stderr)
 output=put('responses/'+name,o)
 return dict(service=service,case=tag,request=pin(p),response=output,command=command,exit_code=r.returncode,expected=expected,actual=o.get('status'),passed=o.get('status')==expected,seconds=time.time()-start,stderr=r.stderr)
with concurrent.futures.ThreadPoolExecutor(max_workers=3)as pool:rows=list(pool.map(run,cases))
out=dict(schema='Theory422CandidateServiceTests-v2',prospective=pin(D/'repair-prospective-protocol-v1.json'),tests=rows,passed=sum(x['passed']for x in rows),total=len(rows),automatic_promotions=0,native_calls=0,known_local_dependencies=pin(D/'candidate-dependencies-v1.json'))
put('service-tests-v2.json',out);put('base-requests-v2.json',dict(base=base,changed=changed,automatic_promotions=0))
print(json.dumps(dict(passed=out['passed'],total=out['total'],failures=[x for x in rows if not x['passed']]),indent=2))
