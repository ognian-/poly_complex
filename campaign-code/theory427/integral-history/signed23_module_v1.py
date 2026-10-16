"""Next actual signed Moore strand, literal multiplication and homotopy defect."""
from sage.all import *
from pathlib import Path
from functools import lru_cache
import json,gzip,sys,time
D=Path(__file__).resolve().parent;R=D.parents[2];sys.path.insert(0,str(R/'campaign-code/theory426/integral-history'))
from unit_elimination_v1 import factor,solve,matvec
src=(R/'campaign-code/theory424/integral-history/signed22_h3_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('# ActualoldKoszul')],ns)
mons,pmul,highbasis,pbw,translate,z,u,z7=[ns[k]for k in ['mons','pmul','highbasis','pbw','translate','z','u','z7']];u7,z8=ns['ns']['u7'],ns['ns']['z8'];wedges=ns['wedges']
@lru_cache(None)
def L(deg,l):
 K=highbasis(deg)[1];Hi,rest=highbasis(deg+1)[1:];nn=len(mons(deg-2));cols=[]
 for v in K.columns():
  vv=vector(ZZ,sum((pbw(v[r*nn:(r+1)*nn],deg-2,mons(1)[l]).list()for r in range(5)),[]));c=vector(ZZ,[vv[i]for i in rest]);assert Hi*c==vv;cols.append(c)
 return matrix(ZZ,cols).T

def build(d):
 k=[highbasis(d-i)[1].ncols()for i in range(4)];d1=block_matrix([[L(d-1,l)for l in range(3)]]);d2old=matrix.zero(ZZ,3*k[1],3*k[2],sparse=True)
 for p,(i,j)in enumerate(wedges[2]):d2old[i*k[1]:(i+1)*k[1],p*k[2]:(p+1)*k[2]]=L(d-2,j);d2old[j*k[1]:(j+1)*k[1],p*k[2]:(p+1)*k[2]]=L(d-2,i)
 d2=d2old.augment(matrix(ZZ,[translate(z,1,6,m,[])for m in mons(d-6)]).T)
 d3old=block_matrix([[L(d-3,l)]for l in [2,1,0]])
 U=matrix(ZZ,[translate(u,2,6,m,[])for m in mons(d-6)]).T;Z=matrix(ZZ,[translate(v,2,7,m,[6])for v in z7 for m in mons(d-7)]).T
 d3=block_matrix([[d3old,U],[matrix.zero(ZZ,len(mons(d-6)),k[3]),-2*identity_matrix(ZZ,len(mons(d-6)))]]).augment(Z)
 U7=matrix(ZZ,[translate(v,3,7,m,[6])for v in u7 for m in mons(d-7)]).T;Z8=matrix(ZZ,[translate(v,3,8,m,[6,7,7,7])for v in z8 for m in mons(d-8)]).T
 d4=block_matrix([[U7],[-2*identity_matrix(ZZ,3*len(mons(d-7)))]]).augment(Z8)
 ds=[None,d1,d2,d3,d4];assert all(ds[i]*ds[i+1]==0 for i in range(1,4));print('built',d,[a.dimensions()for a in ds[1:]],flush=True);return ds

def ml(deg,l):
 a,b=mons(deg),mons(deg+1);di={v:i for i,v in enumerate(b)};M=matrix.zero(ZZ,len(b),len(a),sparse=True)
 for j,m in enumerate(a):e,sg=pmul(tuple(int(i==l)for i in range(3)),m);M[di[e],j]=sg
 return M

def action(d,k,l):
 blocks=[(-1)**(k-int(l in I))*L(d-k,l)for I in wedges[k]]if k<=3 else []
 extras={0:[],1:[],2:[6],3:[6,7,7,7],4:[7,7,7,8,8,8]}[k]
 return block_diagonal_matrix(blocks+[ml(d-v,l)for v in extras])
def enc(a):return dict(shape=list(a.dimensions()),entries=[[int(i),int(j),int(v)]for(i,j),v in a.dict().items()if v])
def unpack(a):return matrix(ZZ,*a['shape'],{(i,j):v for i,j,v in a['entries']})
old=json.load(gzip.open(R/'campaign-code/theory425/integral-history/signed22-lower-matrices-v1.json.gz','rt'));old.update(json.load(gzip.open(R/'campaign-code/theory424/integral-history/signed22-h3-matrices-v1.json.gz','rt')));ds22=[None]+[unpack(old['d'+str(k)])for k in range(1,5)];ds23=build(23)
mult=[]
for l in range(3):
 Ts=[action(22,k,l)for k in range(5)]
 for k in range(1,5):
  r=ds23[k]*Ts[k]-Ts[k-1]*ds22[k];print('square',l,k,'nonzero',len(r.dict()),flush=True);assert r==0;mult.append([l,k])
print('PASS12multiplicationsquares',flush=True)
mat={f'd{k}':enc(ds23[k])for k in range(1,5)}
(D/'signed23-matrices-v1.json.gz').write_bytes(gzip.compress(json.dumps(mat,separators=(',',':')).encode(),mtime=0))
facs={};rows=[]
for k in range(1,5):
 fp=D/f'd{k}-unit-factors-v1.json.gz';f=json.load(gzip.open(fp,'rt'))if fp.exists()else factor(mat[f'd{k}']);assert f['complete'];facs[k]=f;(D/f'd{k}-unit-factors-v1.json.gz').write_bytes(gzip.compress(json.dumps(f,separators=(',',':')).encode(),mtime=0));rows.append(dict(k=k,rank=f['rank'],shape=f['shape'],residual=len(f['residual'])));print('factor',rows[-1],flush=True)
assert facs[1]['rank']==ds23[1].nrows()
assert all(facs[k]['rank']+facs[k+1]['rank']==ds23[k].ncols()for k in range(1,4))
f22=json.load(gzip.open(R/'campaign-code/theory426/integral-history/d1-unit-factors-v1.json.gz','rt'));defects=[]
for l in range(3):
 T0,T1=action(22,0,l),action(22,1,l)
 for seed in [3,11]:
  x=vector(ZZ,[((i*seed)%13-6)if i%17==0 else 0 for i in range(ds22[1].nrows())]);h=vector(ZZ,list(map(int,solve(f22,list(map(int,x))))));xp=T0*x;hp=vector(ZZ,list(map(int,solve(facs[1],list(map(int,xp))))));defect=hp-T1*h;assert ds23[1]*defect==0;K=vector(ZZ,list(map(int,solve(facs[2],list(map(int,defect))))));assert ds23[2]*K==defect
  defects.append(dict(generator=l,seed=seed,strict_homotopy_square=defect==0,defect=[[i,int(v)]for i,v in enumerate(defect)if v],second_homotopy=[[i,int(v)]for i,v in enumerate(K)if v]))
assert any(not r['strict_homotopy_square']for r in defects)
out=dict(schema='Theory427Signed23ModuleComparison-v1',status='PASS',strand=23,unit_cancellations=rows,multiplication_squares=mult,degree0_strict_homotopy_defects=defects,homology_degrees0through3_zero=True,strict_module_linear_homotopy=False,remaining='One adjacent strand and three generators with exact differential squares; finite unit homotopies fail strict multiplication and receive explicit degree0 second homotopies. All-degree coherent/module homotopy, cups/diagonal and original arithmetic4cells remain.',automatic_promotions=0)
(D/'signed23-module-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',sum(r['rank']for r in rows),'unitpivots',flush=True)
