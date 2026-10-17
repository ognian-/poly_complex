from pathlib import Path
import json,subprocess,copy,hashlib
D=Path(__file__).resolve().parent;R=D.parents[2];(D/'requests').mkdir(exist_ok=True)
def pin(p):b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
base={
'affine':('affine_q8_service_v1.py',False,dict(schema='Theory428AffineQ8Request-v1',receiver='original-U-affine-Q8-full84',word=[1,2],homology84=[1,2,0,0]+[0]*80,claim='declared-affine-action')),
'choice':('moving_profile_service_v1.py',False,dict(schema='Theory428MovingProfileRequest-v1',receiver='original81-label-moving-profile',left=[0,1,2,5],claim='retained-maximal-coupling')),
'cable':('cable_energy_service_v1.py',True,dict(schema='Theory428EnergyCableRequest-v1',receiver='original324-cochain-energy-adapted-Hplus',cochain=[[0,1],[17,-2]],claim='readout-preserving-trial')),
'metric':('metric_minor_v1.py',True,dict(schema='Theory428MetricMinorRequest-v1',receiver='actual-Work2-new-phase-Jacobian',weights=[1,2],claim='guarded-Schur-lower-bound'))}
rows=[]
for key,(script,sage,b)in base.items():
 changed=copy.deepcopy(b)
 if key=='affine':changed.update(word=[6,7,2],homology84=[0]*4+[3]+[0]*79)
 if key=='choice':changed['left']=[0,3,17,28,51]
 if key=='cable':changed['cochain']=[[1,-3],[59,2],[323,1]]
 if key=='metric':changed.update(receiver='actual-Q8-original-T4-pullback',weights=[2,3,5,7])
 hostile=copy.deepcopy(b);hostile['receiver']='unregistered-original-comparison'
 claim=copy.deepcopy(b);claim['claim']='general-Hodge-or-native-state'
 malformed=copy.deepcopy(b)
 if key=='affine':malformed['word']=[True]
 if key=='choice':malformed['left']=[0,0]
 if key=='cable':malformed['cochain']=[[0,True]]
 if key=='metric':malformed['weights']=[0,2]
 for tag,q,want in [('valid',b,'PASS'),('changed',changed,'PASS'),('receiver',hostile,'REFUSED'),('claim',claim,'REFUSED'),('malformed',malformed,'REFUSED')]:
  f=D/'requests'/f'{key}-{tag}.json';f.write_text(json.dumps(q)+'\n');cmd=(['bash','campaign-code/theory361/run-python.sh']if sage else['python3','-B'])+[str((D/script).relative_to(R)),str(f.relative_to(R))];run=subprocess.run(cmd,cwd=R,capture_output=True);assert run.returncode==0,(cmd,run.stderr.decode());o=json.loads(run.stdout);assert o['status']==want,(key,tag,o);rows.append(dict(service=key,case=tag,argv=cmd,request=pin(f),expected=want,output=o,stderr=run.stderr.decode()))
  print(key,tag,want,flush=True)
(D/'public-service-checks-v1.json').write_text(json.dumps(dict(schema='Theory428IntegralPublicServiceChecks-v1',status='PASS',calls=rows,automatic_promotions=0),indent=2)+'\n')
