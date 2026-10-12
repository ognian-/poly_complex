from sage.all import *
from pathlib import Path
from itertools import combinations, combinations_with_replacement, product
import json,gzip,time
P=Path(__file__).parent;G=P.parent/'geometry'
# Reconstruct actual forms independently of producer and reduction engine.
E=CyclotomicField(11);z=E.gen();J=matrix(ZZ,10,lambda a,b:((z-z**-1)*z**(a-b)/11).trace());B=J.inverse().change_ring(ZZ)
def mult(a):return matrix(ZZ,10,lambda i,j:(a*z**j)[i])
Ds=[B]+[mult(1+z**k)*B*mult(1+z**k).transpose()-2*B for k in range(1,5)]
def exterior(a,b):
 c={}
 for I,v in a.items():
  for L,w in b.items():
   if len(set(I+L))!=len(I+L):continue
   key=tuple(sorted(I+L));c[key]=c.get(key,0)+v*w*(-1)**sum(i>j for i in I for j in L)
 return {k:int(v)for k,v in c.items()if v}
def own(M,f):return {(10*f+i,10*f+j):int(M[i,j])for i,j in combinations(range(10),2)if M[i,j]}
def cross(f,h,k):
 M=B*mult(z**k).transpose();return {(10*f+i,10*h+j):int(M[i,j])for i in range(10)for j in range(10)if M[i,j]}
results=[]
for name,degrees in [('A2-42',(4,2)),('A3-211',(2,1,1))]:
 started=time.time();left=[own(d,0)for d in Ds]
 if len(degrees)==2:
  right=[own(d,1)for d in Ds];c01=[cross(0,1,k)for k in range(10)]
  columns=[exterior(exterior(a,b),c)for a,b in combinations_with_replacement(left,2)for c in right]+[exterior(exterior(a,b),c)for a,b in combinations_with_replacement(c01,2)for c in left]
 else:
  columns=[exterior(a,b)for a in left for b in [cross(1,2,k)for k in range(10)]]+[exterior(a,b)for a in [cross(0,1,k)for k in range(10)]for b in [cross(0,2,k)for k in range(10)]]
 labels=[sum((tuple(10*f+i for i in I)for f,I in enumerate(choices)),())for choices in product(*[list(combinations(range(10),d))for d in degrees])];index={x:i for i,x in enumerate(labels)}
 rows=[{}for _ in labels]
 for j,c in enumerate(columns):
  for k,v in c.items():rows[index[k]][j]=v
 frozen=json.load(gzip.open(G/f'{name}-matrix-v1.json.gz'))
 assert frozen['labels']==[list(x)for x in labels]
 assert [dict(x)for x in frozen['rows']]==rows
 cert=json.load(gzip.open(G/f'{name}-certificate-v1.json.gz'));operations=0;usedrows=set();usedcols=set()
 def linear(a,b,s,t):
  c={k:s*a.get(k,0)+t*b.get(k,0)for k in a.keys()|b.keys()};return {k:v for k,v in c.items()if v}
 for p in cert['certificate']:
  for op in p['preceding']:
   typ,i,j,*v=op
   if typ=='a':rows[i]=linear(rows[i],rows[j],1,1)
   else:
    s,t,u,v=v;assert s*v-t*u==1
    if typ=='r':
     a,b=rows[i],rows[j];rows[i],rows[j]=linear(a,b,s,t),linear(a,b,u,v)
    else:
     assert typ=='c'
     for row in rows:
      a,b=row.pop(i,0),row.pop(j,0);x,y=s*a+t*b,u*a+v*b
      if x:row[i]=x
      if y:row[j]=y
   operations+=1
  i,j,d=p['row'],p['column'],p['pivot'];assert abs(d)==1 and i not in usedrows and j not in usedcols
  assert rows[i]==dict(p['pivot_row']) and rows[i][j]==d
  required=[[k,r[j]//d]for k,r in enumerate(rows)if k!=i and j in r];assert required==p['row_eliminations']
  for k,q in required:rows[k]=linear(rows[k],rows[i],1,-q);operations+=1
  assert all(j not in r for k,r in enumerate(rows)if k!=i)
  # Unit column permits integral clearing of pivot row; then delete its direct summand.
  rows[i]={};usedrows.add(i);usedcols.add(j)
 assert not any(rows) and cert['finished'] and all(not r for r in cert['residual_rows'])
 # Independent weight histogram convolution (counts equal positive/negative pairs).
 distribution={(0,)*5:1}
 for d in degrees:
  nd={}
  for I in combinations(range(10),d):
   w=tuple(int(a in I)-int(9-a in I)for a in range(5))
   for a,n in distribution.items():
    key=tuple(u+v for u,v in zip(a,w));nd[key]=nd.get(key,0)+n
  distribution=nd
 dim=distribution.get((0,)*5,0);assert dim==len(usedrows)
 results.append(dict(block=name,shape=frozen['shape'],all_entries_reconstructed=True,unit_smith_rank=len(usedrows),independent_weight_dimension=dim,elementary_operations_replayed=operations,zero_residual=True,elapsed_seconds=time.time()-started));print('PASS',name,dim,flush=True)
(P/'independent-cm11-v1.json').write_text(json.dumps(dict(status='PASS',rows=results,automatic_promotions=0),indent=2)+'\n')
