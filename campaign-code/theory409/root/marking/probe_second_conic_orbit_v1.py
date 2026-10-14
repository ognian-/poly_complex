from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;r=json.load(open('campaign-code/theory408/root/marking/integral-gluing-output-v1.json'));old=json.load(open('campaign-code/theory407/root/marking/compact-original-marking-data-v1.json'));cat=json.load(open('campaign-code/theory406/root/marking/original-anti8-conic-catalog-v1.json'))['curves'];mixed=json.load(open(D/'missing-coset-period-span-output-v2.json'))['searches'][6]['candidates'][0]
M=lambda x:matrix(QQ,x);G=M(old['original22_Gram']);K=M(old['K16_basis_original20']);N=M(r['primitive_NS_original22']);J=M(json.load(open('campaign-code/theory408/root/marking/mixed-orbit-output-v2.json'))['basis_original22']);U=M(r['integral_basis_original22']);h=vector(QQ,[0]*20+[1,1]);tau=M(r['tauplus_conic_original22']);lines=M(r['branch_lines_original22']);labels=[-2,-1,0,1,2];lookup={}
for c in cat:
 if c['field']['g_polynomial']==cat[48]['field']['g_polynomial'] and c['word']['h']==0:
  lookup[c['field']['g_root_index'],c['word']['g'],c['word']['sigma']]=vector(QQ,list(vector(QQ,c['original16'])*K)+[0,0])+h
rows=[];records=[]
for root in [0]:
 for a in range(4):
  for b in range(3):
   rr=[lookup[root,a,(1+b)%3],lookup[root,(1+a)%4,(1+b)%3]]
   ss=[-tau[3+(1+b)%3],tau[3+(2+b)%3]]
   if a%2:ss=[-v for v in ss]
   v=sum(rr+ss,vector(QQ,22))/2
   assert v*G*v==-2 and v*G*h==2 and all(x in ZZ for x in v*U.inverse())
   rows.append(v);records.append(dict(root_index=root,g=a,sigma=b,original22=list(map(str,v)),equation_rule='Push forward the new mixed-conic ideal by g^a then sigma^b with the declared g root embedding (fixed z12).'))
assert rows[0]==vector(QQ,mixed['original22'])
L=span(ZZ,list(J.rows())+rows);B=L.basis_matrix();idx=sqrt(abs((B*G*B.transpose()).det()/M(r['primitive_NS_Gram']).det()))
out=dict(schema='Theory409CandidateSecondConicOrbitGluing-v1',status='PASS',automatic_promotions=0,orbit=records,basis_original22=[[str(v)for v in row]for row in B.rows()],known_plus_mixed_index_in_primitive_NS=str(idx),distinct_classes=len(set(tuple(x)for x in rows)),quotient_smith=[int(v)for v in N.solve_left(B).change_ring(ZZ).elementary_divisors()],all_actual_equations_by_declared_automorphisms=False,guard='Candidate equations still undergoing reconstruction')
(D/'second-conic-orbit-candidate-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS mixedorbit index',idx)
