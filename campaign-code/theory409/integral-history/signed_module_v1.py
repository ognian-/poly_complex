from sage.all import *
from pathlib import Path
from collections import Counter
from functools import lru_cache
import json,gzip
D=Path(__file__).parent;s=Path('campaign-code/theory407/integral-history/signed_degree_six_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('rows=[]')],ns);mons,basis,L,units,enc=[ns[k]for k in ['mons','basis','L','units','enc']];old=json.load(open('campaign-code/theory408/integral-history/signed-relative-v1.json'));z=vector(ZZ,old['old_cycle']);u=vector(ZZ,old['old_twice_boundary']);wedges={0:[()],1:[(0,),(1,),(2,)],2:[(0,1),(0,2),(1,2)],3:[(0,1,2)]}
def oldmaps(d):
 k=[basis(d-j)[1].ncols()for j in range(4)];d1=block_matrix([[L(d-1,x)for x in units]]);d2=matrix.zero(ZZ,3*k[1],3*k[2])
 for p,(i,j)in enumerate(wedges[2]):
  d2[i*k[1]:(i+1)*k[1],p*k[2]:(p+1)*k[2]]=L(d-2,units[j]);d2[j*k[1]:(j+1)*k[1],p*k[2]:(p+1)*k[2]]=L(d-2,units[i])
 d3=block_matrix([[L(d-3,units[2])],[L(d-3,units[1])],[L(d-3,units[0])]]);return [matrix.zero(ZZ,0,k[0]),d1,d2,d3,matrix.zero(ZZ,k[3],0)]
def left_action(k,d,l):
 return block_diagonal_matrix([(-1)**(k-int(l in I))*L(d-k,units[l])for I in wedges[k]])
def mon_action(v,k,m):
 d=6
 for l in [2,1,0]:
  for _ in range(m[l]):v=left_action(k,d,l)*v;d+=1
 return v
rows=[];olds={d:oldmaps(d)for d in [6,7,8]}
for d in [6,7,8]:
 ds=olds[d];mm=mons(d-6);Z=matrix(ZZ,[mon_action(z,1,m)for m in mm]).T;U=matrix(ZZ,[mon_action(u,2,m)for m in mm]).T;assert ds[1]*Z==0 and ds[2]*U==2*Z
 D2=ds[2].augment(Z);D3=block_matrix([[ds[3],U],[matrix.zero(ZZ,len(mm),ds[3].ncols()),-2*identity_matrix(ZZ,len(mm))]]);dd=[ds[0],ds[1],D2,D3,matrix.zero(ZZ,D3.ncols(),0)];assert dd[1]*dd[2]==0 and dd[2]*dd[3]==0;hs=[]
 for j in [1,2,3]:
  ZZK=dd[j].right_kernel_matrix().T;C=matrix(ZZ,ZZK.solve_right(dd[j+1]));SD,SU,SV=C.smith_form();ww=[]
  for ii,aa in enumerate(SD.diagonal()):
   if abs(aa)>1:
    cyc=ZZK*SU.inverse().column(ii);fill=SV.column(ii);assert dd[j+1]*fill==aa*cyc;ww.append({'cycle':list(map(int,cyc)),'multiple_filler':list(map(int,fill)),'signed_order':int(aa),'separating_functional':list(map(int,SU.row(ii)))})
  hs.append({'degree':j,'free_rank':int(ZZK.ncols()-C.rank()),'torsion':[int(abs(v))for v in SD.diagonal()if abs(v)>1],'torsion_witnesses':ww})
 rows.append({'internal_degree':d,'new_monomials':[list(m)for m in mm],'maps':[enc(q)for q in dd[1:4]],'homology':hs});print(d,hs,flush=True)
checks=[]
for d in [6,7]:
 for l in range(3):
  for k in [1,2,3]:assert olds[d+1][k]*left_action(k,d,l)==left_action(k-1,d,l)*olds[d][k]
  checks.append([d,l])
# Omitting wedge signs fails on the actual maps.
naive=block_diagonal_matrix([L(5,units[0])for I in wedges[1]]);bad=olds[7][1]*naive-L(6,units[0])*olds[6][1];assert bad!=0
out={'schema':'Theory409SignedModuleMooreExtension-v1','rows':rows,'chain_action_checks':checks,'action_formula':'T_l on wedgeI component =(-1)^(|I|-1_{l in I}) times actual LEFT multiplication byx_l. These commute with the Koszul differential, and T_i T_j=-T_j T_i fori!=j. Extend new e,f freely over the signed PBW algebra using d(me)=T_m z, d(mf)=T_m u-2me.','global_construction':'This formula defines a multiplication-compatible complex in every degree because dz=0 and du=2z; exact acyclicity is claimed only in displayed strands.','naive_unsigned_action_residual':enc(bad),'hostile':'Ordinary left multiplication on every Koszul component fails to commute with d; the wedge-sign twist is essential. No field-coefficient Schreyer theorem is imported overZ.','remaining':'Full minimal module resolution and original geometric cellular/cup realization remain.','automatic_promotions':0};(D/'signed-module-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,default=int)+'\n').encode(),mtime=0))
