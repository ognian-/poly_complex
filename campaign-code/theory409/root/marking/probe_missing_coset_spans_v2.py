from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
read=lambda p:json.loads(Path(p).read_text())
J=matrix(QQ,read('campaign-code/theory408/root/marking/mixed-orbit-output-v2.json')['basis_original22'])
short=read('campaign-code/theory408/root/marking/short-divisor-output-v1.json')['rows']
out=[]
glue=read('campaign-code/theory408/root/marking/integral-gluing-output-v1.json')
old=read('campaign-code/theory407/root/marking/compact-original-marking-data-v1.json')
cat=read('campaign-code/theory406/root/marking/original-anti8-conic-catalog-v1.json')['curves']
K=matrix(QQ,old['K16_basis_original20']);h=vector(QQ,[0]*20+[1,1]);tau=matrix(QQ,glue['tauplus_conic_original22']);lines=matrix(QQ,glue['branch_lines_original22']);E=identity_matrix(QQ,22)
for offset in [0,12,24,48]:
 choices=cat[offset:offset+12]
 for tauindices in [[3,4,5],[0,1,2,3,4,5]]:
  rows=[vector(QQ,list(vector(QQ,c['original16'])*K)+[0,0])+h for c in choices]+[tau[i] for i in tauindices]+list(lines.rows())+[E[20],E[21]]
  basis=matrix(QQ,rows);space=basis.row_space();found=[]
  for rr in short:
   if rr['degree']!='2':continue
   v=vector(QQ,rr['original22'])
   if all(x in ZZ for x in J.solve_left(v)):continue
   if v in space:
    c=basis.solve_left(v)
    found.append(dict(original22=list(map(str,v)),coefficients=list(map(str,c)),nonzero=sum(x!=0 for x in c),coefficient_l1=str(sum(abs(x) for x in c))))
  found.sort(key=lambda r:(r['nonzero'],QQ(r['coefficient_l1'])))
  out.append(dict(source='new changed tau-family span',anti_indices=[c['index']for c in choices],tau_indices=tauindices,basis=[[str(v)for v in row]for row in basis.rows()],candidates=found[:6],count=len(found)))
(D/'missing-coset-period-span-output-v2.json').write_text(json.dumps(dict(status='PASS',automatic_promotions=0,searches=out),indent=2)+'\n')
for row in out:print(row['source'],row['count'],row['candidates'][:1])
