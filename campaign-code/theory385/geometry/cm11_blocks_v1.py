"""Actual integral divisor blocks; sparse unimodular elimination certificate."""
from sage.all import *
from itertools import combinations,combinations_with_replacement,product
from pathlib import Path
import json,gzip,time,hashlib,sys
P=Path(__file__).parent

def dump(name,x):
 b=json.dumps(x,separators=(',',':'),default=int).encode();(P/name).write_bytes(gzip.compress(b,mtime=0)if name.endswith('.gz')else b)
def combine(a,b,s,t):return {j:v for j in a.keys()|b.keys()if(v:=s*a.get(j,0)+t*b.get(j,0))}
def reduce(rows,max_seconds=900):
 R=[r.copy()for r in rows];cert=[];start=time.time();pending=[]
 while any(R):
  if time.time()-start>max_seconds or any(abs(v).bit_length()>2048 for r in R for v in r.values()):return cert,R,False
  choices=[]
  for i,r in sorted(enumerate(R),key=lambda x:len(x[1])):
   j=min((j for j,v in r.items()if abs(v)==1),default=None)
   if j is not None:choices=[(len(r),i,j)];break
  if choices:_,i,j=choices[0]
  else:
   _,_,i,j=min((abs(v),len(r),i,j)for i,r in enumerate(R)for j,v in r.items())
   while True:
    if time.time()-start>max_seconds or any(abs(v).bit_length()>2048 for r in R for v in r.values()):return cert,R,False
    for k,r in enumerate(R):
     if k==i or j not in r:continue
     a,b=R[i][j],r[j];g,s,t=map(int,xgcd(a,b));old=R[i].copy();other=r.copy();R[i]=combine(old,other,s,t);R[k]=combine(old,other,-b//g,a//g);pending.append(['r',i,k,s,t,-b//g,a//g])
    for l in list(R[i]):
     if l==j:continue
     a,b=R[i][j],R[i][l];g,s,t=map(int,xgcd(a,b))
     for r in R:
      u,v=r.get(j,0),r.get(l,0);w=s*u+t*v;z=(-b//g)*u+(a//g)*v
      if w:r[j]=w
      else:r.pop(j,None)
      if z:r[l]=z
      else:r.pop(l,None)
     pending.append(['c',j,l,s,t,-b//g,a//g])
    d=R[i][j]
    if abs(d)==1:break
    bad=next(((k,l)for k,r in enumerate(R)for l,v in r.items()if v%d),None)
    if bad is None:break
    k,l=bad;R[i]=combine(R[i],R[k],1,1);pending.append(['a',i,k])
  row=R[i].copy();d=row[j];ops=[]
  assert all(v%d==0 for v in row.values())
  for k,r in enumerate(R):
   if k==i or j not in r:continue
   assert r[j]%d==0
   q=r[j]//d;R[k]=combine(r,row,1,-q);ops.append([k,q])
  cert.append(dict(row=i,column=j,pivot=d,preceding=pending,row_eliminations=ops,pivot_row=sorted(row.items())));pending=[];R[i]={}
  if len(cert)%25==0:print('pivots',len(cert),'maxbits',max((abs(v).bit_length()for r in R for v in r.values()),default=0),flush=True)
 return cert,R,True

def wedge(F,G):
 out={}
 for I,a in F.items():
  for J,b in G.items():
   if set(I)&set(J):continue
   T=tuple(sorted(I+J));out[T]=out.get(T,0)+(-1)**sum(i>j for i in I for j in J)*a*b
 return {k:v for k,v in out.items()if v}
K=CyclotomicField(11);z=K.gen();alpha=(z-z**-1)/11;J=matrix(ZZ,10,lambda i,j:(alpha*z**(i-j)).trace());B=J.inverse().change_ring(ZZ)
def mult(q):return matrix(ZZ,[list(q*z**j)+[0]*(10-len(list(q*z**j)))for j in range(10)]).transpose()
D=[B]+[mult(1+z**i)*B*mult(1+z**i).transpose()-2*B for i in range(1,5)]
def form(M,off):return {(off+i,off+j):int(M[i,j])for i,j in combinations(range(10),2)if M[i,j]}
def cross(a,b,k):
 Q=B*mult(z**k).transpose();return{(10*a+i,10*b+j):int(Q[i,j])for i in range(10)for j in range(10)if Q[i,j]}

def run(kind):
 start=time.time();L=[form(M,0)for M in D]
 if kind=='A2-33':
  R=[form(M,10)for M in D];Q=[cross(0,1,k)for k in range(10)]
  cols=[wedge(wedge(l,r),q)for l in L for r in R for q in Q]+[wedge(wedge(Q[i],Q[j]),Q[k])for i,j,k in combinations_with_replacement(range(10),3)]
  labels=[I+tuple(10+j for j in J)for I in combinations(range(10),3)for J in combinations(range(10),3)];degrees=(3,3)
 else:
  R=[form(M,10)for M in D];S=[form(M,20)for M in D]
  P12=[cross(0,1,k)for k in range(10)];P13=[cross(0,2,k)for k in range(10)];P23=[cross(1,2,k)for k in range(10)]
  cols=[wedge(wedge(a,b),c)for a in L for b in R for c in S]
  for ds,qs in [(L,P23),(R,P13),(S,P12)]:cols += [wedge(wedge(q,r),d)for q,r in combinations_with_replacement(qs,2)for d in ds]
  cols += [wedge(wedge(a,b),c)for a in P12 for b in P13 for c in P23]
  labels=[I+tuple(10+j for j in J)+tuple(20+k for k in K)for I in combinations(range(10),2)for J in combinations(range(10),2)for K in combinations(range(10),2)];degrees=(2,2,2)
 loc={I:i for i,I in enumerate(labels)};rows=[{}for _ in labels]
 for j,c in enumerate(cols):
  for I,v in c.items():rows[loc[I]][j]=v
 print(kind,len(rows),len(cols),flush=True)
 dump(kind+'-matrix-v1.json.gz',dict(rows=[sorted(r.items())for r in rows],shape=[len(rows),len(cols)],labels=labels))
 if len(sys.argv)>2 and sys.argv[2]=='build-only':return
 cert,res,finished=reduce(rows);diag=[abs(c['pivot'])for c in cert];assert all(b%a==0 for a,b in zip(diag,diag[1:]))
 weights=[[tuple(int(i in c)-int(9-i in c)for i in range(5))for c in combinations(range(10),d)]for d in degrees]
 dim=sum(all(sum(v[j]for v in x)==0 for j in range(5))for x in product(*weights))
 dump(kind+'-certificate-v1.json.gz',dict(certificate=cert,residual_rows=[sorted(r.items())for r in res],finished=finished))
 out=dict(schema='Theory385CM11IntegerBlock-v1',block=kind,shape=[len(rows),len(cols)],coefficient_ring='Z',smith=diag,finished=finished,rank=len(diag)if finished else None,Frobenius_weight_kernel_dimension=dim,saturated=finished and all(d==1 for d in diag),whole_weight_kernel=finished and len(diag)==dim and all(d==1 for d in diag),elapsed_seconds=time.time()-start,actual_divisor_products=True,automatic_promotions=0)
 dump(kind+'-result-v1.json',out);print(out,flush=True)
if __name__=='__main__':run(sys.argv[1])
