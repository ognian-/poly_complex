from pathlib import Path
from itertools import product
from collections import deque,defaultdict
from sage.all import matrix,vector,ZZ,QQ
import json
D=Path(__file__).parent
I=(1,0,0,1);Si=(0,-1,1,0);Ui=(0,-1,1,1)
def mul(a,b,p=0):
 w=(a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]);return tuple(x%p for x in w)if p else w
def inv(a):return(a[3],-a[1],-a[2],a[0])
def group(p):return [g for g in product(range(p),repeat=4)if(g[0]*g[3]-g[1]*g[2])%p==1]
G5,G2=group(5),group(2);B2=[g for g in G2 if g[2]==0];cent=[I,(-1,0,0,-1)]
def canon(g5,g2):return min((mul(g5,c,5),mul(h,g2,2))for c in cent for h in B2)
states=sorted({canon(a,b)for a in G5 for b in G2});lookup={a:i for i,a in enumerate(states)};base=lookup[canon(I,I)]
perms={a:[lookup[canon(mul(g5,Si if a==1 else Ui,5),mul(g2,Si if a==1 else Ui,2))]for g5,g2 in states]for a in[1,2]}
for a in[-1,-2]:perms[a]=[perms[-a].index(i)for i in range(len(states))]
def orbits(perm):
 seen=set();out=[]
 for i in range(len(perm)):
  if i in seen:continue
  o=[];j=i
  while j not in seen:o.append(j);seen.add(j);j=perm[j]
  out.append(sorted(o))
 return sorted(out)
v4,v6=orbits(perms[1]),orbits(perms[2]);d=matrix.zero(ZZ,len(v4)+len(v6),len(states));l4={e:i for i,o in enumerate(v4)for e in o};l6={e:i+len(v4)for i,o in enumerate(v6)for e in o}
for e in range(len(states)):d[l4[e],e]=-1;d[l6[e],e]=1
K=d.right_kernel_matrix();assert K.nrows()==31
# Original Gamma5 graph with the same right-action convention.
ostates=sorted({min(mul(g,c,5)for c in cent)for g in G5});oid={g:i for i,g in enumerate(ostates)};obase=oid[min(mul(I,c,5)for c in cent)];op={a:[oid[min(mul(mul(g,Si if a==1 else Ui,5),c,5)for c in cent)]for g in ostates]for a in[1,2]}
for a in[-1,-2]:op[a]=[op[-a].index(i)for i in range(60)]
ov4,ov6=orbits(op[1]),orbits(op[2]);od=matrix.zero(ZZ,50,60)
for j,o in enumerate(ov4):
 for e in o:od[j,e]=-1
for j,o in enumerate(ov6):
 for e in o:od[j+30,e]=1
OK=od.right_kernel_matrix();assert OK.nrows()==11
words={base:[]};todo=deque([base])
while todo:
 e=todo.popleft()
 for a in[1,2]:
  j=perms[a][e]
  if j not in words:words[j]=words[e]+[a];todo.append(j)
def w_inv(w):return[-a for a in w[::-1]]
def evaluate(w):
 g=I
 for a in w:g=mul(g,(Si if a==1 else Ui if a==2 else inv(Si)if a==-1 else inv(Ui)))
 return g
def cycle(w,perm,start,N):
 c=vector(ZZ,N);e=start
 for a in w:
  j=perm[a][e];sg=-1 if abs(a)==1 else 1;c[e]+=sg;c[j]-=sg;e=j
 assert e==start and all(q%2==0 for q in c);return vector(ZZ,[q//2 for q in c])
def tw(q):return[-1,2]*q if q>=0 else[-2,1]*(-q)
def factor(g):
 w=[]
 while g[2]:
  q=g[0]//g[2];w+=tw(q)+[1];g=mul(inv(Si),mul((1,-q,0,1),g))
 assert g[0]==g[3]and abs(g[0])==1;w+=tw(g[1]*g[0]);return w
cols=[];first=[];second=[];sample=[]
for e in range(180):
 for a in[1,2]:
  j=perms[a][e];w=words[e]+[a]+w_inv(words[j]);z=cycle(w,perms,base,180);assert d*z==0;c=vector(ZZ,K.row_module().coordinate_vector(z));g=evaluate(w);assert g[2]%2==0
  h=(g[0],2*g[1],g[2]//2,g[3]);ww=factor(h);hh=evaluate(ww);assert hh==h or tuple(-x for x in hh)==h
  z1=cycle(w,op,obase,60);z2=cycle(ww,op,obase,60);assert od*z1==od*z2==0
  cols.append(c);first.append(vector(ZZ,OK.row_module().coordinate_vector(z1)));second.append(vector(ZZ,OK.row_module().coordinate_vector(z2)))
  if z and len(sample)<8:sample.append(dict(word=w,matrix=g,conjugated=h,conjugated_word=ww))
C=matrix(ZZ,cols).transpose();A=matrix(ZZ,first).transpose();B=matrix(ZZ,second).transpose();SD,U,V=C.smith_form();assert C.rank()==31 and all(SD[i,i]==1 for i in range(31));section=V[:,:31]*U;assert C*section==1
J1=A*section;J2=B*section;assert J1*C==A and J2*C==B;J=J1.stack(-J2);SJ=J.smith_form()[0];tors=[abs(int(x))for x in SJ.diagonal()if abs(x)>1];rank=J.rank()
enc=lambda M:[list(map(int,r))for r in M.rows()]
out=dict(schema='Theory397ActualSIntegerPrincipalKernelModule-v1',test=4,ring='Z[1/2]',prime=5,graph_of_groups='SL2(Z[1/2])=SL2(Z)*_(Gamma0(2)) D SL2(Z) D^-1 with D=diag(1,2); the edge maps on matrices are g and diag(2,1)gdiag(1/2,1). Both vertex and edge groups reduce surjectively modulo5, so the principal5kernel quotient is one edge.',vertex_kernel='Gamma(5), free rank11',edge_kernel='Gamma(5) intersect Gamma0(2), free rank31',edge_graph_counts=[150,180],edge_boundary=enc(d),edge_kernel_basis=enc(K),first_inclusion=enc(J1),second_inclusion=enc(J2),relation_matrix=enc(J),rank=rank,H1_free=22-rank,H1_torsion=tors,H2_rank=31-rank,Schreier_loops=360,actual_conjugation_samples=sample,proof='All360 actual Schreier words yield integral graphcycles; their31coordinate columns generate the saturated lattice. Both inclusion matrices reproduce every loop, the second after exact integer conjugation and Euclidean word factorization. Mayer-Vietoris of the kernel graph of free groups gives H2=ker(J), H1=coker(J).',remaining='This computes the actual S-integer kernel abelianization as an abelian group and its edge presentation. The SL2(F5) coefficient action and normalized global bar3 transgression remain to be built on this new module.',guard='The old rank11 module belongs to Z, and is not reused for Z[1/2]. This actual graph-of-groups comparison retains the inversion/conjugation and integral lattices.',automatic_promotions=0)
(D/'s-integer-kernel-module-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('Sinteger kernel H1',22-rank,tors,'H2',31-rank,flush=True)
