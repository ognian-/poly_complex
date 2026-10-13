from pathlib import Path
from itertools import product,combinations
import json,gzip,sys,hashlib
from sage.all import QQ,PolynomialRing
D=Path(__file__).parent;sys.path.insert(0,'apoly');import theory348_metric as C
P=PolynomialRing(QQ,'t');t=P.gen();r=json.load(gzip.open(D/'work2-winner-event-v1.json.gz','rt'));u=[P(x)(1157)for x in r['winner_full324_unscaled']];old={C.cells._decode(3,i):v for i,v in enumerate(u)}
fine={}
for o in product(range(6),repeat=4):
 for axes in combinations(range(4),3):fine[o,axes]=old[tuple(x//2 for x in o),axes]if all(o[a]%2 for a in axes)else QQ(0)
assert len(fine)==5184;assert sum(v*v for v in fine.values())==2*sum(v*v for v in u)
root=json.load(open('campaign-code/theory394/root/experiments/binary-periodic-refinement-v1.json'));M=json.load(open('campaign-code/theory393/root/experiments/double-periodic-cup-v1.json'))['full_marked_comparison']['columns'];periods=[]
for j,row in enumerate(root['old_marks']):
 before=sum(u[i]*QQ(M[i][j])for i in range(324));after=sum(v*fine[tuple(o),tuple(aa)]for o,aa,v in row['fine_chain']);assert before==after;periods.append(str(before))
out=dict(schema='Theory394ActualMarkedCochainRefinement-v1',tests=[7,16,46,55],receiver='Actual original t=1157 Work2 winner 324 rational degree3 cochain coordinates transported by monotone-collapse pullback to5184 fine periodic6 degree3 cells; all85 marked chains use root integral subdivision.',all85_periods=periods,periods_exactly_preserved=True,fine_coordinate_count=5184,coarse_flat_norm_squared=str(sum(v*v for v in u)),fine_flat_norm_squared=str(sum(v*v for v in fine.values())),cochain_gram_scale='2^(4-k), hence2 in degree3',chain_gram_scale='2^k, hence8 in degree3',proof='Each old k-cell has2^(4-k) nonzero fine p-preimages, from the inactive vertex coordinates; active edges must be odd. These preimages are disjoint. Thus pp^t=2^(4-k)I on cochains. Pairing p*u with sz equals pairing u with psz=u with z, and all85 columns are checked explicitly.',guards=['Flat chain Gram scale8 and cochain Gram scale2 are different variances.','Anisotropic Work2 weights are tied to original coordinate addresses; no replacement by a uniform fine metric.','The original95 geometric functions and physical density are not supplied by cellular refinement.','Root supplies subdivision and its85 marks, with zero duplicate producer credit here.'],automatic_promotions=0)
(D/'marked-cochain-refinement-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('all85 pairings and cochain Gram2 checked')
