"""Original three-periodic cubical fine operators in all16 local systems."""
from sage.all import matrix,ZZ
from itertools import combinations,product
from collections import defaultdict
from pathlib import Path
import json,gzip
D=Path(__file__).parent
V=list(product(range(3),repeat=4));cells=[[ (v,I)for I in combinations(range(4),k)for v in V]for k in range(4)];ix=[{a:j for j,a in enumerate(row)}for row in cells]
def sg(c,n):return c**(n%2)
def boundary(c):
 out=[None]
 for k in range(1,4):
  M=matrix.zero(ZZ,len(cells[k-1]),len(cells[k]),sparse=True)
  for j,(v,I)in enumerate(cells[k]):
   for p,a in enumerate(I):
    J=I[:p]+I[p+1:];w=list(v);w[a]=(w[a]+1)%3
    M[ix[k-1][(tuple(w),J)],j]+=(-1)**p*(c[a]if v[a]==2 else 1);M[ix[k-1][(v,J)],j]-=(-1)**p
  out.append(M)
 assert out[1]*out[2]==0 and out[2]*out[3]==0
 return out
def power(c,m):
 out=[]
 for k,cc in enumerate(cells):
  M=matrix.zero(ZZ,len(cc),len(cc),sparse=True)
  for j,(v,I)in enumerate(cc):
   opts=[]
   for a in range(4):
    start=m*v[a]
    if a not in I:opts.append([(start%3,sg(c[a],start//3))]);continue
    walk=range(start,start+m)if m>=0 else range(start-1,start+m-1,-1)
    opts.append([(q%3,(1 if m>0 else -1)*sg(c[a],q//3))for q in walk])
   for t in product(*opts):
    w=tuple(q for q,z in t);z=1
    for q,a in t:z*=a
    M[ix[k][(w,I)],j]+=z
  out.append(M)
 return out
def enc(M):return {'shape':list(M.dimensions()),'entries':[[int(i),int(j),int(a)]for(i,j),a in sorted(M.dict().items())]}
rows=[];checks=0
for c in product([-1,1],repeat=4):
 B=boundary(c);powers=[]
 for m in[-3,-2,2,3]:
  cp=tuple(sg(x,m)for x in c);src=boundary(cp);P=power(c,m)
  for k in range(1,4):assert B[k]*P[k]==P[k-1]*src[k];checks+=1
  powers.append({'m':m,'source_character':cp,'target_character':c,'P':list(map(enc,P))})
 rows.append({'character':c,'boundary':list(map(enc,B[1:])),'powers':powers,'rational_homology':[1,4,6,84]if all(x==1 for x in c)else[0,0,0,81],'integral_lower_homology':{'H0':'Z','H1':'Z^4','H2':'Z^6'}if all(x==1 for x in c)else{'H0':'Z/2','H1':'(Z/2)^3','H2':'(Z/2)^3'}})
# Coefficient guard for proposed diagonal chi -> chi tensor chi: equivariance fails.
c=(-1,1,1,1);assert c[0]!=c[0]*c[0]
out={'schema':'Theory400OriginalFineCharacters-v1','original_cell_counts':list(map(len,cells)),'all16characters':rows,'chain_identities':checks,'local_coefficient_diagonal_guard':'The canonical geometric diagonal takes chi into pr1*chi (or a specified factorization chi=alpha*beta). A map chi->chi tensor chi is not equivariant for nontrivial chi. Cups instead pair alpha and beta into alpha*beta; K,L retain this variance.','integral_homology_proof':'The onecircle local system contracts the3edge subdivision to Z--(chi-1)-->Z. Tensoring4copies gives the integral Koszul complex on chi_i-1. If some chi=-1, unimodular integer row operations reduce the vector to(2,0,0,0); lower homology is (Z/2)^binomial(3,k), k0,1,2. Deleting the81 fourcells leaves H3 a free subgroup of C3 of rank81. The trivial case has H3rank84.','geometric_guard':'These are actual original fine3periodic cubical operators. They do not give the missing historical recorder words or a common cellular diagonal on all relative168/166attachments.','automatic_promotions':0}
(D/'original-fine-all16-characters-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,sort_keys=True)+'\n').encode(),mtime=0));print('fine16characters',checks,'hostile chi-diagonal rejected')
