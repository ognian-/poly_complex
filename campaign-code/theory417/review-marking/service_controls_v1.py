from pathlib import Path
import json,subprocess,sys,hashlib,os
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;P=ROOT/'campaign-code/theory417/root/marking'
H=json.loads((P/'principal174-compilation-v1.json').read_text())['relation_basis'];K=json.loads((P/'product312-compilation-v1.json').read_text())['original_divisor_relation_basis'];runs=[]
def exercise(name,kind):
 n=192 if kind=='principal'else 352;key='divisor_coefficients'if kind=='principal'else'cycle_coefficients';schema='Theory417Principal174Request-v1'if kind=='principal'else'Theory417OriginalProduct312Request-v1';recv='Theory417-actual-catalog192-fullrank174-retained-individual-places'if kind=='principal'else'Theory409-fixed-K3-abelian-catalog352-v1'
 zero=[0]*n
 if kind=='principal':positive=[a-2*b for a,b in zip(H[114],H[173])]
 else:
  positive=[0]*n
  for i in range(174):positive[2*i]=K[0][i]-K[44][i];positive[2*i+1]=K[155][i]
 base=dict(schema=schema,receiver=recv,**{key:positive});cases=[('valid_mixture',base,'CONSTRUCTED'),('zero',dict(base,**{key:zero}),'CONSTRUCTED')]
 non=zero[:];non[-1]=1;cases.append(('nonrelation',dict(base,**{key:non}),'CHECKED-NONRELATION'))
 for label,val in [('bool',True),('float',1.0),('too_large',100001)]:
  v=zero[:];v[0]=val;cases.append((label,dict(base,**{key:v}),'GUARD-REJECTED'))
 cases.extend([('wrong_receiver',dict(base,receiver=recv+'-changed-fixedpoint'),'GUARD-REJECTED'),('extra_support',dict(base,Fj_ideal=['changed']),'GUARD-REJECTED'),('short_vector',dict(base,**{key:zero[:-1]}),'GUARD-REJECTED')])
 cases.append(('duplicate_key',json.dumps(base)[:-1]+',"receiver":'+json.dumps(recv)+'}','GUARD-REJECTED'))
 for label,request,expected in cases:
  slug=name.removesuffix('.py')+'-'+label;ip=D/(slug+'-request.json');ip.write_text(request if isinstance(request,str)else json.dumps(request));p=subprocess.run([sys.executable,str(P/name),'--input',str(ip)],env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),capture_output=True,text=True);assert not p.stderr,(name,label,p.stderr)
  response=json.loads(p.stdout);assert response['status']==expected,(name,label,response);assert response['automatic_promotions']==0
  if expected=='CONSTRUCTED':
   assert response['native_composable']is False
   if kind=='product':assert len(response['witnesses'])==(2 if label=='valid_mixture'else 0)
   if kind=='principal':assert response['divisor_coefficients']==request[key]
  if label in ['valid_mixture','zero','nonrelation']:(D/(slug+'-response.json')).write_text(p.stdout)
  runs.append(dict(service=name,case=label,status=response['status'],exit_code=p.returncode,response_sha256=hashlib.sha256(p.stdout.encode()).hexdigest()))
 for f in D.glob(name.removesuffix('.py')+'-*-request.json'):f.unlink()
for version in [1,2]:
 exercise(f'catalog_principal174_v{version}.py','principal');exercise(f'product312_witness_service_v{version}.py','product')
out=dict(schema='Theory417IndependentCallableReview-v1',automatic_promotions=0,controls=runs,passed=len(runs),algorithm_authority='Separately callable bounded exact recipe constructor, not native composition or formal proof',pins=[dict(path=str(f.relative_to(ROOT)),bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest())for f in [P/'catalog_principal174_v1.py',P/'catalog_principal174_v2.py',P/'product312_witness_service_v1.py',P/'product312_witness_service_v2.py']]);(D/'service-controls-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(runs),'actual CLI controls')
