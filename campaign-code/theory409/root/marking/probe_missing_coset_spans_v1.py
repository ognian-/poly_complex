from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
read=lambda p:json.loads(Path(p).read_text())
J=matrix(QQ,read('campaign-code/theory408/root/marking/mixed-orbit-output-v2.json')['basis_original22'])
short=read('campaign-code/theory408/root/marking/short-divisor-output-v1.json')['rows']
out=[]
for version in [1,2,3]:
 src='campaign-code/theory408/root/marking/small-period-span-output-v'+str(version)+'.json'
 data=read(src);basis=matrix(QQ,data['basis']);space=basis.row_space();found=[]
 for rr in short:
  if rr['degree']!='2':continue
  v=vector(QQ,rr['original22'])
  if all(x in ZZ for x in J.solve_left(v)):continue
  if v in space:
   c=basis.solve_left(v)
   found.append(dict(original22=list(map(str,v)),coefficients=list(map(str,c)),nonzero=sum(x!=0 for x in c),coefficient_l1=str(sum(abs(x) for x in c))))
 found.sort(key=lambda r:(r['nonzero'],QQ(r['coefficient_l1'])))
 out.append(dict(source=src,anti_indices=data['anti_indices'],tau_indices=data['tau_indices'],candidates=found[:4],count=len(found)))
(D/'missing-coset-period-span-output-v1.json').write_text(json.dumps(dict(status='PASS',automatic_promotions=0,searches=out),indent=2)+'\n')
for row in out:print(row['source'],row['count'],row['candidates'][:1])
