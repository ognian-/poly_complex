from pathlib import Path
from itertools import combinations,product
from collections import defaultdict
import json,gzip
D=Path(__file__).parent
words=[''.join('A'if i in c else'B'for i in range(7))for c in combinations(range(7),3)];root=0
# Literalhistory arrows map kthA/kthB positions, retaining allletterlabels.
def arrow(w,v):
 out=[]
 for i,a in enumerate(w):k=w[:i].count(a);out.append([j for j,b in enumerate(v)if b==a][k])
 return out
arrows={(i,j):arrow(a,b)for i,a in enumerate(words)for j,b in enumerate(words)}
for i,j,k in product(range(35),repeat=3):assert [arrows[j,k][x]for x in arrows[i,j]]==arrows[i,k]
def bd(c):
 o=defaultdict(int)
 for i in range(len(c)):
  a=c[:i]+c[i+1:]
  if not any(x==y for x,y in zip(a,a[1:])):o[a]+=(-1)**i
 return {k:v for k,v in o.items()if v}
def h(c):return {}if c and c[0]==0 else{(0,)+c:1}
def add(a,b):
 out=defaultdict(int,a)
 for k,v in b.items():out[k]+=v
 return{k:v for k,v in out.items()if v}
checks=0
for n in range(3):
 for c in product(range(35),repeat=n+1):
  if any(x==y for x,y in zip(c,c[1:])):continue
  lhs={}
  for a,v in h(c).items():lhs=add(lhs,{b:v*w for b,w in bd(a).items()})
  for a,v in bd(c).items():lhs=add(lhs,{b:v*w for b,w in h(a).items()})
  assert lhs=={c:1};checks+=1
# Theemptyaugmentationgenerator iscontractedtoroot; normalizedbardegrees>0areacyclic.
old=json.load(open('campaign-code/theory397/integral-history/s-integer-original31-relators-v1.json'));bock=json.load(open('campaign-code/theory397/root/sl2-bockstein-v1.json'))
(D/'history-action-arithmetic-product-v1.json').write_text(json.dumps(dict(schema='Theory398HistoryActionArithmeticProduct-v1',histories=words,arrows=[{'source':i,'target':j,'position_permutation':p}for(i,j),p in arrows.items()],all42875_composition_checks=True,normalized_augmented_bar_contraction_checks=checks,contraction='h[v0|...|vn]=[root|v0|...|vn], withadjacentduplicatesdegenerateandh(empty)=[root]. dh+hd=idontheaugmentedcomplex.',arithmetic_product='Objectsarethe35literalhistories; arrows(w,n,v)carrynintheactualprincipal5kernelN. Compose(w,n,v),(v,m,u)to(w,mn,u). ProjectiontoBNandsectionatrootareequivalences. Retainall22generatorsand31literalrelatorsateachobject,withhistoryarrowsconjugatingidenticalgenerators. HenceC(N)tensorC(pairhistory)hasanexplicitintegralSDRtoC(N).',actual31_relators=[r['amalgam_relator']for r in old['relators']],cup_comparison='UseAlexanderWhitneyonthenerveandtheactualsavedNcellulardiagonal. Projectionandrootsectionarestrictfunctors, hencepreservecupincohomology; theknownmod5Bockstein/cupimageandninefreeH2directionsareretained. Contractingthehistoryfactoraloneiscup-compatibleuptotheexplicitstandardbarhomotopy.',observer='Historylabelisfullyretainedandequivariantlytransportedbytheliteralpositionpermutation; itisnotaninvariantidentificationofdistinctterminalhistories.',guards=['NewhistoryarrowsandproductNisotropyareexplicitreceiverchanges','AplainpairgroupoidwouldkillH1; theNisotropyisessential','ThisdoesnotprovideoriginalrecorderG4/G5wordsororiginalphysicaltime','NoNactiononoriginalnativehardwareisclaimed'],Conduche_guard='Projection N times Pair35 to N has 35 lifts of every two-factorization, one for each intermediate history. Thus this equivalence is not discrete Conduche. Restricting to the root discards the other history objects.',automatic_promotions=0),indent=2)+'\n');print('historypair35,arrows1225,compositions42875;barcontraction',checks,flush=True)
