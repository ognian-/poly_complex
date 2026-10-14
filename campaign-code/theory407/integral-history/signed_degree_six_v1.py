from sage.all import *
from pathlib import Path
from collections import Counter
from functools import lru_cache
import json,gzip
D=Path(__file__).parent
s=Path('campaign-code/theory389/integral-history/integral_higher_v1.py').read_text();ns={'Counter':Counter};exec(s[s.index('def mons('):s.index('As={}')],ns)
mons,pmul,mul,rels=[ns[k]for k in ['mons','pmul','mul','rels']];units=mons(1)
@lru_cache(None)
def basis(d):
 if d<2:return matrix.zero(ZZ,len(mons(max(d,0))),0),matrix.zero(ZZ,0,0)
 mm,bs=mons(d),mons(d-2);cols=[mul({m:1},r)for r in rels for m in bs];A=matrix(ZZ,[[p.get(m,0)for p in cols]for m in mm]);K=A.right_kernel_matrix().T
 return A,K

def left(v,degree,u):
 out=vector(ZZ,5*len(mons(degree-1)))
 for ri in range(5):
  for j,m in enumerate(mons(degree-2)):
   if v[ri*len(mons(degree-2))+j]:
    e,sg=pmul(u,m);out[ri*len(mons(degree-1))+mons(degree-1).index(e)]+=sg*v[ri*len(mons(degree-2))+j]
 return out

def L(deg,u):
 K=basis(deg)[1];J=basis(deg+1)[1]
 if not K.ncols():return matrix.zero(ZZ,J.ncols(),0)
 M=matrix(ZZ,[left(v,deg,u)for v in K.columns()]).T;C=J.solve_right(M);assert C.base_ring()==QQ or C.base_ring()==ZZ;assert all(v in ZZ for v in C.list());return matrix(ZZ,C)

def enc(M):return {'shape':list(M.dimensions()),'entries':[[int(i),int(j),int(v)]for(i,j),v in sorted(M.dict().items())]}
rows=[]
for d in [4,5,6]:
 k=[basis(d-j)[1].ncols()for j in range(4)]
 d1=block_matrix([[L(d-1,u)for u in units]])
 d2=matrix.zero(ZZ,3*k[1],3*k[2]);pairs=[(0,1),(0,2),(1,2)]
 for p,(i,j)in enumerate(pairs):
  d2[i*k[1]:(i+1)*k[1],p*k[2]:(p+1)*k[2]]=L(d-2,units[j])
  d2[j*k[1]:(j+1)*k[1],p*k[2]:(p+1)*k[2]]=L(d-2,units[i])
 d3=block_matrix([[L(d-3,units[2])],[L(d-3,units[1])],[L(d-3,units[0])]]) if k[3] else matrix.zero(ZZ,3*k[2],0)
 assert d1*d2==0 and d2*d3==0
 ds=[matrix.zero(ZZ,0,k[0]),d1,d2,d3,matrix.zero(ZZ,k[3],0)]
 hs=[]
 for i in range(4):
  Z=ds[i].right_kernel_matrix().T;C=Z.solve_right(ds[i+1]);assert all(v in ZZ for v in C.list());C=matrix(ZZ,C)
  SM,SU,SV=C.smith_form();diag=SM.diagonal();tors=[abs(int(a))for a in diag if abs(a)>1];free=Z.ncols()-C.rank()
  witnesses=[]
  for j,a in enumerate(diag):
   if abs(a)>1:
    cycle=Z*SU.inverse().column(j);lift=SV.column(j);functional=SU.row(j);assert ds[i+1]*lift==a*cycle and all(v%a==0 for v in functional*C)
    witnesses.append({'order':abs(int(a)),'cycle':list(map(int,cycle)),'multiple_boundary_filler':list(map(int,lift)),'cycle_coordinate_separating_functional_mod_order':list(map(int,functional)),'functional_value_on_cycle':1,'identity':'d_next filler = smith_signed_order * cycle; functional kills everyboundary modorder butis1oncycle'})
  hs.append({'torsion_witnesses':witnesses,'homology_degree':i,'free_rank':int(free),'torsion':tors,'cycle_basis':enc(Z),'boundary_coordinates':enc(C)})
 rows.append({'internal_degree':d,'kernel_ranks':k,'maps':[enc(a)for a in [d1,d2,d3]],'homology':hs})
 print('d',d,'K',k,'H',[(h['free_rank'],h['torsion'])for h in hs],flush=True)
out={'schema':'Theory407IntegralSignedLowKoszul-v1','rows':rows,'coefficient_ring':'Z','side':'LEFT, unequal generators anticommute','automatic_promotions':0,'remaining':'Minimal global resolution and actual geometric cup/cell map are not supplied; finite strands establish only their displayed integral homology.'}
(D/'signed-degree-six-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,default=int)+'\n').encode(),mtime=0))
