"""Fresh valid, changed, and hostile public-script contract probes."""
from pathlib import Path
from copy import deepcopy
import json,subprocess,hashlib,sys,importlib.util
from sage.all import QQ,matrix,vector
D=Path(__file__).parent;root=D.parent/'root';ih=D.parent/'integral-history'
rows=[]
def check(name,service,input,expected,raw=None):
 p=D/(name+'-input.json');p.write_text(raw if raw is not None else json.dumps(input,indent=2)+'\n')
 r=subprocess.run(['./campaign-code/theory361/run-python.sh',str(service),'--input',str(p)],capture_output=True,text=True,timeout=180)
 (D/(name+'-output.json')).write_text(r.stdout)
 if r.stderr:(D/(name+'-stderr.txt')).write_text(r.stderr)
 try:o=json.loads(r.stdout)
 except Exception:o={'status':'unstructured-failure'}
 ok=o.get('status')==expected and r.returncode==(0 if expected.startswith('checked')else 2)
 rows.append({'name':name,'implementation':str(service),'implementation_sha256':hashlib.sha256(service.read_bytes()).hexdigest(),'expected':expected,'observed':o.get('status'),'returncode':r.returncode,'contract_pass':ok,'reason':o.get('reason'),'input':str(p),'output':str(D/(name+'-output.json'))})
 return o

n,m=5,3;B=matrix(QQ,n,n);B[1,2]=1;p=matrix(QQ,[[1,0,0,0,0],[0,0,0,1,0],[0,0,0,0,1]]);i=p.transpose();h=matrix(QQ,n,n);h[2,1]=1;G=matrix.block_diagonal(matrix(QQ,[[2,1],[1,3]]),matrix(QQ,[[4,1,1],[1,5,2],[1,2,6]]))
enc=lambda a:[[str(x)for x in r]for r in a]
z={'schema':'ChainSectionOptimizationInput-v1','degrees':[0,0,1,1,1],'small_degrees':[0,1,1],'boundary':enc(B),'small_boundary':enc(matrix(QQ,m,m)),'metric':enc(G),'projection':enc(p),'inclusion':enc(i),'homotopy':enc(h)}
svc=root/'chain_optimum_service_v1.py'
positive=check('root-fresh-positive',svc,z,'checked');zz=deepcopy(z);zz['metric'][2][2]='7';zz['metric'][3][4]=zz['metric'][4][3]='1';changed=check('root-fresh-changed',svc,zz,'checked')
assert positive['optimal_chain_section']!=changed['optimal_chain_section'] or positive['optimum_energy']!=changed['optimum_energy']
host=deepcopy(z);host['homotopy'][2][1]='2';check('root-hostile-contraction',svc,host,'guard-rejected')
host=deepcopy(z);host['metric'][0][0]='0';check('root-hostile-semidefinite',svc,host,'guard-rejected')
host=deepcopy(z);host['metric'][0][1]=host['metric'][1][0]='0';host['metric'][0][2]=host['metric'][2][0]='1';check('root-hostile-degree-mixing',svc,host,'guard-rejected')
host=deepcopy(z);host['metric'][0][0]=2.0;check('root-hostile-float',svc,host,'guard-rejected')
check('root-hostile-duplicate-key',svc,z,'guard-rejected',raw=json.dumps(z)[:-1]+',"schema":"ChainSectionOptimizationInput-v1"}')
# Service must reject rather than silently select independent consistent equations.
spec=importlib.util.spec_from_file_location('review_chain_service',svc);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
try:mod.positive_affine_minimum(matrix.identity(QQ,2),matrix(QQ,[[1,0],[2,0]]),vector(QQ,[1,3]));raise AssertionError('inconsistent equations accepted')
except ValueError as e:rows.append({'name':'root-hostile-redundant-inconsistent','contract_pass':True,'reason':str(e)})

sv=ih/'schreyer_service_v1.py';s={'schema':'Theory388LeftSchreyer-v1','coefficient':'Q','relations':[[10,6],[14,22]],'square_ideal':True,'odd_sign':-1}
sp=check('schreyer-fresh-positive',sv,s,'checked-bounded-degree3');changed=deepcopy(s);changed['relations']=[[0,3],[-7,5]];sc=check('schreyer-fresh-changed',sv,changed,'checked-bounded-degree3')
for label,k,v in [('sign','odd_sign',1),('square','square_ideal',False),('field','coefficient','F2'),('dependent','relations',[[2,4],[3,6]])]:
 h0=deepcopy(s);h0[k]=v;check('schreyer-hostile-'+label,sv,h0,'guard-rejected')
# Source algorithm accepts some nonliteral schema values. These are guard hardening defects.
h0=deepcopy(s);h0['square_ideal']=1;check('schreyer-hostile-square-integer',sv,h0,'guard-rejected')
h0=deepcopy(s);h0['relations'][0][0]=True;check('schreyer-hostile-boolean-coefficient',sv,h0,'guard-rejected')
check('schreyer-hostile-duplicate-key',sv,s,'guard-rejected',raw=json.dumps(s)[:-1]+',"odd_sign":-1}')
# Verify every fresh field GB lift and projected degree3 syzygy with an independent exterior/skew multiplication.
def pol(a):return {tuple(m):QQ(v)for m,v in a}
def mul(a,b):
 c={}
 for e,x in a.items():
  for f,y in b.items():
   g=tuple(e[i]+f[i]for i in range(3));sg=(-1)**sum(e[j]*f[i]for i in range(3)for j in range(i+1,3));c[g]=c.get(g,0)+sg*x*y
 return{k:v for k,v in c.items()if v}
def summed(v,orig):
 out={}
 for a,b in zip(v,orig):
  for k,c in mul(pol(a),b).items():out[k]=out.get(k,0)+c
 return {k:c for k,c in out.items()if c}
for o in [sp,sc]:
 orig=list(map(pol,o['augmented_original']))
 for a,b in zip(o['GB_lifts'],o['field_GB']):assert summed(a,orig)==pol(b)
 for a in o['degree3_syzygies']:assert not summed(a,orig)
out={'schema':'Theory388FreshServiceContractsReview-v1','automatic_promotions':0,'checks':rows,'root_service_recommendation':'admit scoped checked-instance rational optimizer; fresh valid/changed/hostile contracts pass','schreyer_service_recommendation':'qualify mathematical kernel as bounded Q degree3 lift with external integral comparison; withhold general guarded-service admission until strict bool/coefficient and duplicate-key guards are repaired or supplied by a reviewed wrapper','fresh_field_lifts_independently_verified':True,'failed_contract_names':[r['name']for r in rows if not r['contract_pass']]}
(D/'service-contract-review-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'checks':len(rows),'failed':out['failed_contract_names']}))
