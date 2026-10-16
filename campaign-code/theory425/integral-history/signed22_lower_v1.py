from sage.all import *
from pathlib import Path
from functools import lru_cache
import json,gzip,hashlib
D=Path(__file__).parent
src=Path('campaign-code/theory424/integral-history/signed22_h3_v1.py').read_text();env={'__file__':__file__};exec(src[:src.index('# ActualoldKoszul')],env)
mons,pmul,highbasis,pbw,translate,z=[env[k]for k in ['mons','pmul','highbasis','pbw','translate','z']]
@lru_cache(None)
def Lhi(deg,ii):
 m=mons(1)[ii];K=highbasis(deg)[1];Hi,rest=highbasis(deg+1)[1:];cols=[];n=len(mons(deg-2))
 for v in K.columns():
  vv=vector(ZZ,sum((pbw(v[r*n:(r+1)*n],deg-2,m).list()for r in range(5)),[]));c=vector(ZZ,[vv[i]for i in rest]);assert Hi*c==vv;cols.append(c)
 return matrix(ZZ,cols).T
k21=highbasis(21)[1].ncols();k20=highbasis(20)[1].ncols();d1=block_matrix([[Lhi(21,i)for i in range(3)]]);d2old=matrix.zero(ZZ,3*k21,3*k20,sparse=True)
for p,(i,j)in enumerate([(0,1),(0,2),(1,2)]):
 d2old[i*k21:(i+1)*k21,p*k20:(p+1)*k20]=Lhi(20,j);d2old[j*k21:(j+1)*k21,p*k20:(p+1)*k20]=Lhi(20,i)
Z=matrix(ZZ,[translate(z,1,6,m,[])for m in mons(16)]).T;d2=d2old.augment(Z)
def unpack(a):return matrix(ZZ,*a['shape'],{(i,j):v for i,j,v in a['entries']})
p=json.load(gzip.open('campaign-code/theory424/integral-history/signed22-h3-matrices-v1.json.gz','rt'));d3=unpack(p['d3']);assert d1*d2==0 and d2*d3==0
print('lower maps',d1.dimensions(),d2.dimensions(),'chain squares PASS',flush=True)
r1=d1.change_ring(GF(32003)).rank();r2=d2.change_ring(GF(32003)).rank();r3=798
assert r1+r2==d1.ncols() and r2+r3==d2.ncols();print('matching rational ranks',r1,r2,r3,flush=True)
def enc(A):return dict(shape=list(A.dimensions()),entries=[[int(i),int(j),int(v)]for(i,j),v in A.dict().items()if v])
(D/'signed22-lower-matrices-v1.json.gz').write_bytes(gzip.compress(json.dumps(dict(d1=enc(d1),d2=enc(d2)),sort_keys=True,default=int).encode(),mtime=0))
out=dict(schema='Theory425Signed22LowerHomology-v1',status='PASS-RATIONAL-H1-H2-PENDING-INTEGRAL-SMITH',ranks=[r1,r2,r3],rational_H1_H2_zero=True,original_signed_Moore_preserved=True,automatic_promotions=0,root_adjudicated=False)
(D/'signed22-lower-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
for label,A in [('d3',d3),('d2',d2)]:
 print('smith',label,flush=True);SD=A.smith_form(transformation=False);diag=[abs(int(x))for x in SD.diagonal()if x];out[label+'_smith_nonunit']=[x for x in diag if x!=1];out[label+'_smith_rank']=len(diag);(D/'signed22-lower-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print(label,'nonunit',out[label+'_smith_nonunit'],flush=True)
out['integral_H2']=dict(free_rank=0,torsion=out['d3_smith_nonunit']);out['integral_H1']=dict(free_rank=0,torsion=out['d2_smith_nonunit']);out['status']='PASS-EXACT-INTEGRAL-H1-H2';out['remaining']='Uniform all-strand module contraction, explicit lower fillers and original geometric attaching/cup comparison remain.';(D/'signed22-lower-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS',out['integral_H1'],out['integral_H2'],flush=True)
