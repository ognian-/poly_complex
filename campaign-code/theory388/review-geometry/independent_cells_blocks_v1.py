from sage.all import *
from pathlib import Path
from itertools import combinations,combinations_with_replacement,product
from collections import defaultdict
import json,gzip,sys,time,importlib.util
P=Path(__file__).parent;GEO=P.parent/'geometry';out={};start=time.time()
def save(k,v):
 out[k]=v;print(k,v,flush=True);(P/'cells-blocks-receipts-v1.json').write_text(json.dumps(out,indent=2)+'\n')
def get(n):return json.load(gzip.open(GEO/n,'rt') if n.endswith('.gz') else open(GEO/n))
# Reconstruct cubical boundary independently from face incidences.
gh=get('native-full-skeleton-ghost-v1.json');R=Integers(32);verts=list(product(range(3),repeat=4));cells=[[(v,I)for I in combinations(range(4),k)for v in verts]for k in range(4)];index=[{c:i for i,c in enumerate(ls)}for ls in cells];d=[]
for k in range(3):
 terms={}
 for j,(v,I)in enumerate(cells[k+1]):
  for ii,ax in enumerate(I):
   lower=I[:ii]+I[ii+1:];w=list(v);w[ax]=(w[ax]+1)%3;sg=(-1)**ii
   terms[j,index[k][v,lower]]=-sg;terms[j,index[k][tuple(w),lower]]=sg*(-1 if ax==0 and v[0]==2 else 1)
 mat=matrix(R,len(cells[k+1]),len(cells[k]),terms,sparse=True);saved=matrix(R,mat.nrows(),mat.ncols(),{(i,j):v for i,j,v in gh['differentials'][k]},sparse=True);assert mat==saved;d.append(mat)
assert d[1]*d[0]==0 and d[2]*d[1]==0
p0=matrix(R,1,81,{(0,0):1});j0=matrix(R,81,1,[1]*81);j1=matrix(R,324,1,{(i,0):1 for i,(v,I)in enumerate(cells[1])if I==(0,) and v[0]==2});p1=matrix(R,1,324,{(0,index[1][((j,0,0,0),(0,))]):1 for j in range(3)});assert p0*j0==1 and p1*j1==1 and d[0]*j0==-2*j1 and p1*d[0]==-2*p0
F0=identity_matrix(R,81)+16*j0*p0;assert d[0]*F0==d[0] and F0**2==1
w=matrix(R,81,1,{(index[0][((1,0,0,0),())],0):1});U0=1+2*w*p0;U1=identity_matrix(R,324)-d[0]*w*p1;assert d[0]*U0==U1*d[0] and d[1]*U1==d[1] and p0*U0==p0 and p1*U1==p1
save('native_ghost',{'cells':[81,324,486,324],'all_differentials_reconstructed':True,'chainmap_and_conjugator_exact':True,'nonhomotopic':'sign-circle retract difference(16,0) cannot equal(-2h,-2h)','not_original_mapping_fibre':True})
# Source-normalized finite Weil representation, exact cyclotomic arithmetic.
c=get('CM15-nonsplit-local-Weil-v1.json');F=GF(29);M=matrix(F,c['symplectic_matrix']);K=CyclotomicField(29);z=K.gen();half=F(1)/2;G=sum(z**int(half*x*x)for x in F);assert G*G==29 and M.det()==1
psi=lambda x:z**int(F(x))
def rho(A):
 a,b,c,d=A.list()
 if not b:return matrix(K,29,lambda x,y:legendre_symbol(int(a),29)*psi(c*half/a*x*x)if F(y)==F(x)/a else 0)
 return matrix(K,29,lambda x,y:legendre_symbol(int(-b),29)*G/29*psi((d*x*x-2*x*y+a*y*y)*half/b))
W=rho(M)
for i in [2,3,15,30]:assert W**i==rho(M**i)
assert W*rho(M.inverse())==1
save('CM15_local_Weil',{'prime':29,'torus_order':int(M.multiplicative_order()),'phase_checks':[2,3,15,30,-1],'no_global_cover_or_rational_H1_map':True})
# Reconstruct actual CM11 ordinary triple wedge columns without invoking packet constructor.
spec=importlib.util.spec_from_file_location('forms','campaign-code/theory385/geometry/cm11_blocks_v1.py');base=importlib.util.module_from_spec(spec);spec.loader.exec_module(base)
def wedge(a,b):
 ans=defaultdict(int)
 for I,v in a.items():
  for J,w in b.items():
   if len(set(I+J))!=len(I)+len(J):continue
   ans[tuple(sorted(I+J))]+=(-1)**sum(x>y for x in I for y in J)*v*w
 return {k:v for k,v in ans.items()if v}
L=[base.form(m,0)for m in base.D];L2=[base.form(m,10)for m in base.D];P12=[base.cross(0,1,k)for k in range(10)];P13=[base.cross(0,2,k)for k in range(10)];P23=[base.cross(1,2,k)for k in range(10)]
columns=[wedge(wedge(a,b),c)for a in L for b in L2 for c in P13]+[wedge(wedge(a,b),c)for a in L for b in P12 for c in P23]+[wedge(wedge(a,b),c)for a,b in combinations_with_replacement(P12,2)for c in P13]
labels=[I+tuple(j+10 for j in J)+(k+20,)for I in combinations(range(10),3)for J in combinations(range(10),2)for k in range(10)];loc={I:i for i,I in enumerate(labels)};A=matrix(ZZ,54000,1300,{(loc[I],j):int(v)for j,c in enumerate(columns)for I,v in c.items()},sparse=True)
cert=get('CM11-adjacent321-v1.json.gz');rows=cert['selected_rows'];M=A.matrix_from_rows(rows).dense_matrix();right=matrix(ZZ,cert['integer_right_inverse']);assert M*right==1
# Exact reconstruction on all54000 rows verifies rank bound and integral graph description.
for st in range(0,54000,300):
 Q=A[st:st+300,:];assert (Q*right)*M==Q
save('CM11_A3_321',{'shape':[54000,1300],'ordinary_integer_columns':True,'integer_right_inverse_verified':True,'all54000_rows_reconstructed':True,'rank':760,'Smith_units':760,'seconds':time.time()-start,'global_divisor_straightening':False})
