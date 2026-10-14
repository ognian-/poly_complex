from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
r=json.load(open(D/'integral-gluing-output-v1.json'));old=json.load(open('campaign-code/theory407/root/marking/compact-original-marking-data-v1.json'));cat=json.load(open('campaign-code/theory406/root/marking/original-anti8-conic-catalog-v1.json'))
M=lambda x:matrix(QQ,x);U=M(r['integral_basis_original22']);Ui=U.inverse();N=M(r['primitive_NS_original22']);J=M(r['known_geometric_lattice_original22']);G=M(old['original22_Gram']);K=M(old['K16_basis_original20']);lines=M(r['branch_lines_original22']);conics=M(r['tauplus_conic_original22']);h=vector(QQ,[0]*20+[1,1]);alllines=list(lines.rows())+[h-v for v in lines.rows()]+[vector(QQ,[0]*20+[1,0]),vector(QQ,[0]*20+[0,1])]
found=[]
for c in cat['curves']:
 if any(c['word'][k] for k in ['h','g','sigma']):continue
 R=vector(QQ,list(vector(QQ,c['original16'])*K)+[0,0])+h
 for k in range(6):
  for a,L in enumerate(alllines):
   for b,LL in enumerate(alllines):
    v=(R+conics[k]+L-LL)/2
    if v*G*v!=-2 or any(x not in ZZ for x in v*Ui):continue
    if all(x in ZZ for x in J.solve_left(v)):continue
    found.append(dict(anti_index=c['index'],tau_index=k,line_plus=a,line_minus=b,original22=list(map(str,v))))
    print(found[-1],flush=True)
    break
   if found:break
  if found:break
 if found:break
(D/'mixed-conic-candidate-v2.json').write_text(json.dumps(dict(status='FOUND'if found else'BOUNDED-NO-CANDIDATE',candidates=found,automatic_promotions=0),indent=2)+'\n')
