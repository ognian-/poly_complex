"""Actual d4 built by direct ambient PBW multiplication, preserving saved low bases."""
from sage.all import *
from pathlib import Path
from functools import lru_cache
import json,gzip,time
D=Path(__file__).parent
source=Path('campaign-code/theory411/integral-history/signed_third_repair_v1.py').read_text();ns={'__file__':__file__};exec(source[:source.index('\nrows=[]')],ns)
mons,pmul,multiply,act2=[ns[k]for k in ['mons','pmul','multiply','act2']]
base=ns['ns']['ns'];basis=base['basis'];mul=base['mul'];rels=base['rels']
def highbasis(d):
 mm,bs=mons(d),mons(d-2);mi={m:i for i,m in enumerate(mm)};bi={m:i for i,m in enumerate(bs)}
 cols=[mul({m:1},r)for r in rels for m in bs]
 A=matrix(ZZ,len(mm),len(cols),{(mi[m],j):v for j,c in enumerate(cols)for m,v in c.items()if v},sparse=True)
 piv=[]
 for row,m in enumerate(mm):
  k=next(i for i in range(3)if m[i]>=2);a=list(m);a[k]-=2;idx=(2+k)*len(bs)+bi[tuple(a)];assert abs(A[row,idx])==1 and len(A.column(idx).nonzero_positions())==1;piv.append(idx)
 rest=[i for i in range(A.ncols())if i not in set(piv)];K=matrix(ZZ,A.ncols(),len(rest),sparse=True)
 for j,col in enumerate(rest):
  K[col,j]=1
  for row,p in enumerate(piv):
   if A[row,col]:K[p,j]=-A[row,col]/A[row,p]
 assert A*K==0
 return A,K,rest
A,K,rest=highbasis(19);print('direct basis19',K.dimensions(),flush=True)
def pbw(v,old_degree,m):
 src,dst=mons(old_degree),mons(old_degree+sum(m));di={x:i for i,x in enumerate(dst)};out=vector(ZZ,len(dst))
 for i,a in enumerate(v):
  if a:e,sg=pmul(m,src[i]);out[di[e]]+=sg*a
 return out
# C3 at internald is K_(d-3) + A_(d-6) + (A_(d-7))^3 after second repair.
def translate3(v,start,m,include_second):
 kd=start-3;lo=basis(kd)[1];nk=lo.ncols();ambient=lo*vector(ZZ,v[:nk]);nold=len(mons(kd-2));pieces=[]
 translated=sum((((-1)**sum(m[i]*m[j]for i in range(3)for j in range(i+1,3))*pbw(ambient[r*nold:(r+1)*nold],kd-2,tuple(reversed(m)))).list() for r in range(5)),[])
 big=vector(ZZ,translated);coords=vector(ZZ,[big[i]for i in rest]);assert K*coords==big
 pieces.extend(coords);pos=nk
 for deg in [start-6]+([start-7]*3 if include_second else []):
  l=len(mons(deg));pieces.extend(pbw(v[pos:pos+l],deg,m));pos+=l
 assert pos==len(v)
 return vector(ZZ,pieces)
u7=ns['u7'];z8=ns['z8'];d=22
u=matrix(ZZ,[translate3(w,7,m,False)for w in u7 for m in mons(d-7)]).T
first=block_matrix([[u],[-2*identity_matrix(ZZ,3*len(mons(d-7)))]])
z=matrix(ZZ,[translate3(w,8,m,True)for w in z8 for m in mons(d-8)]).T
d4=first.augment(z)
def unpack(a):return matrix(ZZ,*a['shape'],{(i,j):v for i,j,v in a['entries']})
upr=json.load(gzip.open('campaign-code/theory422/integral-history/signed22-upper-matrices-v1.json.gz','rt'));d5,d6=[unpack(upr[k])for k in ['d5','d6']]
assert d4*d5==0 and d5*d6==0
# Compare direct PBW translation against original iterated signed module action at low changed degrees.
low=[]
for w in z8:
 for m in mons(2):
  v=multiply(w,3,8,m,act2);start=8;kd=5;lo=basis(kd)[1];nk=lo.ncols();hi=basis(7)[1];ambient=lo*vector(ZZ,w[:nk]);oldn=len(mons(3));direct=vector(ZZ,sum((((-1)**sum(m[i]*m[j]for i in range(3)for j in range(i+1,3))*pbw(ambient[r*oldn:(r+1)*oldn],3,tuple(reversed(m)))).list()for r in range(5)),[]));assert hi*vector(ZZ,v[:hi.ncols()])==direct;low.append(True)
print('constructed actual d4',d4.dimensions(),'chain square and18 signed action checks',flush=True)
# Rank equality overQ plus the already integral split im(d5) proves integral H4=0.
# im d5 is primitive because retained h4 is a left splitting modulo ker d5.
rk=d4.rank();assert rk==d4.ncols()-d5.rank()
ht=json.load(gzip.open('campaign-code/theory422/integral-history/signed22-homotopies-v1.json.gz','rt'));h4=unpack(ht['h4']);h5=unpack(ht['h5']);P=identity_matrix(ZZ,d4.ncols())-d5*h4
assert P*P==P and d4*P==d4 and d5*h4*d5==d5
assert P.rank()==rk
# For any integral d4cycle x, Px is in ker d4∩imP; rational injectivity onimP forcesPx0; x=d5h4x.
x=vector(ZZ,[i%13-6 for i in range(d5.ncols())]);cycle=d5*x;assert d4*cycle==0 and d5*h4*cycle==cycle
wrong=matrix(first);wrong[-3*len(mons(d-7)):,:]*=-1
bad=wrong.augment(z)*d5;assert bad!=0
enc=base['enc']
(D/'signed22-lower-matrices-v1.json.gz').write_bytes(gzip.compress(json.dumps({'d4':enc(d4),'kernel_projector':enc(d5*h4),'complement_projector':enc(P),'basis19':enc(K),'basis19_coordinate_rows':rest},default=int).encode(),mtime=0))
out=dict(schema='Theory423ActualSigned22Lower-v1',status='PASS-EXACT-INTEGRAL-H4',automatic_promotions=0,root_adjudicated=False,d4_shape=list(d4.dimensions()),d4_rank=int(rk),d5_rank=int(d5.rank()),H4={'free_rank':0,'torsion':[]},method='Direct ambient signedPBW multiplication preserving canonical lowdegree Moore attachment coordinates; one explicitprimitive19basis replaces iteratedbasis construction.',chain_square_zero=True,low_degree_direct_iterated_checks=len(low),changed_cycle_filled=True,wrong_attachment_sign_rejected=True,homotopy='For integral x with d4x0, P=(I-d5h4), P²P,Pd5=0,rankP=rankd4 andd4P=d4 implyPx0; hencex=d5h4x.',remaining='Uniform module-level contraction/minimality, lower H1/H2/H3 innewstrands and actual originalgeometric cellular/cup comparisons remain; no arbitrary-strand acyclicity.')
(D/'signed22-lower-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS signed22 H4zero rankd4',rk,flush=True)
