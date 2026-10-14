from sage.all import *
from pathlib import Path
from collections import Counter
from functools import lru_cache
import json,gzip
D=Path(__file__).parent;s=Path('campaign-code/theory409/integral-history/signed_module_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('rows=[];olds=')],ns);mons,pmul,basis,L,enc,oldmaps,left_action=[ns[k]if k in ns else ns['ns'][k]for k in ['mons','pmul','basis','L','enc','oldmaps','left_action']]
p=json.load(gzip.open('campaign-code/theory409/integral-history/signed-module-v1.json.gz','rt'));by={x['internal_degree']:x for x in p['rows']};z7=next(h for h in by[7]['homology']if h['degree']==2)['torsion_witnesses'];assert len(z7)==3
Z7=[vector(ZZ,z['cycle'])for z in z7];U7=[vector(ZZ,z['multiple_filler'])*(2//z['signed_order'])for z in z7]
def dec(a):return matrix(ZZ,*a['shape'],{(i,j):v for i,j,v in a['entries']})
def mleft(d,l):
 a,b=mons(d),mons(d+1);out=matrix.zero(ZZ,len(b),len(a));unit=tuple(int(k==l)for k in range(3))
 for j,m in enumerate(a):e,sg=pmul(unit,m);out[b.index(e),j]=sg
 return out
def action(k,d,l):return block_diagonal_matrix([left_action(k,d,l),mleft(d-6,l)])
rows=[]
for d in [7,8]:
 ds=[dec(x)for x in by[d]['maps']];mon=mons(d-7);zs=[];us=[]
 for j in range(3):
  for m in mon:
   z,u=Z7[j],U7[j];dd=7
   for l in [2,1,0]:
    for _ in range(m[l]):z=action(2,dd,l)*z;u=action(3,dd,l)*u;dd+=1
   zs.append(z);us.append(u)
 Z=matrix(ZZ,zs).T;U=matrix(ZZ,us).T;assert ds[1]*Z==0 and ds[2]*U==2*Z
 D3=ds[2].augment(Z);D4=block_matrix([[U],[-2*identity_matrix(ZZ,len(zs))]]);assert ds[1]*D3==0 and D3*D4==0
 dd={2:ds[1],3:D3,4:D4,5:matrix.zero(ZZ,D4.ncols(),0)};hs=[]
 for j in [2,3,4]:
  K=dd[j].right_kernel_matrix().T;C=matrix(ZZ,K.solve_right(dd[j+1]));SD,SU,SV=C.smith_form();ws=[]
  for i,a in enumerate(SD.diagonal()):
   if abs(a)>1:
    cyc=K*SU.inverse().column(i);fill=SV.column(i);assert dd[j+1]*fill==a*cyc;ws.append({'cycle':list(map(int,cyc)),'signed_order':int(a),'filler':list(map(int,fill))})
  hs.append({'degree':j,'free_rank':K.ncols()-C.rank(),'torsion':[int(abs(a))for a in SD.diagonal()if abs(a)>1],'witnesses':ws})
 rows.append({'internal_degree':d,'added_monomial_generators':len(zs),'maps':[enc(ds[1]),enc(D3),enc(D4)],'homology':hs});print('PASS strand',d,[(h['degree'],h['free_rank'],h['torsion'])for h in hs],flush=True)
out={'schema':'Theory410SignedSecondMooreRepair-v1','rows':rows,'formula':'For the three saved degree7H2cycles zj and fillers uj withduj=2zj adjoin PBWfreeej inhomologicaldegree3 andfj indegree4, internaldegree7. d(mej)=T_m zj,d(mfj)=T_m uj−2mej. The existingdegree6e,fcarryplain signedPBW leftaction; the oldKoszulcomponentsretain wedge sign twist.','scope':'This defines an all-degree multiplication-compatible complex, with homology computed onlyin saved7,8strands. Itisnot a minimalor globallyacyclicresolution, noranactualgeometriccell/cupmap.','source_guard':'Source exteriorSchreyerdivides byleadingcoefficients overa field. No suchdivision is importedoverZ; exactSmithcyclesand2fillers are retained.','remaining':'Furtherhigher syzygies/minimalresolution and actual originalgeometricrealization; compare localnormalizationmodule resolution after an actual coefficient/gradedchainmap.','automatic_promotions':0}
(D/'signed-second-repair-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,default=int)+'\n').encode(),mtime=0))
