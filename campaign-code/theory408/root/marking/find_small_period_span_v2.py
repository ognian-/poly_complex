from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
r=json.load(open(D/'integral-gluing-output-v1.json'));old=json.load(open('campaign-code/theory407/root/marking/compact-original-marking-data-v1.json'));cat=json.load(open('campaign-code/theory406/root/marking/original-anti8-conic-catalog-v1.json'));short=json.load(open(D/'short-divisor-output-v1.json'))
M=lambda x:matrix(QQ,x);K=M(old['K16_basis_original20']);h=vector(QQ,[0]*20+[1,1]);lines=M(r['branch_lines_original22']);conics=M(r['tauplus_conic_original22']);E=identity_matrix(QQ,22)
choices=[c for c in cat['curves'] if c['field']['g_polynomial']==cat['curves'][0]['field']['g_polynomial'] and c['field']['g_root_index']==0]
rows=[vector(QQ,list(vector(QQ,c['original16'])*K)+[0,0])+h for c in choices]+list(conics[:3])+list(lines.rows())+[E[20],E[21]]
B=M(rows);V=B.row_space();found=[]
for rr in short['rows']:
 if not rr['outside_known_lattice'] or rr['degree']!='2':continue
 v=vector(QQ,rr['original22'])
 if v in V:
  found.append(dict(root=rr,coefficients=list(map(str,B.solve_left(v)))))
  if len(found)==3:break
out=dict(schema='Theory408SmallExactPeriodSpanCandidates-v1',status='FOUND'if found else'BOUNDED-NO-CANDIDATE',anti_indices=[c['index']for c in choices],tau_indices=[0,1,2],ordered_branches=['L_-2','L_-1','L_0','L_1','L_2','Bplus','Bminus'],basis= [[str(v)for v in row]for row in B.rows()],candidates=found,automatic_promotions=0)
(D/'small-period-span-output-v2.json').write_text(json.dumps(out,indent=2)+'\n');print(out['status'],len(found));print([r['coefficients']for r in found])
