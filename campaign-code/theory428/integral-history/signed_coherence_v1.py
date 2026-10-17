"""Weak integral contractions and multiplication coherence on actual strands22-24."""
from sage.all import *
from pathlib import Path
import json,gzip,sys
D=Path(__file__).resolve().parent;R=D.parents[2]
s=(R/'campaign-code/theory427/integral-history/signed23_module_v1.py').read_text();ns={'__file__':str(R/'campaign-code/theory427/integral-history/signed23_module_v1.py')};exec(s[:s.index('old=json.load')],ns)
build,action,enc,unpack,factor,solve=[ns[k]for k in ['build','action','enc','unpack','factor','solve']]
def read(p):return json.load(gzip.open(p,'rt'))
def save(n,o):(D/n).write_bytes(gzip.compress(json.dumps(o,separators=(',',':'),default=int).encode(),mtime=0)if n.endswith('gz')else(json.dumps(o,indent=2,default=int)+'\n').encode())
m22=read(R/'campaign-code/theory425/integral-history/signed22-lower-matrices-v1.json.gz');m22.update(read(R/'campaign-code/theory424/integral-history/signed22-h3-matrices-v1.json.gz'))
m23=read(R/'campaign-code/theory427/integral-history/signed23-matrices-v1.json.gz');ds={22:[None]+[unpack(m22['d'+str(k)])for k in range(1,5)],23:[None]+[unpack(m23['d'+str(k)])for k in range(1,5)],24:([None]+[unpack(read(D/'signed24-matrices-v1.json.gz')['d'+str(k)])for k in range(1,5)] if(D/'signed24-matrices-v1.json.gz').exists()else build(24))}
ds={d:[None]+[matrix(ZZ,m.nrows(),m.ncols(),m.dict(),sparse=True)for m in mats[1:]]for d,mats in ds.items()}
facs={d:{}for d in ds}
for d in ds:
 for k in range(1,5):
  fp=(D if d==24 else R/f'campaign-code/theory{426 if d==22 else 427}/integral-history')/f'd{k}-unit-factors-v1.json.gz'
  f=read(fp)if fp.exists()else factor(enc(ds[d][k]));assert f['complete'];facs[d][k]=f
  if d==24:save(fp.name,f)
  print('factor',d,k,f['rank'],flush=True)
 assert facs[d][1]['rank']==ds[d][1].nrows()
 assert all(facs[d][k]['rank']+facs[d][k+1]['rank']==ds[d][k].ncols()for k in range(1,4))
save('signed24-matrices-v1.json.gz',{f'd{k}':enc(ds[24][k])for k in range(1,5)})
def h(d,k,x):
 if k<0:return vector(ZZ,ds[d][1].nrows())
 z=x if k==0 else x-h(d,k-1,ds[d][k]*x)
 values=solve(facs[d][k+1],list(map(int,z)));assert all(v.denominator==1 for v in values);y=vector(ZZ,list(map(int,values)));assert ds[d][k+1]*y==z;return y
tp=D/'multiplication-matrices-v1.json.gz'
if tp.exists():Ts={tuple(map(int,key.split(','))):unpack(v)for key,v in read(tp).items()}
else:
 Ts={(d,l,k):action(d,k,l)for d in [22,23]for l in range(3)for k in range(5)}
 save(tp.name,{','.join(map(str,key)):enc(v)for key,v in Ts.items()})
Ts={k:matrix(ZZ,m.nrows(),m.ncols(),m.dict(),sparse=True)for k,m in Ts.items()}
print('sparse multiplication matrices ready',flush=True)
for d in [22,23]:
 for l in range(3):
  for k in range(1,5):assert ds[d+1][k]*Ts[d,l,k]==Ts[d,l,k-1]*ds[d][k]
  print('multiplication squares',d,l,flush=True)
def defect(d,l,k,x):return h(d+1,k,Ts[d,l,k]*x)-Ts[d,l,k+1]*h(d,k,x)
def K(d,l,k,x):return h(d+1,k+1,defect(d,l,k,x))
rows=[]
for d in [22,23]:
 for l in range(3):
  for k in range(3):
   for seed in [2,7]:
    x=vector(ZZ,[((i*seed)%11)-5 if i%29==0 else 0 for i in range(ds[d][k+1].nrows())]);dd=defect(d,l,k,x);kk=K(d,l,k,x)
    rhs=ds[d+1][k+2]*kk-(K(d,l,k-1,ds[d][k]*x)if k else 0);assert rhs==dd
    rows.append(dict(strand=d,generator=l,degree=k,seed=seed,defect_nonzeros=len(dd.nonzero_positions()),second_homotopy_nonzeros=len(kk.nonzero_positions()),second_homotopy=[[i,int(v)]for i,v in enumerate(kk)if v]))
# PBW pair sign is checked on literal actions, not guessed from conventions.
relations=[]
for l in range(3):
 for m in range(l+1,3):
  signs=[sg for sg in [-1,1]if all(Ts[23,l,k]*Ts[22,m,k]==sg*Ts[23,m,k]*Ts[22,l,k]for k in range(5))];assert len(signs)==1;sg=signs[0]
  for k in [0,1]:
   for seed in [3,11]:
    x=vector(ZZ,[((i*seed)%13)-6 if i%31==0 else 0 for i in range(ds[22][k+1].nrows())])
    def Q(j,y):return K(23,l,j,Ts[22,m,j]*y)+Ts[23,l,j+2]*K(22,m,j,y)-sg*(K(23,m,j,Ts[22,l,j]*y)+Ts[23,m,j+2]*K(22,l,j,y))
    q=Q(k,x);v=h(24,k+2,q)
    # degree-two cycle Q, so dQ-Qd=0; hQ has d(hQ)+(hQ)d=Q.
    lhs=ds[24][k+3]*v+(h(24,k+1,Q(k-1,ds[22][k]*x))if k else 0);assert lhs==q
    relations.append(dict(left=l,right=m,pbw_sign=sg,degree=k,seed=seed,coherence_defect_nonzeros=len(q.nonzero_positions()),third_homotopy_nonzeros=len(v.nonzero_positions()),third_homotopy=[[i,int(a)]for i,a in enumerate(v)if a]))
output=dict(schema='Theory428SignedWeakCoherence-v1',status='PASS',strand24_ranks=[ds[24][1].nrows()]+[ds[24][k].ncols()for k in range(1,5)],strand24_differential_ranks=[facs[24][k]['rank']for k in range(1,5)],all_unit_pivots=True,H0_through_H3_zero=True,contraction_formula='h_k=s_(k+1)(I-h_(k-1)d_k)',comparison_formula='D_l=h T_l-T_l h; K_l=h D_l; dK_l-K_l d=D_l',pair_formula='Q_lm=K_l T_m+T_l K_m-epsilon_lm(K_m T_l+T_m K_l); L_lm=hQ_lm; dL_lm+L_lm d=Q_lm',comparison_rows=rows,pair_rows=relations,guard='Explicit Z-linear finite-strand weak contractions; no uniform module-linear choice, multiplication-diagonal/cup construction, four-generator higher coherence, original arithmetic4cell or H4 claim.',automatic_promotions=0)
save('signed-coherence-output-v1.json',output);print('PASS36secondhomotopies12thirdhomotopies',flush=True)
