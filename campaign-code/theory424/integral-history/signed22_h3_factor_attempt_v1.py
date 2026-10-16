"""New actual lower signed22 differential and integral H3, source weak-contraction adapter."""
from sage.all import *
from pathlib import Path
from functools import lru_cache
import json,gzip
D=Path(__file__).parent
src=Path('campaign-code/theory411/integral-history/signed_third_repair_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('\nrows=[]')],ns)
mons,pmul=[ns[k]for k in ['mons','pmul']];base=ns['ns']['ns'];basis=base['basis'];mul=base['mul'];rels=base['rels'];wedges=ns['ns']['wedges'];z,u=ns['ns']['z'],ns['ns']['u'];z7=ns['z7']
@lru_cache(None)
def highbasis(d):
 mm,bs=mons(d),mons(d-2);mi={m:i for i,m in enumerate(mm)};bi={m:i for i,m in enumerate(bs)}
 cols=[mul({m:1},r)for r in rels for m in bs]
 A=matrix(ZZ,len(mm),len(cols),{(mi[m],j):v for j,c in enumerate(cols)for m,v in c.items()if v},sparse=True);piv=[]
 for row,m in enumerate(mm):
  k=next(i for i in range(3)if m[i]>=2);a=list(m);a[k]-=2;idx=(2+k)*len(bs)+bi[tuple(a)];assert abs(A[row,idx])==1 and len(A.column(idx).nonzero_positions())==1;piv.append(idx)
 rest=[i for i in range(A.ncols())if i not in set(piv)];K=matrix(ZZ,A.ncols(),len(rest),sparse=True)
 for j,col in enumerate(rest):
  K[col,j]=1
  for row,p in enumerate(piv):
   if A[row,col]:K[p,j]=-A[row,col]/A[row,p]
 assert A*K==0;return A,K,rest

def pbw(v,old_degree,m):
 src,dst=mons(old_degree),mons(old_degree+sum(m));di={x:i for i,x in enumerate(dst)};out=vector(ZZ,len(dst))
 for i,a in enumerate(v):
  if a:e,sg=pmul(m,src[i]);out[di[e]]+=sg*a
 return out

def translate(v,k,start,m,extra):
 lo=basis(start-k)[1];nk=lo.ncols();hi,rest=highbasis(start+sum(m)-k)[1:];nold=len(mons(start-k-2));pieces=[]
 for j,I in enumerate(wedges[k]):
  ambient=lo*vector(ZZ,v[j*nk:(j+1)*nk]);sg=(-1)**(sum(m[i]*m[j]for i in range(3)for j in range(i+1,3))+sum(m[l]*(k-int(l in I))for l in range(3)))
  vv=sg*vector(ZZ,sum((pbw(ambient[r*nold:(r+1)*nold],start-k-2,tuple(reversed(m))).list()for r in range(5)),[]));cc=vector(ZZ,[vv[i]for i in rest]);assert hi*cc==vv;pieces.extend(cc)
 pos=len(wedges[k])*nk
 for deg in extra:
  le=len(mons(start-deg));pieces.extend(pbw(v[pos:pos+le],start-deg,m));pos+=le
 assert pos==len(v);return vector(ZZ,pieces)
# ActualoldKoszul d3 with changed canonical high bases.
k19=highbasis(19)[1];k20=highbasis(20)[1];rest20=highbasis(20)[2]
LL=[]
for m in [(1,0,0),(0,1,0),(0,0,1)]:
 cols=[]
 for v in k19.columns():
  n=len(mons(17));vv=vector(ZZ,sum((pbw(v[r*n:(r+1)*n],17,m).list()for r in range(5)),[]));c=vector(ZZ,[vv[i]for i in rest20]);assert k20*c==vv;cols.append(c)
 LL.append(matrix(ZZ,cols).T)
d3old=block_matrix([[LL[0]],[LL[1]],[LL[2]]])
U=matrix(ZZ,[translate(u,2,6,m,[])for m in mons(16)]).T
Z=matrix(ZZ,[translate(v,2,7,m,[6])for v in z7 for m in mons(15)]).T
d3=block_matrix([[d3old,U],[matrix.zero(ZZ,len(mons(16)),d3old.ncols()),-2*identity_matrix(ZZ,len(mons(16)))] ]).augment(Z)
def unpack(a):return matrix(ZZ,*a['shape'],{(i,j):v for i,j,v in a['entries']})
p=json.load(gzip.open('campaign-code/theory423/integral-history/signed22-lower-matrices-v1.json.gz','rt'));d4=unpack(p['d4']);assert d3*d4==0
print('actuald3',d3.dimensions(),'chain-squarePASS',flush=True)
# Source's invertible-edge cancellation over Z: no field theorem imported.
s=Path('campaign-code/theory420/integral-history/signed_morse21_v1.py').read_text();loc={};exec(s[s.index('def split(A):'):s.index('S,U,V,piv6=')],globals(),loc);split=loc['split']
S,U,V,pivs=split(d4);rk4=len(pivs);print('unitpivots',rk4,flush=True)
initial=rk4;trace=[]
while rk4<min(S.dimensions()) and S[rk4:,rk4:]!=0:
 k=rk4;unit=next(((i,j)for(i,j),a in S.dict().items()if i>=k and j>=k and abs(a)==1),None)
 if unit is None:
  col=next((j for j in range(k,S.ncols())if gcd(S[k:,j].list())==1),None)
  assert col is not None,'nonprimitive remainder requires Smith';inds=[i for i in range(k,S.nrows())if S[i,col]];pivot=inds[0]
  for i in inds[1:]:
   a,b=S[pivot,col],S[i,col];g,s,t=xgcd(a,b);rp,rq=S.row(pivot),S.row(i);up,uq=U.row(pivot),U.row(i)
   S.set_row(pivot,s*rp+t*rq);S.set_row(i,(-b//g)*rp+(a//g)*rq);U.set_row(pivot,s*up+t*uq);U.set_row(i,(-b//g)*up+(a//g)*uq);trace.append([int(x)for x in [pivot,i,col,a,b,g,s,t]])
   if g==1:break
  unit=pivot,col
 i,j=unit;S.swap_rows(k,i);U.swap_rows(k,i);S.swap_columns(k,j);V.swap_columns(k,j)
 if S[k,k]==-1:S.rescale_row(k,-1);U.rescale_row(k,-1)
 for i in S.column(k).nonzero_positions():
  if i!=k:a=S[i,k];S.add_multiple_of_row(i,k,-a);U.add_multiple_of_row(i,k,-a)
 for j in S.row(k).nonzero_positions():
  if j!=k:a=S[k,j];S.add_multiple_of_column(j,k,-a);V.add_multiple_of_column(j,k,-a)
 rk4+=1
print('cancellation complete',rk4,flush=True)
Vr=V[:,:rk4];C=U[:rk4,:];B=d4*Vr
assert C*B==identity_matrix(ZZ,rk4) and B*(C*d4)==d4 and d3*B==0
print('integral split verified, finitefield rank next',flush=True)
rk3=d3.change_ring(GF(32003)).rank();assert rk3==d3.ncols()-rk4
x=vector(ZZ,[i%19-9 for i in range(d4.ncols())]);cy=d4*x;assert d3*cy==0 and d4*(Vr*(C*cy))==cy
bad=matrix(d3);n=len(mons(16));bad[-n:,:d3old.ncols()+n]*=-1
assert bad*d4!=0
enc=base['enc'];(D/'signed22-h3-matrices-v1.json.gz').write_bytes(gzip.compress(json.dumps(dict(d3=enc(d3),image_basis=enc(B),image_coordinate_retraction=enc(C),filler_factor=enc(Vr)),default=int).encode(),mtime=0))
out=dict(schema='Theory424ActualSigned22H3-v1',status='PASS',d3_shape=list(d3.dimensions()),d3_rank=int(rk3),d4_rank=rk4,integral_H3={'free_rank':0,'torsion':[]},unit_cancellations=rk4,initial_unit_cancellations=initial,Bezout_moves=trace,changed_cycle_filled=True,wrong_Moore_sign_rejected=True,all_original_moore_attachments_preserved=True,proof='Integral cancellation gives B=d4Vr, CB=I, BCd4=d4 and d3B=0. TheimageB isprimitive; finitefieldrank32003 supplies the matching rationalrank lowerbound. Thus kerZ(d3)=imZ(B)=imZ(d4), withfillerVr Cx.',remaining='H1/H2 in strand22, uniform signed-module contraction, actual original geometric attaching and cup comparison remain.',automatic_promotions=0)
(D/'signed22-h3-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASSintegralH3',rk3,rk4,flush=True)
