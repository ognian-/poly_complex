from sage.all import *
from pathlib import Path
from hashlib import sha256
import json,copy
import integral_hodge40_service_v1 as service
D=Path(__file__).parent;rd=lambda p:json.loads(Path(p).read_text());M=lambda x:matrix(QQ,x)
data=rd(D/'integral40-coordinate-output-v1.json');cat=rd(D/'integral-cycle-catalog-v1.json');B=M(data['Hodge40_basis_integral134']);curves={g['id']:vector(QQ,g['NS_coordinates'])for g in cat['generators']};raw=M(data['raw_W_sigmaW_integral134'])
def reconstructed(output):
 result=vector(QQ,134)
 for c in output['signed_ideal_cycles']:
  name=c['cycle_id'];a=c['coefficient'];assert type(a)is int
  assert c['dimension']==2 and c['multiplicity']==1 and c['saturated']
  if name=='pointS-times-A':v=B[0]
  elif name=='S-times-pointA':v=B[1]
  elif name in ['W0','sigma_W0']:v=raw[['W0','sigma_W0'].index(name)]
  else:
   id,factor=name.rsplit('-F',1);n=curves[id];v=sum((n[i]*B[2+2*i+int(factor)-1]for i in range(18)),vector(QQ,134))
  result+=a*v
 return result
base=dict(schema=service.SCHEMA,source_marking=service.MARK,integral134_coordinates=[0]*134)
cases=[]
for i,row in enumerate(B.rows()):cases.append(('basis-'+str(i),row))
cases.extend([('zero',vector(QQ,134)),('changed-signed-full',vector(QQ,[(-1)**i*(i%7)for i in range(40)])*B),('raw-W',raw[0]),('raw-sigmaW',raw[1])])
for i,t in enumerate(rd(D/'retained-target-integral-recipes-v1.json')['targets']):
 for factor in [1,2]:cases.append(('retained-target%d-F%d'%(i,factor),sum((QQ(t['NS_coordinates'][j])*B[2+2*j+factor-1]for j in range(18)),vector(QQ,134))))
receipts=[]
for name,v in cases:
 assert all(x in ZZ for x in v)
 req=copy.deepcopy(base);req['integral134_coordinates']=list(map(int,v));o=service.run(req);assert o['status']=='checked';assert reconstructed(o)==v
 receipts.append(dict(case=name,status='PASS',cycles=len(o['signed_ideal_cycles']),response_sha256=sha256(json.dumps(o,sort_keys=True).encode()).hexdigest()))
 if name in ['basis-39','changed-signed-full','retained-target0-F1']:
  (D/(name+'-request-v1.json')).write_text(json.dumps(req,indent=2)+'\n')
# A vector invisible in the chosen pivot coordinates must still be rejected.
nonpivot=next(i for i in range(134)if i not in data['Hodge_pivot_columns']);bad=copy.deepcopy(base);bad['integral134_coordinates'][nonpivot]=1;assert service.run(bad)['status']=='rejected';receipts.append(dict(case='full-residual-not-pivot-only',status='REJECTED'))
hostiles=[]
for field,value in [('schema','wrong'),('source_marking','Work2'),('integral134_coordinates',[True]+[0]*133),('integral134_coordinates',[0.0]+[0]*133),('integral134_coordinates',[100001]+[0]*133),('integral134_coordinates',[0]*133),('integral134_coordinates',{'x':1})]:
 b=copy.deepcopy(base);b[field]=value;hostiles.append((field+str(type(value)),b))
b=copy.deepcopy(base);b['extra']=1;hostiles.append(('extra',b))
for name,b in hostiles:
 try:service.run(b)
 except ValueError:receipts.append(dict(case=name,status='REJECTED'))
 else:raise AssertionError(name)
# Output-conservation hostiles: omit raw algebraic corrections or flip a sheet coefficient.
o=service.run(dict(base,integral134_coordinates=list(map(int,raw[0]))));bad=copy.deepcopy(o);bad['signed_ideal_cycles'][0]['coefficient']+=1;assert reconstructed(bad)!=raw[0]
out=dict(schema='Theory409IntegralHodge40ServiceProbe-v1',status='PASS',automatic_promotions=0,valid_cases=len(cases),malformed_or_nonHodge_rejections=1+len(hostiles),output_mutation_rejected=True,independent_class_sum_method='Sage rational matrices from actual divisor columns and raw correspondence classes; not service pivot projection',cases=receipts)
(D/'integral40-service-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(cases),'full134 identities;',1+len(hostiles),'hostiles')
