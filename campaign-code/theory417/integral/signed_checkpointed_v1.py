from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).parent;source=Path('campaign-code/theory411/integral-history/signed_third_repair_v1.py').read_text();ns={'__file__':__file__};exec(source[:source.index('\nrows=[]')],ns)
from functools import lru_cache
# The interrupted run identified repeated construction of identical LEFT matrices.
# Memoization changes no matrix or arithmetic. Preserve separate first-attempt receipt.
seen=set();wrapped={}
def cache_namespace(e):
 if id(e)in seen:return
 seen.add(id(e))
 for val in list(e.values()):
  if isinstance(val,dict)and '__file__'in val:cache_namespace(val)
 for key in ['mons','L','left_action','ml','act1','act2']:
  if key in e and callable(e[key]):
   f=e[key];e[key]=wrapped.setdefault(id(f),lru_cache(None)(f))
cache_namespace(ns)
# Use a new explicit primitive high-degree kernel basis with unit-square pivots.
# Keep original canonical bases through degree9 so saved Moore cycles are unchanged.
origbasis=ns['ns']['ns']['basis'] if False else None
allenv=[]
def gather(e):
 if any(e is z for z in allenv):return
 allenv.append(e)
 for v in list(e.values()):
  if isinstance(v,dict) and ('basis' in v or '__file__' in v):gather(v)
gather(ns)
baseenv=next(e for e in allenv if 'basis'in e and 'rels'in e and 'pmul'in e)
oldbasis=baseenv['basis'];mons0=baseenv['mons'];mul0=baseenv['mul'];rels0=baseenv['rels'];pmul0=baseenv['pmul'];restmap={}
@lru_cache(None)
def newbasis(d):
 if d<=9:return oldbasis(d)
 mm,bs=mons0(d),mons0(d-2);mi={m:i for i,m in enumerate(mm)};bi={m:i for i,m in enumerate(bs)}
 cols=[mul0({m:1},r)for r in rels0 for m in bs]
 A=matrix(ZZ,len(mm),len(cols),{(mi[m],j):v for j,c in enumerate(cols)for m,v in c.items()if v},sparse=True)
 piv=[]
 for row,m in enumerate(mm):
  k=next(i for i in range(3)if m[i]>=2);a=list(m);a[k]-=2;idx=(2+k)*len(bs)+bi[tuple(a)];assert abs(A[row,idx])==1 and len(A.column(idx).nonzero_positions())==1;piv.append(idx)
 rest=[i for i in range(A.ncols())if i not in set(piv)];K=matrix(ZZ,A.ncols(),len(rest),sparse=True)
 for j,col in enumerate(rest):
  K[col,j]=1
  for row,p in enumerate(piv):
   if A[row,col]:K[p,j]=-A[row,col]/A[row,p]
 assert A*K==0;restmap[d]=rest
 (D/('signed-basis-'+str(d)+'-checkpoint-v1.json')).write_text(json.dumps({'degree':d,'shape':list(A.dimensions()),'primitive_kernel_rank':K.ncols(),'unit_pivots':piv,'coordinate_rows':rest,'basis_convention':'new explicit unit-square basis; old saved Moore cycles through9 unchanged'},default=int)+'\n')
 print('primitive basis checkpoint',d,K.ncols(),flush=True)
 return A,K
@lru_cache(None)
def newL(deg,u):
 K=newbasis(deg)[1];J=newbasis(deg+1)[1]
 if not K.ncols():return matrix.zero(ZZ,J.ncols(),0)
 src,dst=mons0(deg-2),mons0(deg-1);di={m:i for i,m in enumerate(dst)};M=matrix(ZZ,J.nrows(),K.ncols(),sparse=True)
 for (i,j),v in K.dict().items():
  ri,h=divmod(i,len(src));e,sg=pmul0(u,src[h]);M[ri*len(dst)+di[e],j]+=sg*v
 if deg+1>9:C=M.matrix_from_rows(restmap[deg+1])
 else:C=matrix(ZZ,J.solve_right(M))
 assert J*C==M
 return C
for e in allenv:
 if 'basis'in e:e['basis']=newbasis
 if 'L'in e:e['L']=newL
