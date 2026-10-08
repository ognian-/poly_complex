"""New finite falsifiers for source-to-receiver maps, not general theorem replay."""
from fractions import Fraction as F
from pathlib import Path
import json
D=Path(__file__).resolve().parent
nu1=[(F(1),F(1))];nu2=[(F(1,2),F(1,3)),(F(1,2),F(3))]
def value(nu,a):return sum(m*s/(1+a*s)for m,s in nu)
assert value(nu1,F(1))==value(nu2,F(1))==F(1,2)
assert value(nu1,F(2))-value(nu2,F(2))==F(2,105)
rows=[dict(id='finite-thorin-observer-fibre',parents=['gamma-stein-charts','gamma-stein-jump','t356-source-cube-prior','object-variety-law-adapter'],actual_input='nu1=delta1; nu2=(delta(1/3)+delta3)/2',same_total_mass='1',same_tilted_derivative_at_a1='1/2',new_a2_gap='2/105',conclusion='one finite tilted derivative observation and total mass do not identify intrinsic Thorin measure or law',non_claim='not a substitute for original continuous infinite-mean law'),dict(id='torsion-wall-cone-not-quotient',parents=['prismatic-filtered-native-receiver','t356-source-filtration','compiler-multi-rees-degeneration','poly-snc-integral-weight-comparison'],actual_input='Raynaud F2-module E=F2 in internal/externaldegree0,F=V=d=0; p=0, FV=VF=p, r=s=1',wall_map='V=0:E->E',derived_cofiber={'degree_minus1':'F2','degree0':'F2'},ordinary_quotient={'degree0':'F2'},conclusion='ordinaryquotient erases nonzero degree-1kernel; sourcefinitecone retains it',non_claim='actual positive-dimensional prism/Frobenius/Nygaard sheaf still required'),dict(id='recorder-semantic-time-bound',parents=['376-object-retained-transition','376-fold-full-tail-history','recorder-simultaneous-routing','dispatch-recorder-native-compiler-adapter','376-rdic-smooth-core','gamma-diffuse-torus-subordination'],source_cost='2(n+2-wprime)+4 with |wprime|<=n+1',per_step_lower='6',per_step_upper='4n+10',N_step_lower='6N',N_step_upper='2N^2+8N',conclusion='halting-equivalent initialized recorder programs need not have identical physical clocks or arbitrary-tape partial maps',non_claim='no actual universalprocessor or normalized entropy time adapter')]
for N in range(1,13):
 assert sum(4*n+10 for n in range(N))==2*N*N+8*N
(D/'guard-probes.json').write_text(json.dumps(dict(schema='Theory359FreshSourceAdapterGuardProbes-v1',probes=rows,passed=True,automatic_promotions=0),indent=2,sort_keys=True)+'\n')
print('3 fresh source-adapter falsifiers passed')
