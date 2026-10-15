from pathlib import Path
from collections import Counter
from fractions import Fraction as Q
import json,gzip,hashlib
D=Path(__file__).parent;source=Path('../poly-assist/sources/arxiv/2609.19560v1/source/main_arxiv.tex');source.read_text()
src=Path('campaign-code/theory400/integral-history/outer_fox_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('rows=[];chainchecks=0')],ns);G,rels,fox,mul,I,inv=[ns[k]for k in ['G','rels','fox','mul','I','inv']]
def clean(z):return Counter({k:v for k,v in z.items()if v})
def boundary(c):
 out=Counter()
 for (g,bar),v in c.items():
  n=len(bar)
  if n==0:continue
  out[(mul(g,bar[0]),bar[1:])]+=v
  for i in range(n-1):out[(g,bar[:i]+(mul(bar[i],bar[i+1]),)+bar[i+2:])]+=(-1)**(i+1)*v
  out[(g,bar[:-1])]+=(-1)**n*v
 return clean(out)
def contract(c):return clean(Counter({(I,(g,)+bar):v for(g,bar),v in c.items()}))
def add(a,b):
 c=a.copy()
 for k,v in b.items():c[k]+=v
 return clean(c)
def scale(g,c):return clean(Counter({(mul(g,h),bar):v for(h,bar),v in c.items()}))
rows=[]
for j,r in enumerate(rels):
 f=fox(r,G)[1];d1=Counter()
 for i,c in enumerate(f):
  for g,v in c.items():d1[(g,(G[i],))]+=v
 d1=clean(d1);phi=contract(d1);assert boundary(phi)==d1
 # Comparison recursion uses onlyaddition/unitcoefficients and worksintegrally.
 rows.append({'original_relation':j,'bar2_terms':[[list(map(str,g)),[list(map(str,h))for h in bs],v]for(g,bs),v in sorted(phi.items())],'exact_chain_square':True})
# Actualchangedtranslatedcoefficients: forallthreeretainedoriginalgenerators.
for g in G[:3]:
 for row in rows:
  c=Counter({(tuple(map(Q,h)),tuple(tuple(map(Q,z))for z in bs)):v for h,bs,v in row['bar2_terms']});assert boundary(scale(g,c))==scale(g,boundary(c))
# Weakcontractionidentity holds onbarpositive degrees; it is notZGlinear.
checks=0
for g in G[:4]:
 for h in G[4:8]:
  for k in G[8:12]:
   c=Counter({(g,(h,k)):1});assert add(boundary(contract(c)),contract(boundary(c)))==c;checks+=1
c=Counter({(I,(G[1],)):1});hostile=contract(scale(G[0],c))!=scale(G[0],contract(c));assert hostile
out={'schema':'Theory417OriginalQ8CellularBarComparison-v1','status':'PASS','automatic_promotions':0,'source':{'path':str(source),'sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'lines':[496,531]},'source_assumption_adapter':'The paper statesK-linearweakselfhomotopies forfieldalgebras. Here theexplicitfreeZ[N] barresolution andZ-linearcontraction useintegercoefficients only; chainidentities are reconstructed, not inferredbyfieldbasechange.','original31_face_comparison':rows,'translated_chain_square_checks':93,'weak_contraction_checks':checks,'formula':'Phi1(e_i)=[g_i];Phi2(r)=s(Phi1(Fox(r))), withs(g[h1|...|hn])=[g|h1|...|hn] on theunnormalizedbarcomplex. ExtendPhi onfreegenerators Z[N]-linearly; do notextends itselflinearly overZ[N].','hostile_contraction_is_not_group_ring_linear':hostile,'next_use':'Transport actual417 pairH1 diskchains throughPhi2 and comparewithbarQ8twistedclasses, retaining coefficientmodule andbasepointtracks.','remaining':'Inversebar-to-cellularmap/SDR, normalizeddegeneracyprojection andfullperiodicQ8totalcomplexhigherhomotopies remain. ContractibilityofuniversalcoverdoesnotkillnonzeroQ8groupcohomologywithactualE8coefficients.'}
(D/'q8-bar-comparison-v1.json.gz').write_bytes(gzip.compress((json.dumps(out)+'\n').encode(),mtime=0));print('PASS actual31cellularbarfaces;93translatedchainsquares;weakcontractionguard',flush=True)
