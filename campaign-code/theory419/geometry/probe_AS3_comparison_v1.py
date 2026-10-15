from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;as3=json.load(open('campaign-code/theory418/integral/as3-mod9-fv-v1.json'));print(as3.keys(),flush=True)
F=matrix(GF(3),as3['Fmod9']);V=matrix(GF(3),as3['Vmod9']);deck=json.load(open('campaign-code/theory419/integral-history/as3-deck-v1.json'));T9=matrix(Zmod(9),deck['rows'][-1]['deck_mod9']);T=T9.change_ring(GF(3));I=identity_matrix(GF(3),6);assert T9*T9+T9+1==0
rows=[]
for rec in json.load(open(D/'hyperelliptic-precision-output-v1.json'))['rows']:
 g=rec['genus'];B=matrix(GF(3),rec['F_mod81']);C=matrix(GF(3),rec['V_mod81']);n=2*g;cols=[]
 for i in range(n):
  for j in range(6):
   X=matrix(GF(3),n,6);X[i,j]=1;cols.append(vector(GF(3),(X*F-B*X).list()+(X*V-C*X).list()+(X*(T-I)).list()))
 # matrix list() contains entries, explicit list() is flat in Sage.
 A=matrix(GF(3),cols).transpose();H=A.right_kernel();bs=[matrix(GF(3),n,6,v)for v in H.basis()]
 ranks=[b.rank()for b in bs];assert bs
 # Every mod9 deck invariant lift X obeys 3X=X(1+T+T²)=0,
 # hence its reduction modulo3 is zero. Nonzero mod3 solutions cannot lift.
 rows.append(dict(target_genus=g,source='AS3 original sixbasis',target='Original A5/J7 Cech lattice',Hom_FV_deck_invariant_mod3_dimension=H.dimension(),basis=[list(map(int,b.list()))for b in bs],basis_ranks=ranks,nonzero_mod3_maps_have_no_deck_invariant_mod9_lift=True))
(D/'AS3-comparison-output-v1.json').write_text(json.dumps(dict(schema='Theory419AS3OriginalCechComparison-v1',status='PASS',automatic_promotions=0,rows=rows,proof='For a map X into any free Z/9 module with trivial deck action, XT=X implies3X=X(1+T+T²)=0. Consequently X reduces tozero mod3. The actual source norm identity is independently checked in the peer deck packet. Thus every nonzero mod3 solution displayed here is obstructed at the next coefficient length.',remaining='Nontrivial target deck action, nonequivariant correspondences, actual geometric quotient/Hermitian maps, filtered/PD/Nygaard and solid interfaces remain. This does not assert all maps between the underlying isocrystals vanish.'),indent=2,default=int)+'\n');print('PASS',[(r['target_genus'],r['Hom_FV_deck_invariant_mod3_dimension'])for r in rows])
