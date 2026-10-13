from sage.all import *
import json
from pathlib import Path
R=PolynomialRing(QQ,names=('t','u','z'));t,u,z=R.gens()
P=t*z*(t*t-z*z)*(t*t-4*z*z)
ident=[]
for b,d in [(-2,1),(2,3)]:
 # u^2=k*t*z, k^3=-d^2; after eliminating u^6
 ident.append(str((P+d*d*t**3*z**3-t*z*(t*t+b*z*z)**2)))
 assert ident[-1]=='0'
labels=[('L',a,e) for a in [0,1,-1,2,-2,'inf'] for e in [1,-1]]+[('Q',(b,j),e) for b in [-2,2] for j in range(3) for e in [1,-1]]
def pair(A,B):
 if A==B:return -2
 kind,a,e=A;kind2,b,f=B
 if kind==kind2=='L':return 3 if a==b else int(e==f)
 if kind==kind2=='Q':return 6 if a==b else 2
 if kind=='Q':return pair(B,A)
 if a in [0,'inf']:return 1
 bb,j=b;d=1 if bb==-2 else 3
 ratio=-(a*a+bb)/(d*a)
 assert ratio in [-1,1]
 return 2 if e*f==ratio else 0
G=matrix(ZZ,24,24,lambda i,j:pair(labels[i],labels[j]));print('rank',G.rank(), 'smith',G.smith_form()[0].diagonal())
idx=G.pivots();H=G.matrix_from_rows_and_columns(idx,idx);print('independent',idx,'det',H.det(),'signature',H.change_ring(RDF).eigenvalues())
h=vector(ZZ,[1,1]+[0]*8);functional=H*h;primitive=matrix(ZZ,[functional]).right_kernel().basis_matrix();primitive_gram=primitive*H*primitive.transpose();assert primitive.nrows()==9 and primitive_gram.det()!=0
out={'primitive_kernel_basis':[list(r)for r in primitive.rows()],'primitive_gram':[list(r)for r in primitive_gram.rows()],'primitive_determinant':int(primitive_gram.det()),'schema':'Theory399K3SplitDivisorProbe-v1','identity_remainders':ident,'labels':[list(a) for a in labels],'gram':[list(r) for r in G.rows()],'rank':int(G.rank()),'basis_indices':list(idx),'basis_determinant':int(H.det()),'smith_diagonal':list(G.smith_form()[0].diagonal()),'written_local_intersection_proof_required':True,'automatic_promotions':0}
Path('campaign-code/theory399/geometry/k3-split-divisors-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
