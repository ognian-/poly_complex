"""Finite exact Reiter witnesses for actual free-group boundary AF extension."""
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
import json,itertools
D=Path(__file__).parent;letters=(1,-1,2,-2)
def red(w):
 o=[]
 for a in w:
  if o and o[-1]==-a:o.pop()
  else:o.append(a)
 return tuple(o)
def prefixmeasure(w,N):return Counter({tuple(w[:j]):F(1,N)for j in range(N)})
def push(mu,g):
 out=Counter()
 for w,p in mu.items():out[red(g+w)]+=p
 return out
def l1(a,b):return sum(abs(a[k]-b[k])for k in a.keys()|b.keys())
def ray(seed,L):
 out=list(seed)
 while len(out)<L:
  out.append(next(a for a in letters if a!=-out[-1]))
 return tuple(out)
rows=[]
for N in (4,8,16):
 for seed in itertools.product(letters,repeat=3):
  if len(red(seed))<3:continue
  xi=ray(seed,N+8)
  for g in [(a,)for a in letters]+[(1,2),(1,2,-1),(-2,-1,2,1)]:
   xx=red(g+xi);defect=l1(prefixmeasure(xx,N),push(prefixmeasure(xi,N),g));bound=F(2*len(g),N)
   assert defect<=bound
   rows.append(dict(N=N,seed=seed,g=g,l1_defect=str(defect),upper=str(bound)))
# A boundary invariant probability would give mu(Ca)+mu(C-a)=1 for each generator,
# since a maps complement(C-a) bijectively ontoCa. Four cylinders also sum1.
contradiction='Summing the two generator equations gives sum_four_cylinders=2, whereas partition gives1.'
out=dict(schema='Theory424UnitalBoundaryAF-v1',status='PASS-EXACT-REITER-AND-WRITTEN-UNREALIZABLE-RETURN',receiver='B=C(boundary F2) tensor A_original; all9actualAFphases and45gradedfactors retained as constantsections',finite_AF_stage='At boundarydepthn>=1, C(cylinders_n) tensor A_m has4*3^(n-1) copiesof theactualfiniteAFstage A_m; bondingmaps split eachcylinder into3children.',action='F2acts by boundarylefttranslation andtriviallyon A_original. Prefixprobabilitiesm_N arecontinuous locallyconstant and haveuniforml1defect<=2|g|/N.',original_inclusion='a ->1tensor a isunital,injective,andequivariant fortrivialactiononoriginalA.',nonequivariant_return='Foranyboundaryprobabilitynu, E_nu(f tensora)=integral f dnu*a isunitalCP, fixesoriginalA, andretainsoriginalPFstate aftercomposition. It cannotbeF2-equivariant.',invariant_boundary_probability_impossible=contradiction,rows=rows,changed_inputs=len(rows),hostile='A finiteuniformboundarycylindermeasure isnot invariantunder generator cancellation; aninvariantstateon B would restricttoan invariantboundaryprobability, impossible.',source_mechanism='2610.01460 boundaryProb(F2) approximateequivariance, adaptedtoexplicitprefixReiterkernel onactualoriginalAFextension',remaining='OriginalunitalAFself-action, sourcefreeHminimalCantoraction,simplicity, equivariantstate-preservingreturn, originalPF/cable/clockactions andglobalbuildingcomparisons remain.',automatic_promotions=0,root_adjudicated=False,native_composable=False)
(D/'af-boundary-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS unitalAFboundary',len(rows))
