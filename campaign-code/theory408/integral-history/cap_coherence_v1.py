from sage.all import *
from pathlib import Path
from collections import defaultdict
import json
D=Path(__file__).parent;a=json.load(open('campaign-code/theory407/integral-history/whisker-sphere-v1.json'));b=json.load(open('campaign-code/theory406/integral-history/heisenberg-fan-aw-v1.json'));S={int(k):[tuple(x)for x in v]for k,v in a['simplices'].items()};bd={int(k):matrix(ZZ,v)for k,v in a['boundary_matrices'].items()};hs={0:matrix(ZZ,a['contraction_h0']),1:matrix(ZZ,a['contraction_h1'])};p0=matrix.zero(ZZ,len(S[0]));p0[0,:]=matrix(ZZ,1,len(S[0]),[1]*len(S[0]));ps={0:p0,1:matrix.zero(ZZ,len(S[1])),2:identity_matrix(ZZ,len(S[2]))-hs[1]*bd[2]}
def clean(c):return{k:int(v)for k,v in c.items()if v}
def plus(*cs):
 out=defaultdict(int)
 for c in cs:
  for k,v in c.items():out[k]+=v
 return clean(out)
def neg(c):return{k:-v for k,v in c.items()}
def boundary(c):
 out=defaultdict(int)
 for(a,i,b,j),v in c.items():
  if a:
   for h,x in enumerate(bd[a].column(i)):out[(a-1,h,b,j)]+=v*x
  if b:
   for h,x in enumerate(bd[b].column(j)):out[(a,i,b-1,h)]+=(-1)**a*v*x
 return clean(out)
def H(c):
 out=defaultdict(int)
 for(a,i,b,j),v in c.items():
  if a<2:
   for h,x in enumerate(hs[a].column(i)):out[(a+1,h,b,j)]+=v*x
  if b<2:
   for h,x in enumerate(ps[a].column(i)):
    if x:
     for k,z in enumerate(hs[b].column(j)):out[(a,h,b+1,k)]+=(-1)**a*v*x*z
 return clean(out)
old={tuple(r[:4]):r[4]for r in a['tensor_homotopy_H3']};caps=defaultdict(int)
for vm,sg in[([0,1,2,12],1),([9,10,11,13],-1)]:
 for term,v in zip(b['tensor_basis']['3'],b['homotopy_disk_h2']):
  if not v:continue
  aa,i,bb,j=term;si=tuple(vm[t]for t in b['simplicial_basis'][str(aa)][i]);sj=tuple(vm[t]for t in b['simplicial_basis'][str(bb)][j]);assert si==tuple(sorted(si))and sj==tuple(sorted(sj));caps[(aa,S[aa].index(si),bb,S[bb].index(sj))]+=sg*v
caps=clean(caps);res=plus(boundary(old),neg(boundary(caps)));assembled=plus(caps,H(res));assert boundary(assembled)==boundary(old)
diff=plus(assembled,neg(old));assert not boundary(diff);H4=H(diff);assert boundary(H4)==diff
enc=lambda c:[[*k,v]for k,v in sorted(c.items())]
out={'schema':'Theory408RetainedCapHomotopyComparison-v1','caps_h3':enc(caps),'assembled_h3':enc(assembled),'difference_h3':enc(diff),'comparison_h4':enc(H4),'counts':list(map(len,[caps,assembled,diff,H4])),'exact_identities':['d assembledH3=d oldH3=AWsphere-base⊗sphere-sphere⊗base','d H4=assembledH3-oldH3'],'proof':'Inject both chosen406diskH2 usingactualbottom/topfanvertexaddressesandorientations. Put assembled=C+H(dold-dC) foractual407tensorcontractionH. Projectionofdegree2residualvanishes, sodassembled=dold. Degree3projectionvanishes identicallybecauseS2tensorS2hasnoH3, henceH4=H(assembled-old)fillsdifferenceintegrally.','scope':'An explicit integral comparison-of-homotopies retains the old cap choices and the old whole-sphere choice; both pushed through160actualcharacteristicmaps.','guard':'The correctionH(dold-dC)neednotvanishoncapfactors. Therefore thisdoesnotyetprovea relativeextensionrestrictingliterallytochosenh2, nororiginalHeisenberg3cell prescribeddiagonal. A relativeband-supportedfiller is the nextproducer.','hostile':'DropH4 and the two retained H3 choices differ as chains; equalityincohomologyalonewouldforget construction choices.','automatic_promotions':0}
(D/'cap-coherence-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS retained cap comparison H4 counts',out['counts'])
