"""Integral actual PBW relator comparison and braid-overlap filler, not word associativity."""
from sage.all import *
from pathlib import Path
import json,gzip,sys
D=Path(__file__).resolve().parent;R=D.parents[2];sys.path.insert(0,str(R/'campaign-code/theory426/integral-history'));from unit_elimination_v1 import solve

def rd(p):return json.loads(gzip.decompress((R/p).read_bytes()))
def unpack(a):return matrix(ZZ,*a['shape'],{(i,j):v for i,j,v in a['entries']},sparse=True)
paths={22:['campaign-code/theory425/integral-history/signed22-lower-matrices-v1.json.gz','campaign-code/theory424/integral-history/signed22-h3-matrices-v1.json.gz'],23:['campaign-code/theory427/integral-history/signed23-matrices-v1.json.gz'],24:['campaign-code/theory428/integral-history/signed24-matrices-v1.json.gz'],25:['campaign-code/theory429/integral-history/signed25-matrices-v1.json.gz']};ds={};fs={}
for d,ps in paths.items():
 m={}
 for p in ps:m.update(rd(p))
 ds[d]=[None]+[unpack(m['d'+str(k)])for k in range(1,5)];fs[d]={k:rd(f'campaign-code/theory{d+404}/integral-history/d{k}-unit-factors-v1.json.gz')for k in range(1,5)}
Ts={}
for p in ['campaign-code/theory428/integral-history/multiplication-matrices-v1.json.gz','campaign-code/theory429/integral-history/multiplication24-v1.json.gz']:Ts.update({tuple(map(int,k.split(','))):unpack(v)for k,v in rd(p).items()})
def h(d,k,x):
 z=x if k==0 else x-h(d,k-1,ds[d][k]*x);vv=solve(fs[d][k+1],list(map(int,z)));assert all(q.denominator==1 for q in vv);v=vector(ZZ,list(map(int,vv)));assert ds[d][k+1]*v==z;return v

def T(d,i,k,x):return Ts[d,i,k]*x
def K(d,i,k,x):return h(d+1,k+1,h(d+1,k,T(d,i,k,x))-T(d,i,k+1,h(d,k,x)))
def relator(d,i,j,k,x):
 return K(d+1,j,k,T(d,i,k,x))+T(d+1,j,k+2,K(d,i,k,x))+K(d+1,i,k,T(d,j,k,x))+T(d+1,i,k+2,K(d,j,k,x))
def Q(d,i,j,k,x):return h(d+2,k+2,relator(d,i,j,k,x))
def swap(w,pos,k,x):
 # Context whiskering of the degree3 filler for the adjacent anticommuting pair.
 d=22
 for i in w[:pos]:x=T(d,i,k,x);d+=1
 y=Q(d,w[pos],w[pos+1],k,x);d+=2
 for i in w[pos+2:]:y=T(d,i,k+3,y);d+=1
 return y

def route(w,positions,x):
 ans=vector(ZZ,ds[25][3].ncols());sign=1
 for p in positions:
  ans+=sign*swap(w,p,0,x);w=list(w);w[p],w[p+1]=w[p+1],w[p];sign=-sign
 return ans
rows=[]
for seed in [5,13,19]:
 x=vector(ZZ,[((i*seed)%17)-8 if i%29==0 else 0 for i in range(ds[22][1].nrows())]);pairs=[]
 for i,j in [(0,1),(0,2),(1,2)]:
  rr=relator(22,i,j,0,x);qq=Q(22,i,j,0,x);assert ds[24][2]*rr==0 and ds[24][3]*qq==rr;pairs.append(dict(pair=[i,j],defect_nonzeros=len(rr.nonzero_positions()),filler_nonzeros=len(qq.nonzero_positions())))
 a=route([0,1,2],[0,1,0],x);b=route([0,1,2],[1,0,1],x);defect=a-b;assert ds[25][3]*defect==0;fill=h(25,3,defect);assert ds[25][4]*fill==defect
 rows.append(dict(seed=seed,pairs=pairs,two_actual_PBW_routes=['012->102->120->210','012->021->201->210'],third_degree_defect=[[i,int(v)]for i,v in enumerate(defect)if v],fourth_degree_filler=[[i,int(v)]for i,v in enumerate(fill)if v],omit_filler_hostile=bool(defect)));print('seed',seed,'pair',[(p['defect_nonzeros'],p['filler_nonzeros'])for p in pairs],'braid',len(defect.nonzero_positions()),len(fill.nonzero_positions()),flush=True)
degree1=[]
for seed in [7,17]:
 x=vector(ZZ,[((i*seed)%19)-9 if i%23==0 else 0 for i in range(ds[22][1].ncols())]);dx=ds[22][1]*x
 for i,j in [(0,1),(0,2),(1,2)]:
  rr=relator(22,i,j,1,x);qq=Q(22,i,j,1,x);qdx=Q(22,i,j,0,dx);assert ds[24][4]*qq+qdx==rr
  bad=T(23,j,1,T(22,i,1,x))-T(23,i,1,T(22,j,1,x));assert bad!=0
  degree1.append(dict(seed=seed,pair=[i,j],relator_homotopy_nonzeros=len(rr.nonzero_positions()),filler_nonzeros=len(qq.nonzero_positions()),Hom_differential_identity=True,wrong_unsigned_relation_first_nonzero=[next(k for k,v in enumerate(bad)if v),int(next(v for v in bad if v))]))
print('degree1',[(r['relator_homotopy_nonzeros'],r['filler_nonzeros'])for r in degree1],flush=True)
out=dict(schema='Theory431ActualPBWRelatorCoherence-v1',status='PASS',rows=rows,degree1_rows=degree1,universal_finite_formula='alpha_i=hT_i-T_i h, K_i=h alpha_i, R_ij=K_j T_i+T_j K_i+K_i T_j+T_i K_j, Q_ij=hR_ij. deltaQ=R. Two alternating adjacent-swap paths have equal delta; their difference is filled by the actual integral h in degree3.',authority='Universal finite chain-formula argument using admitted contractions, with three changed original degree0 vectors and nine actual pair fillers plus three braid-overlap degree4 fillers and six degree1 pair identities. The tested overlap fillers are allowed to vanish; no nonzero defect is manufactured. Finite strands22..25 only; no uniform module-linear resolution, H4 exactness or original arithmetic4cell.',source='2610.02987 integral cochain filling/filtered induction mechanism, applied with actual unit-pivot Z-solvers; no field-only solve promoted integral.',automatic_promotions=0)
(D/'pbw-coherence-output-v2.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
