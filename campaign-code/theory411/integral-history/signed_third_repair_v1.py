from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).parent;s=Path('campaign-code/theory409/integral-history/signed_module_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('rows=[];olds=')],ns)
mons,oldmaps,left_action,mon_action,z,u,enc=[ns[k]for k in ['mons','oldmaps','left_action','mon_action','z','u','enc']];pmul=ns['ns']['pmul']
p=json.load(gzip.open('campaign-code/theory409/integral-history/signed-module-v1.json.gz','rt'));w7=next(h for r in p['rows']if r['internal_degree']==7 for h in r['homology']if h['degree']==2)['torsion_witnesses'];z7=[vector(ZZ,w['cycle'])for w in w7];u7=[vector(ZZ,w['multiple_filler'])*(2//w['signed_order'])for w in w7]
p=json.load(gzip.open('campaign-code/theory410/integral-history/signed-second-repair-v1.json.gz','rt'));w8=next(h for r in p['rows']if r['internal_degree']==8 for h in r['homology']if h['degree']==3)['witnesses'];z8=[vector(ZZ,w['cycle'])for w in w8];u8=[vector(ZZ,w['filler'])*(2//w['signed_order'])for w in w8]
def ml(d,l):
 a,b=mons(d),mons(d+1);out=matrix.zero(ZZ,len(b),len(a));unit=tuple(int(i==l)for i in range(3))
 for j,m in enumerate(a):e,sg=pmul(unit,m);out[b.index(e),j]=sg
 return out

def act1(k,d,l):return block_diagonal_matrix([left_action(k,d,l),ml(d-6,l)])
def multiply(v,k,start,m,action):
 d=start
 for l in [2,1,0]:
  for _ in range(m[l]):v=action(k,d,l)*v;d+=1
 return v

def second(d):
 ds=oldmaps(d);m6=mons(d-6);Z=matrix(ZZ,[mon_action(z,1,m)for m in m6]).T;U=matrix(ZZ,[mon_action(u,2,m)for m in m6]).T
 D2=ds[2].augment(Z);D3=block_matrix([[ds[3],U],[matrix.zero(ZZ,len(m6),ds[3].ncols()),-2*identity_matrix(ZZ,len(m6))]])
 zz=matrix(ZZ,[multiply(z7[j],2,7,m,act1)for j in range(3)for m in mons(d-7)]).T;uu=matrix(ZZ,[multiply(u7[j],3,7,m,act1)for j in range(3)for m in mons(d-7)]).T
 D3=D3.augment(zz);D4=block_matrix([[uu],[-2*identity_matrix(ZZ,zz.ncols())]])
 assert ds[1]*D2==0 and D2*D3==0 and D3*D4==0
 return [ds[1],D2,D3,D4]
def act2(k,d,l):
 if k==3:return block_diagonal_matrix([act1(3,d,l)]+[ml(d-7,l)]*3)
 if k==4:return block_diagonal_matrix([ml(d-7,l)]*3)
 raise ValueError(k)
rows=[]
for d in [8,9,10]:
 ds=second(d);zz=matrix(ZZ,[multiply(z8[j],3,8,m,act2)for j in range(3)for m in mons(d-8)]).T;uu=matrix(ZZ,[multiply(u8[j],4,8,m,act2)for j in range(3)for m in mons(d-8)]).T
 assert ds[2]*zz==0 and ds[3]*uu==2*zz
 D4=ds[3].augment(zz);D5=block_matrix([[uu],[-2*identity_matrix(ZZ,zz.ncols())]])
 maps={3:ds[2],4:D4,5:D5,6:matrix.zero(ZZ,D5.ncols(),0)};hs=[]
 for k in [3,4,5]:
  assert maps[k]*maps[k+1]==0;K=maps[k].right_kernel_matrix().T;C=matrix(ZZ,K.solve_right(maps[k+1]));S,U,V=C.smith_form();ws=[]
  for i,a in enumerate(S.diagonal()):
   if abs(a)>1:
    cyc=K*U.inverse().column(i);f=V.column(i);assert maps[k+1]*f==a*cyc;ws.append({'cycle':list(map(int,cyc)),'signed_order':int(a),'filler':list(map(int,f))})
  hs.append({'degree':k,'free_rank':int(K.ncols()-C.rank()),'torsion':[int(abs(a))for a in S.diagonal()if abs(a)>1],'witnesses':ws})
 rows.append({'internal_degree':d,'maps':[enc(maps[k])for k in [3,4,5]],'homology':hs});print(d,[(h['degree'],h['free_rank'],h['torsion'])for h in hs],flush=True)
# Wrong sign for the new -2 block is a genuine failure on the changed degree8 strand.
bad=ds[3]*uu+2*zz;assert bad!=0
out={'schema':'Theory411ThirdSignedIntegralRepair-v1','rows':rows,'formula':'Attach three free PBW e_j in homological4/internal8 and f_j in homological5/internal8, d(me)=T_m z8_j, d(mf)=T_m u8_j−2me.','hostile_wrong_plus_two_block_nonzero':True,'scope':'An all-degree signed LEFT complex; homology claimed only in strands8,9,10. Existing torsion repairs are inputs. No minimality, global acyclicity, field-Schreyer transfer, original geometric cells or cup identification.','automatic_promotions':0};(D/'signed-third-repair-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,default=int)+'\n').encode(),mtime=0))
