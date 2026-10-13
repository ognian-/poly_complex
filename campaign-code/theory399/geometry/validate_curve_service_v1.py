from pathlib import Path
import json,subprocess,hashlib,importlib.util
P=Path(__file__).parent
cases=[]
for name,expected in [('positive',0),('changed',0),('j7',0),('hostile',2)]:
 f=P/f'curve-{name}-input-v1.json';r=subprocess.run(['python3',str(P/'curve_pairing_service_v1.py'),'--input',str(f)],capture_output=True,text=True);assert r.returncode==expected
 o=P/f'curve-{name}-output-v1.json';o.write_text(r.stdout);cases.append({'input':str(f),'output':str(o),'returncode':r.returncode,'expected':expected})
base=json.loads((P/'curve-positive-input-v1.json').read_text())
for name,text in [('bool',json.dumps(dict(base,coefficients=[True,-1]))),('float',json.dumps(dict(base,coefficients=[1.0,-1]))),('field',json.dumps(dict(base,base_field='F9'))),('duplicate','{"schema":"Theory399FrobeniusCurveRequest-v1","schema":"bad"}'),('oversize',' '*2049),('zero',json.dumps(dict(base,coefficients=[0]))),('nonfinite','{"x":NaN}')]:
 f=P/f'curve-{name}-input-v1.json';f.write_text(text);r=subprocess.run(['python3',str(P/'curve_pairing_service_v1.py'),'--input',str(f)],capture_output=True,text=True);assert r.returncode==2
 o=P/f'curve-{name}-output-v1.json';o.write_text(r.stdout);cases.append({'input':str(f),'output':str(o),'returncode':r.returncode,'expected':2})
a=json.load(open(P/'curve-positive-output-v1.json'));b=json.load(open(P/'curve-changed-output-v1.json'));c=json.load(open(P/'curve-j7-output-v1.json'))
assert a['isogeny_degree']==268 and b['isogeny_degree']==268**2 and c['isogeny_degree']==28
assert a['Jacobian_divisor_pairings']==list(map(int,json.load(open(P/'full25-lang-curves-v1.json'))['Lang_pairing']))
(P/'curve-service-validation-v1.json').write_text(json.dumps({'schema':'Theory399CurveServiceValidation-v1','status':'PASS','cases':cases,'automatic_promotions':0,'native':False},indent=2)+'\n');print('PASS',len(cases),'service positive/changed/hostile checks')
