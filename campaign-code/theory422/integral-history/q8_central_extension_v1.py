"""Changed formal higher-syzygy comparison on the original central-square cell.
This constructs an algebraic cyclic extension; it does not assert the original
geometric receiver attaches these3/4cells.
"""
from sage.all import *
from pathlib import Path
from collections import defaultdict
import json
D=Path(__file__).parent;m=json.load(open('campaign-code/theory416/root/marking/work2-q8-NS-module-v1.json'));rho={int(k):matrix(ZZ,v).inverse().T for k,v in m['right_representation'].items()};G=sorted(rho);e=m['original_identity_label'];z=m['original_central_minus1_label'];mul={(a,b):next(c for c in G if rho[c]==rho[a]*rho[b])for a in G for b in G};assert rho[z]==-identity_matrix(ZZ,8)
def add(out,key,v):
 if any(g==e for g in key[1]):return
 out[key]+=v
 if out[key]==0:del out[key]
def boundary(c):
 out=defaultdict(int)
 for (a,w),v in c.items():
  if len(w)==0:continue
  add(out,(mul[a,w[0]],w[1:]),v)
  for i in range(len(w)-1):add(out,(a,w[:i]+(mul[w[i],w[i+1]],)+w[i+2:]),(-1)**(i+1)*v)
  add(out,(a,w[:-1]),(-1)**len(w)*v)
 return dict(out)
def act(a,c):return{(mul[a,h],w):v for(h,w),v in c.items()}
def lin(c,d,sg):
 out=defaultdict(int,c)
 for k,v in d.items():out[k]+=sg*v
 return{k:v for k,v in out.items()if v}
f={n:{(e,(z,)*n):1}for n in range(1,7)}
checks=[]
for n in range(2,7):
 target=lin(act(z,f[n-1]),f[n-1],(-1)**n);assert boundary(f[n])==target;assert boundary(target)=={}
 checks.append(dict(degree=n,coefficient='z+1'if n%2==0 else'z−1',bar_word=[z]*n))
bad_odd=lin(act(z,f[2]),f[2],1);assert boundary(bad_odd)!= {}
# Pin the literal source relation: the changed higher extension starts from this exact2cell.
old=json.load(open('campaign-code/theory420/integral-history/q8-cellular-bar-v1.json'));idx=next(j for j,r in enumerate(old['rows'])if r['kind']=='central-square');assert old['rows'][idx]['word']==[29,29]
# Actual rational decomposition, retaining the integral index instead of assuming direct splitting.
I=next(a for a in G if a not in[e,z]);J=next(a for a in G if rho[a]*rho[I]!=rho[I]*rho[a]);ambient=identity_matrix(QQ,8);chosen=[];blocks=[]
for v in ambient.columns():
 block=matrix(QQ,[v,rho[I]*v,rho[J]*v,rho[I]*rho[J]*v]).T
 if block.rank()!=4:continue
 if chosen and matrix(QQ,chosen+list(block.columns())).T.rank()!=len(chosen)+4:continue
 chosen+=list(block.columns());blocks.append(block)
 if len(chosen)==8:break
S=matrix(QQ,chosen).T;assert S.det()!=0
for A in rho.values():
 C=S.inverse()*A*S;assert C[:4,4:]==0 and C[4:,:4]==0
# Degree4/8 characteristic diagnostics retain order8, instead of reducing to cyclicsubgroups.
for u in range(8):
 v=5*u%8
 assert (-4*u)%8==(-4*v)%8 and (u*u)%8==(v*v)%8 and (6*u*u)%8==(6*v*v)%8
out=dict(schema='Theory422Q8CentralHigherExtension-v1',status='PASS-FORMAL-CENTRAL-EXTENSION-AND-RECEIVER-QUALIFICATION',automatic_promotions=0,root_adjudicated=False,source='2609.19560v1 weakcomparison/barmechanism; explicitcyclichigherattachmentlocallyreconstructed.',original_relation_index=idx,original_relation_word=[29,29],original_cell_count=len(old['rows']),degree2_to6_comparison=checks,actual_Q8_labels={'identity':e,'central':z,'i':I,'j':J},actual_rank8_quaternion_blocks=[[[str(x)for x in row]for row in B.rows()]for B in blocks],rational_basis_determinant=str(S.det()),integral_splitting_claim=False,characteristic_classes={'Euler8':'u² up to chosen orientation','Pontryagin1':'−4u','Pontryagin2':'6u²'},u_5u_same_saved_rank8_characteristic_data=True,proof='The literalcentral-square2cell hasbarimage[z|z]. Adjoining formalcyclic3cellwithboundary(z−1)e2 and4cellwithboundary(z+1)e3 givesexactnormalizedbarimages[z|z|z]and[z|z|z|z]; thealternatingnorm/differencecomplex continuesandallchainsquaresvanish through6. Thisisareusablealgebraiccandidateextension, notdiscoveryofmissingoriginalgeometricattachingmaps. Theactualrank8Q8rationalrepresentation splitsintotwoquaternionic4blocks. Ifu denotes theEuler/c2classofoneorientedfaithfulquaternionicblock, thenWhitneyformula yields e8=u²,p1=−4u,p2=6u². Theseareunchangedbyu↦5u, sofullrank8Euler/PontryaginclassesdonotrepairtheC4ambiguity.',hostile='Flippingonlythecentral3cellboundarytosumz+1 givesd2d3=2(1+z)e1, nonzeroinZ[Q8]; reject. Characteristicdatafromarationalblockcannotdeclareanintegralmarkedrank4summand.',remaining='Originalarithmetic272actualhigherattaching/syzygy/geometricorientationcomparison, rank4orientedperioddetectorororiginal4cellevaluation,totalH6,same-rank8full120 anddeRhammarkingsremain. TheformalcentralextensiondoesnotclosetheacceptedblindC4ambiguityquestion.')
(D/'q8-central-extension-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS literalcentralcell',idx,'barthrough6,rank8basisdet',S.det(),'u/5u diagnostic equality')
