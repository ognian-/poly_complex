"""Integral cohomology of actual cyclic six-branch cover using an oriented star."""
from sage.all import matrix,ZZ,QQ
from pathlib import Path
import json
P=Path(__file__).parent

def cover(n):
 # Edges (j,k): sheet-center k -> ramified branch j, j=0..5 in cyclic order.
 E=[(j,k)for j in range(6)for k in range(n)];N=len(E);at={e:i for i,e in enumerate(E)}
 # Halfedge0 is at center; halfedge1 is at branch. Complex orientation gives
 # center rotation j->j+1 and positive branch monodromy k->k+1.
 def rotate(h):
  j,k,end=h;return((j+1)%6,k,0)if end==0 else(j,(k+1)%n,1)
 def face_next(h):return rotate((h[0],h[1],1-h[2]))
 unseen={(j,k,end)for j,k in E for end in(0,1)};faces=[]
 while unseen:
  h=min(unseen);f=[];a=h
  while True:
   unseen.remove(a);f.append((at[a[:2]],1 if a[2]==0 else-1));a=face_next(a)
   if a==h:break
  faces.append(f)
 assert len(faces)==n
 B1=matrix(ZZ,n+6,N)
 for i,(j,k)in enumerate(E):B1[k,i]=-1;B1[n+j,i]=1
 B2=matrix(ZZ,N,len(faces))
 for j,f in enumerate(faces):
  for e,sg in f:B2[e,j]+=sg
 assert B1*B2==0
 K=B2.transpose().right_kernel_matrix();R=K.transpose().solve_right(B1.transpose()).transpose();R=matrix(ZZ,R)
 D,U,V=R.smith_form();rk=R.rank();assert all(abs(D[i,i])==1 for i in range(rk));H=V.inverse()[rk:,:]*K;H=matrix(ZZ,H);dim=H.nrows()
 def pairing(a,b):
  ans=0
  for f in faces:
   av=[sg*a[e]for e,sg in f];bv=[sg*b[e]for e,sg in f]
   ans+=sum(av[i]*bv[j]-bv[i]*av[j]for j in range(len(f))for i in range(j))
  assert ans%2==0;return ans//2
 J=matrix(ZZ,dim,dim,lambda i,j:pairing(H[i],H[j]));assert J.transpose()==-J and abs(J.det())==1
 # Pullback deck sends cochain(j,k) to cochain(j,k+1).
 HT=matrix(ZZ,dim,N,lambda i,e:H[i,at[(E[e][0],(E[e][1]+1)%n)]])
 full=matrix(ZZ,list(B1.rows())+list(H.rows()));action=[]
 for x in HT.rows():
  coeff=full.transpose().solve_right(x);action.append(list(coeff[-dim:]))
 T=matrix(ZZ,action);assert T**n==1 and T*J*T.transpose()==J
 return dict(cover_degree=n,branch_count=6,genus=dim//2,vertices=n+6,edges=N,faces=faces,boundary1=[list(r)for r in B1.rows()],boundary2=[list(r)for r in B2.rows()],integral_H1_cochains=[list(r)for r in H.rows()],cup_matrix=[list(r)for r in J.rows()],deck_pullback=[list(r)for r in T.rows()],cup_determinant=int(J.det()),deck_characteristic_polynomial=str(T.charpoly()),geometric_chart='Oriented branch star with branches in counterclockwise order; positive deck monodromy around each branch.',actual_curve='u^6=t(t-1)(t-2)(t-3)(t-4)'if n==6 else'v^2=1-w^6',graph_pullback_to_K3_identified=False,automatic_promotions=0)
if __name__=='__main__':
 out=dict(schema='Theory385ActualCyclicCurveMarking-v1',curves=[cover(6),cover(2)],exceptional_curves_retained=12,actual_K3_integral_pullback_not_supplied=True,automatic_promotions=0);(P/'k3-actual-curve-marking-v1.json').write_text(json.dumps(out,indent=2,default=int));print('PASS',[(x['genus'],x['cup_determinant'])for x in out['curves']])