print('checkpointed primitive high-degree bases and integral coordinate maps',flush=True)
mons,ml,second,multiply,act2,z8,u8,enc=[ns[k]for k in ['mons','ml','second','multiply','act2','z8','u8','enc']]
def third(d):
 ds=second(d);zz=matrix(ZZ,[multiply(z8[j],3,8,m,act2)for j in range(3)for m in mons(d-8)]).T;uu=matrix(ZZ,[multiply(u8[j],4,8,m,act2)for j in range(3)for m in mons(d-8)]).T
 D4=ds[3].augment(zz);D5=block_matrix([[uu],[-2*identity_matrix(ZZ,zz.ncols())]]);assert ds[2]*D4==0 and D4*D5==0
 return {3:ds[2],4:D4,5:D5}
@lru_cache(None)
def act3(k,d,l):
 if k==4:return block_diagonal_matrix([act2(4,d,l)]+[ml(d-8,l)]*3)
 if k==5:return block_diagonal_matrix([ml(d-8,l)]*3)
 raise ValueError(k)
p=json.load(gzip.open('campaign-code/theory411/integral-history/signed-third-repair-v1.json.gz','rt'));ws=next(h for row in p['rows']if row['internal_degree']==9 for h in row['homology']if h['degree']==4)['witnesses'];assert len(ws)==1
z9=vector(ZZ,ws[0]['cycle']);u9=vector(ZZ,ws[0]['filler'])*(2//ws[0]['signed_order']);rows=[]
for d in [18,19]:
 ds=third(d);zz=matrix(ZZ,[multiply(z9,4,9,m,act3)for m in mons(d-9)]).T;uu=matrix(ZZ,[multiply(u9,5,9,m,act3)for m in mons(d-9)]).T;assert ds[4]*zz==0 and ds[5]*uu==2*zz
 D5=ds[5].augment(zz);D6=block_matrix([[uu],[-2*identity_matrix(ZZ,zz.ncols())]]);maps={4:ds[4],5:D5,6:D6,7:matrix.zero(ZZ,D6.ncols(),0)};hs=[]
 print('constructed matrices',d,[(k,maps[k].dimensions())for k in maps],flush=True)
 (D/('signed-degree'+str(d)+'-matrix-checkpoint-v1.json.gz')).write_bytes(gzip.compress((json.dumps({'degree':d,'maps':{str(k):enc(v)for k,v in maps.items()},'automatic_promotions':0})+'\n').encode(),mtime=0))
 for k in [4,5,6]:
  print('homology degree',k,flush=True)
  assert maps[k]*maps[k+1]==0;K=maps[k].right_kernel_matrix().T;C=matrix(ZZ,K.solve_right(maps[k+1]));S,U,V=C.smith_form();wit=[]
  for i,a in enumerate(S.diagonal()):
   if abs(a)>1:
    cyc=K*U.inverse().column(i);f=V.column(i);assert maps[k+1]*f==a*cyc;wit.append({'cycle':list(map(int,cyc)),'signed_order':int(a),'filler':list(map(int,f))})
  hs.append({'degree':k,'free_rank':int(K.ncols()-C.rank()),'torsion':[int(abs(a))for a in S.diagonal()if abs(a)>1],'witnesses':wit})
 rows.append({'internal_degree':d,'maps':[enc(maps[k])for k in [4,5,6]],'homology':hs});print(d,[(h['degree'],h['free_rank'],h['torsion'])for h in hs],flush=True)
assert ds[5]*uu+2*zz!=0
out={'schema':'Theory417SignedHigherStrands-v1','status':'PASS','automatic_promotions':0,'rows':rows,'formula':'Attach one free e homological5/internal9 and f homological6/internal9, d(me)=T_m z9, d(mf)=T_m u9−2me. Original signed LEFT PBW multiplication on old/newcomponents retained.','hostile_wrong_plus_two_fails':True,'uniform_top_injectivity':'The bottom block of D6 is -2I on a free integral PBW module, so ker D6=0 in EVERY internal degree. This global H6=0 statement does not prove H4/H5 exactness.', 'remaining':'Uniform H4/H5 acyclicity/minimal resolution; originalgeometriccells andcupcomparison are not inferred from boundedstrands.'}
(D/'signed-higher-strands-v1.json.gz').write_bytes(gzip.compress((json.dumps(out)+'\n').encode(),mtime=0))
