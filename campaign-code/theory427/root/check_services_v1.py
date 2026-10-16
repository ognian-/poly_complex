"""Invoke real public CLIs on changed mathematical inputs and hostile requests."""
from pathlib import Path
from hashlib import sha256
import json,subprocess,copy
D=Path(__file__).resolve().parent;ROOT=D.parents[2];P=D/'service-requests';P.mkdir(exist_ok=True)
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
cases=[]
def call(service,label,r,ok,raw=None):
 p=P/(service+'-'+label+'-request-v1.json');p.write_text(raw if raw is not None else json.dumps(r,indent=2)+'\n')
 cmd=['python3','-B',str(D/(service+'_v1.py')),str(p)];c=subprocess.run(cmd,capture_output=True,text=True,cwd=ROOT)
 out=P/(service+'-'+label+'-output-v1.json');out.write_text(c.stdout);stderr=P/(service+'-'+label+'-stderr-v1.txt');stderr.write_text(c.stderr)
 assert c.returncode==(0 if ok else 2),(service,label,c.stdout,c.stderr)
 ans=json.loads(c.stdout);assert ans['automatic_promotions']==0
 if not ok:assert ans['status']=='GUARDED-REFUSAL'
 cases.append(dict(service=service,label=label,expected='accept'if ok else'refuse',exit_code=c.returncode,request=pin(p),output=pin(out),stderr=pin(stderr),command=cmd))
 return ans
name='c49_expanded_observer'
base=dict(schema='Theory427ExpandedObserverRequest-v1',receiver='actual-C49-saturated-eight-geometric-cycles-three-periods',mode='forward',coefficients=[0,0,0,0,0,0,1,0])
for label,cs in [('positive',[0,0,0,0,0,0,1,0]),('changed',[1,-2,3,5,-7,11,-13,17])]:
 r=copy.deepcopy(base);r['coefficients']=cs;a=call(name,label,r,True)
 inv=dict(schema=base['schema'],receiver=base['receiver'],mode='inverse',elliptic_pushforward=a['result']['elliptic_pushforward'],period_boxes=a['result']['period_boxes'])
 b=call(name,label+'-inverse',inv,True);assert b['result']['coefficients']==cs and b['result']['existence_certified']is False
 if label=='changed':
  wide=copy.deepcopy(inv);wide['period_boxes']=[['-1000','1000','-1000','1000']]*3;call(name,'ambiguous-inverse',wide,False)
for label,mut in [('boolean',lambda x:x['coefficients'].__setitem__(0,True)),('wrong-receiver',lambda x:x.update(receiver='original-Work2')),('existence',lambda x:x.update(existence_certified=True)),('missing-period',lambda x:x.update(mode='inverse'))]:
 r=copy.deepcopy(base);mut(r);call(name,label,r,False)
call(name,'duplicate',None,False,json.dumps(base)[:-1]+',"mode":"forward"}')
name='octic_projected_cycles_service';base=dict(schema='Theory427ProjectedOcticRequest-v1',receiver='actual-central-octic-four-projected-seed-cycles',coefficients=['1','0','1','-1'])
a=call(name,'positive',base,True);assert len(a['cycle_equations'])==48 and not a['curved_branch_equations']
r=copy.deepcopy(base);r['coefficients']=['0','1','1/2','1/2'];a=call(name,'changed',r,True);assert len(a['cycle_equations'])==48
for label,mut in [('boolean',lambda x:x['coefficients'].__setitem__(0,True)),('noncanonical',lambda x:x['coefficients'].__setitem__(0,'2/2')),('wrong-receiver',lambda x:x.update(receiver='curved-octic-fiber')),('false-transport',lambda x:x.update(curved_branch_equations=True))]:
 r=copy.deepcopy(base);mut(r);call(name,label,r,False)
call(name,'duplicate',None,False,json.dumps(base)[:-1]+',"coefficients":[]}')
name='octic_signed_norm_service';base=dict(schema='Theory427SignedNormRequest-v1',receiver='actual-A7-tensor-four-minus-character-integral-target',target_coefficients=[[0,1]])
call(name,'positive',base,True);r=copy.deepcopy(base);r['target_coefficients']=[[1,1],[123,3],[299,-2]];call(name,'changed',r,True)
for label,mut in [('boolean',lambda x:x['target_coefficients'].__setitem__(0,[0,True])),('duplicate-index',lambda x:x.update(target_coefficients=[[0,1],[0,2]])),('wrong-receiver',lambda x:x.update(receiver='projective-fourfold-integral-monodromy')),('false-Smith',lambda x:x.update(smith_factors=[2,2,8]))]:
 r=copy.deepcopy(base);mut(r);call(name,label,r,False)
call(name,'duplicate',None,False,json.dumps(base)[:-1]+',"target_coefficients":[]}')
out=dict(schema='Theory427RootPublicServiceChecks-v1',status='PASS',cases=cases,total=len(cases),automatic_promotions=0,root_adjudicated=False)
(D/'public-service-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',cases=len(cases))))
