import json,subprocess,pathlib,hashlib
D=pathlib.Path(__file__).parent;cmd=['python3',str(D/'special84_service_v1.py'),'--input'];rows=[]
for name in ['positive','changed','zero']:
 p=D/('special84-'+name+'-input-v1.json');r=subprocess.run(cmd+[str(p)],capture_output=True,text=True);out=json.loads(r.stdout);assert r.returncode==0 and out['status']=='checked';assert len(out['signed_ideal_cycles'])=={'positive':1,'changed':2,'zero':0}[name];rows.append({'case':name,'returncode':r.returncode,'status':out['status'],'cycles':len(out['signed_ideal_cycles']),'stdout_sha256':hashlib.sha256(r.stdout.encode()).hexdigest()})
b=json.loads((D/'special84-positive-input-v1.json').read_text());hostile=[]
x=dict(b);x['receiver']='original134';hostile.append(('wrongreceiver',json.dumps(x)))
x=dict(b);x['coefficients']=x['coefficients'][:83];hostile.append(('wronglength',json.dumps(x)))
x=dict(b);x['coefficients']=list(x['coefficients']);x['coefficients'][0]='2/4';hostile.append(('noncanonical',json.dumps(x)))
x=dict(b);x['coefficients']=list(x['coefficients']);x['coefficients'][0]=1;hostile.append(('wrongtype',json.dumps(x)))
hostile.append(('duplicate','{"receiver":"wrong",'+json.dumps(b)[1:]))
for name,txt in hostile:
 p=D/('special84-hostile-'+name+'-input-v1.json');p.write_text(txt+'\n');r=subprocess.run(cmd+[str(p)],capture_output=True,text=True);out=json.loads(r.stdout);assert out['status']=='rejected';rows.append({'case':name,'returncode':r.returncode,'status':out['status'],'reason':out['reason']})
(D/'special84-cli-validation-v1.json').write_text(json.dumps({'schema':'Theory408Special84CLIValidation-v1','status':'PASS','rows':rows,'automatic_promotions':0},indent=2)+'\n');print('PASS three actual CLI positives and five hostile requests')
