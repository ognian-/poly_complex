from pathlib import Path
from fractions import Fraction as Q
import json,subprocess,hashlib
D=Path(__file__).parent;data=json.load(open(D/'compact-original-marking-data-v1.json'));basis=[[Q(v)for v in row]for row in data['full134_Hodge40_basis']]
def request(v):return dict(schema='Theory407CompactOriginalRequest-v1',source_marking=data['marking'],elliptic_marking='Theory405-Legendre-Eplus-negative-Eomega-beta-minus-alpha-v1',embedding='explicit-complex-conic-catalog-and-positive-i-cuberoot3',end_classes=list(map(str,v[:2])),divisor_tensors=[list(map(str,v[2+2*i:4+2*i]))for i in range(22)],transverse_tensor=[list(map(str,v[46+4*i:50+4*i]))for i in range(22)])
cases=[]
for label,coeff in [('positive',[Q(1)]*40),('changed',[Q((-1)**i*(i+1),7)for i in range(40)]),('zero',[Q(0)]*40)]:
 v=[sum((coeff[i]*basis[i][j]for i in range(40)),Q(0))for j in range(134)];cases.append((label,request(v),0))
for label,idx in [('hostile-divisor',2),('hostile-transverse',46),('hostile-boundary-transverse',126)]:
 v=[Q(0)]*134;v[idx]=1;cases.append((label,request(v),2))
x=request([Q(0)]*134);x['embedding']='old4177-label';cases.append(('wrong-embedding',x,2))
x=request([Q(0)]*134);x['end_classes'][0]=True;cases.append(('bool',x,2))
x=request([Q(0)]*134);x['divisor_tensors'][0][0]='1000001';cases.append(('bound',x,2))
rows=[]
for label,req,code in cases:
 ip=D/('compact-'+label+'-input-v1.json');op=D/('compact-'+label+'-output-v1.json');ip.write_text(json.dumps(req,indent=2)+'\n');r=subprocess.run(['python3','-B',str(D/'compact_original_service_v1.py'),'--input',str(ip)],capture_output=True,text=True);assert r.returncode==code,(label,r.stdout,r.stderr);out=json.loads(r.stdout);op.write_text(json.dumps(out,indent=2)+'\n');rows.append(dict(case=label,returncode=r.returncode,status=out['status'],cycles=len(out.get('signed_ideal_cycles',[])),input=str(ip),output=str(op)));print(label,r.returncode,out['status'],flush=True)
(D/'compact-public-controls-v1.json').write_text(json.dumps(dict(schema='Theory407CompactPublicControls-v1',status='PASS',automatic_promotions=0,rows=rows),indent=2)+'\n')
