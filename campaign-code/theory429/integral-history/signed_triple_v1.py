"""Actual signed strand25 and word-associativity higher homotopy."""
from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).resolve().parent;R=D.parents[2]
s=(R/'campaign-code/theory427/integral-history/signed23_module_v1.py').read_text();ns={'__file__':str(R/'campaign-code/theory427/integral-history/signed23_module_v1.py')};exec(s[:s.index('old=json.load')],ns)
build,action,enc,unpack,factor,solve=[ns[k]for k in ['build','action','enc','unpack','factor','solve']]
def rd(p):return json.load(gzip.open(p,'rt'))
def save(n,x):(D/n).write_bytes(gzip.compress(json.dumps(x,separators=(',',':'),default=int).encode(),mtime=0)if n.endswith('gz')else(json.dumps(x,indent=2,default=int)+'\n').encode())
m22=rd(R/'campaign-code/theory425/integral-history/signed22-lower-matrices-v1.json.gz');m22.update(rd(R/'campaign-code/theory424/integral-history/signed22-h3-matrices-v1.json.gz'));m23=rd(R/'campaign-code/theory427/integral-history/signed23-matrices-v1.json.gz');m24=rd(R/'campaign-code/theory428/integral-history/signed24-matrices-v1.json.gz');ds={d:[None]+[unpack(m['d'+str(k)])for k in range(1,5)]for d,m in [(22,m22),(23,m23),(24,m24)]};ds[25]=[None]+[unpack(rd(D/'signed25-matrices-v1.json.gz')['d'+str(k)])for k in range(1,5)]if(D/'signed25-matrices-v1.json.gz').exists()else build(25)
ds={d:[None]+[matrix(ZZ,m.nrows(),m.ncols(),m.dict(),sparse=True)for m in mats[1:]]for d,mats in ds.items()};fs={}
for d in ds:
 fs[d]={}
 for k in range(1,5):
  fp=(D if d==25 else R/f'campaign-code/theory{d+404}/integral-history')/f'd{k}-unit-factors-v1.json.gz';f=rd(fp)if fp.exists()else factor(enc(ds[d][k]));assert f['complete'];fs[d][k]=f
  if d==25:save(fp.name,f)
  print('factor',d,k,f['rank'],flush=True)
 assert fs[d][1]['rank']==ds[d][1].nrows() and all(fs[d][k]['rank']+fs[d][k+1]['rank']==ds[d][k].ncols()for k in range(1,4))
save('signed25-matrices-v1.json.gz',{f'd{k}':enc(ds[25][k])for k in range(1,5)})
def h(d,k,x):
 if k<0:return vector(ZZ,ds[d][1].nrows())
 z=x if k==0 else x-h(d,k-1,ds[d][k]*x);v=solve(fs[d][k+1],list(map(int,z)));assert all(q.denominator==1 for q in v);y=vector(ZZ,list(map(int,v)));assert ds[d][k+1]*y==z;return y
Ts={tuple(map(int,key.split(','))):unpack(v)for key,v in rd(R/'campaign-code/theory428/integral-history/multiplication-matrices-v1.json.gz').items()}
for l in range(3):
 for k in range(5):Ts[24,l,k]=action(24,k,l)
Ts={key:matrix(ZZ,m.nrows(),m.ncols(),m.dict(),sparse=True)for key,m in Ts.items()};save('multiplication24-v1.json.gz',{','.join(map(str,key)):enc(m)for key,m in Ts.items()if key[0]==24})
for l in range(3):
 for k in range(1,5):assert ds[25][k]*Ts[24,l,k]==Ts[24,l,k-1]*ds[24][k]
def T(d,w,k,x):
 for a in w:x=Ts[d,a,k]*x;d+=1
 return x
def K(d,w,k,x):return h(d+len(w),k+1,h(d+len(w),k,T(d,w,k,x))-T(d,w,k+1,h(d,k,x)))
def L(d,u,v,k,x):
 # Words execute left to right: T_uv=T_v T_u.
 F=K(d,u+v,k,x)-K(d+len(u),v,k,T(d,u,k,x))-T(d+len(u),v,k+2,K(d,u,k,x))
 return h(d+len(u)+len(v),k+2,F)
rows=[]
for w in [(0,1,2),(2,1,0),(0,0,1),(1,2,1)]:
 for seed in [3,7]:
  x=vector(ZZ,[((i*seed)%11)-5 if i%37==0 else 0 for i in range(ds[22][1].nrows())]);a,b,c=map(lambda z:(z,),w)
  # Two expansions of a three-word comparison. Sign convention is verified by dR=0.
  rr=T(24,c,3,L(22,a,b,0,x))+L(22,a+b,c,0,x)-L(23,b,c,0,T(22,a,0,x))-L(22,a,b+c,0,x)
  assert ds[25][3]*rr==0;ww=h(25,3,rr);assert ds[25][4]*ww==rr
  rows.append(dict(word=w,seed=seed,third_associativity_defect_nonzeros=len(rr.nonzero_positions()),fourth_homotopy_nonzeros=len(ww.nonzero_positions()),fourth_homotopy=[[i,int(v)]for i,v in enumerate(ww)if v]))
out=dict(schema='Theory429SignedTripleCoherence-v1',status='PASS',strand25_ranks=[ds[25][1].nrows()]+[ds[25][k].ncols()for k in range(1,5)],differential_ranks=[fs[25][k]['rank']for k in range(1,5)],all_unit_pivots=True,H0_through_H3_zero=True,word_associativity_rows=rows,guard='Finite Z-linear weak comparison through strand25. Triple-word associativity is not a PBW-relator syzygy resolution, module-linear contraction, diagonal/cup producer, H4 exactness or original arithmetic4cell.',automatic_promotions=0);save('signed-triple-output-v1.json',out);print('PASS tripleword8 checks',flush=True)
