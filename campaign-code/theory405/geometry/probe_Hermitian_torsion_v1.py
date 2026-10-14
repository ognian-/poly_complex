from sage.all import *
from pathlib import Path
import json,time
P=Path(__file__).parent;start=time.time();K=GF(3**6,'a');g=K.multiplicative_generator();ii=g**182;c=g**13
assert ii**2==-1
M12=matrix(K,[[c,c,0],[-c**27,c**27,0],[0,0,1]]);M23=matrix(K,[[1,0,0],[0,c,c],[0,-c**27,c**27]]);M=M12*M23;N=M12*M23*M12
E=EllipticCurve(K,[-1,0]);O=E(0)
# H:x28+y28+z28=0 -> elliptic quotient U²+V4+1=0 -> E:Y²=X³-X.
def q(Pt):
 x,y,z=Pt
 if not z:
  assert y
  eps=(x/y)**14/ii;assert eps in [K(1),K(-1)];return E(2*eps,0)
 v=(y/z)**7;w=(x/z)**14/ii
 assert w*w==v**4+1
 if not v:return O if w==1 else E(0,0)
 X=2*(w+1)/v**2;Y=4*(w+1)/v**3;return E(X,Y)
roots=[r for r in K if r**28==-1];assert len(roots)==28
branches=sorted(set(r**4 for r in roots),key=str);assert len(branches)==7
rows=[];actions={}
for name,A in [('M',M),('N',N)]:
 inf=sum((q(A*vector(K,[r,1,0]))for r in roots),O)
 vals=[]
 for a in branches:
  lifts=[r for r in roots if r**4==a];assert len(lifts)==4
  finite=sum((q(A*vector(K,[r,0,1]))for r in lifts),O)
  val=14*finite-2*inf;assert 2*val==O;vals.append(val)
 assert sum(vals,O)==O
 actions[name]=vals
 rows.append({'map':name,'branch_images':[list(map(str,V))for V in vals],'kills_all_geometric_2torsion':all(v==O for v in vals),'nonzero_branch_images':sum(v!=O for v in vals),'infinity_sum':list(map(str,inf))})
vals=[x+y for x,y in zip(actions['M'],actions['N'])];rows.append({'map':'M+N','branch_images':[list(map(str,V))for V in vals],'kills_all_geometric_2torsion':all(v==O for v in vals),'nonzero_branch_images':sum(v!=O for v in vals)})
out={'schema':'Theory405HermitianActualTwoTorsion-v1','status':'PASS','receiver':'H/F729, G56 quotient C7:y²=x7−1 with original x=−(X/Z)^4, H98 quotient elliptic E:y²=x³−x; same literal M,N','field_modulus':str(K.modulus()),'source_branch_coordinates_original_C7':list(map(str,[-a for a in branches])), 'auxiliary_branch_a_equals_minus_original_x':list(map(str,branches)),'source_2torsion_basis':'Seven original classes [(-a,0)-infinity] with their one sum relation, generating all dimension6 geometric J(C7)[2].','pullback_multiplicities':{'finite_branch':14,'infinity':2},'formula':'q_M,* p^*[(-a,0)-infty]=14 sum_{x^4=a} q(M[x:0:1])-2 sum_{x^28=-1}q(M[x:1:0]) in E','rows':rows,'factorization_rule':'Kills geometric2torsion iff kills etale group scheme in char3; quotient universal property then gives unique actual map alpha/2 with alpha=(alpha/2)compose[2]. Frobenius729 descent follows uniqueness.','automatic_promotions':0,'seconds':time.time()-start}
(P/'Hermitian-torsion-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual2torsion',[(r['map'],r['kills_all_geometric_2torsion'])for r in rows],flush=True)
