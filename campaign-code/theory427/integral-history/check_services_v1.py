from pathlib import Path
import json,gzip,subprocess,copy,sys,concurrent.futures
D=Path(__file__).resolve().parent;R=D.parents[2];O=D/'requests';O.mkdir(exist_ok=True);jobs=[]
def add(name,script,q,status='PASS',sage=False):
 p=O/(name+'.json');p.write_text(json.dumps(q)+'\n');cmd=['bash','campaign-code/theory361/run-python.sh',str((D/script).relative_to(R)),str(p.relative_to(R))]if sage else['python','-B',str((D/script).relative_to(R)),str(p.relative_to(R))];jobs.append((name,cmd,p,status))
m=json.load(gzip.open(D/'signed23-matrices-v1.json.gz','rt'))
for k in [0,1,2,3]:
 a=m[f'd{k+1}']
 for seed in [7,19]:
  x=[(i*seed%11-5)if i%31==0 else 0 for i in range(a['shape'][1])];v=[0]*a['shape'][0]
  for i,j,z in a['entries']:v[i]+=z*x[j]
  q=dict(schema='Theory427Signed23FillerRequest-v1',receiver='original-signed-Moore-internal23',homology_degree=k,cycle=v);add(f'signed-{k}-{seed}','signed23_service_v1.py',q)
 q['cycle'][0]=True;add(f'signed-bool-{k}','signed23_service_v1.py',q,'REFUSED')
q=dict(schema='Theory427OriginalQ8MapRequest-v1',receiver='original-punctured-coordinate-T4-to-Q8-T8',choice=5,compact_cycle=[1,-2,3,4],claim='continuous-map-retained-metric');add('q8-changed','original_q8_map_v1.py',q,sage=True)
for label,key,value in [('curve','receiver','C49'),('metric','claim','originalWork2isometry'),('bool','choice',True)]:
 z=copy.deepcopy(q);z[key]=value;add('q8-'+label,'original_q8_map_v1.py',z,'REFUSED',True)
q=dict(schema='Theory427Work2CableRequest-v1',receiver='original-Work2-phase-to-full-Hplus',a=[1,1000000],b=[1,10000000000],potential_scale=1,preserve_generator=False);add('cable-changed','work2_cable_map_v1.py',q,sage=True)
for label,key,value in [('potential','potential_scale',0),('clock','preserve_generator',True),('outside','a',[1,1]),('bool','potential_scale',True)]:
 z=copy.deepcopy(q);z[key]=value;add('cable-'+label,'work2_cable_map_v1.py',z,'REFUSED',True)
q=dict(schema='Theory427NextPostnikovRequest-v1',receiver='same-X-pi4-F2Laurent81',terms=[[0,[0,0,0,0],3],[17,[1,-2,0,1],1]],operation='reflect',translation=[0,0,0,0]);add('pi4-reflect','postnikov_next_v1.py',q)
z=copy.deepcopy(q);z['operation']='translate';z['translation']=[2,0,-1,3];add('pi4-translate','postnikov_next_v1.py',z)
for label,key,value in [('receiver','receiver','originalV'),('bool','translation',[True,0,0,0]),('tower','operation','full-tower')]:
 z=copy.deepcopy(q);z[key]=value;add('pi4-'+label,'postnikov_next_v1.py',z,'REFUSED')
q=dict(schema='Theory427OriginalBoundaryCocycleRequest-v1',receiver='unsuspended-P2Q2-original-ghl-Haar',word=['g','h','g-','l'],point=[1,2,3]);add('boundary-mixed','building_cocycle_v1.py',q)
for label,key,value in [('receiver','receiver','suspended'),('zero','point',[0,0,0]),('bool','point',[True,2,3])]:
 z=copy.deepcopy(q);z[key]=value;add('boundary-'+label,'building_cocycle_v1.py',z,'REFUSED')
def run(job):
 name,cmd,p,wanted=job;r=subprocess.run(cmd,cwd=R,capture_output=True,text=True);op=O/(name+'-result.json');op.write_text(r.stdout);(O/(name+'-stderr.txt')).write_text(r.stderr);out=json.loads(r.stdout);assert r.returncode==0 and out['status']==wanted,(name,r.stdout,r.stderr);return dict(name=name,argv=cmd,request=str(p.relative_to(R)),response=str(op.relative_to(R)),expected=wanted,actual=out['status'])
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as ex:rows=list(ex.map(run,jobs))
(D/'public-service-checks-v1.json').write_text(json.dumps(dict(schema='Theory427IntegralPublicServiceChecks-v1',status='PASS',rows=rows,automatic_promotions=0),indent=2)+'\n');print('PASS',len(rows),'actualpublicinvocations')
