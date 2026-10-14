from pathlib import Path
import json,subprocess,hashlib
D=Path(__file__).parent;data=json.load(open(D/'norm-branch-principal-data-v1.json'))
schema='Theory412PrincipalFunctionRequest-v1';receiver=data['receiver'];H=data['relation_basis'];V=data['function_divisors']
cross=[a-2*b for a,b in zip(V[0],V[20])]
cases=[('cross-catalog',cross,'CONSTRUCTED'),('changed-signed',[a-3*b for a,b in zip(H[0],H[-1])],'CONSTRUCTED'),('zero',[0]*36,'CONSTRUCTED'),('nonrelation',[1]+[0]*35,'CHECKED-NONRELATION'),('boolean',[True]+[0]*35,'GUARD-REJECTED'),('bound',[100001]+[0]*35,'GUARD-REJECTED'),('old-width',[0]*24,'GUARD-REJECTED'),('fraction',[0.5]+[0]*35,'GUARD-REJECTED'),('wrong-receiver',[0]*36,'GUARD-REJECTED')]
rows=[]
def pin(p):
 b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
for name,vec,expect in cases:
 req=dict(schema=schema,receiver=receiver,divisor_coefficients=vec)
 if name=='wrong-receiver':req['receiver']='Theory411-actual-common-K192-anti24-35-48-59'
 ip=D/(name+'-principal-request-v1.json');op=D/(name+'-principal-output-v1.json');ip.write_text(json.dumps(req,indent=2)+'\n')
 r=subprocess.run(['python3','-B',str(D/'principal_function_service_v1.py'),'--input',str(ip)],capture_output=True,text=True)
 out=json.loads(r.stdout);assert out['status']==expect,(name,r.stderr,r.stdout);assert r.returncode==(2 if expect=='GUARD-REJECTED' else 0)
 op.write_text(r.stdout);rows.append(dict(name=name,expected=expect,observed=out['status'],exit_code=r.returncode,input=pin(ip),output=pin(op)))
result=dict(schema='Theory412PrincipalServiceProbes-v1',status='PASS',automatic_promotions=0,cases=rows,limits=['Primary author checks; fresh independent public/runtime review still required','Separately callable36divisor service, not native composition'])
(D/'principal-service-probes-v1.json').write_text(json.dumps(result,indent=2)+'\n');print('PASS',len(rows),'changed service probes')
