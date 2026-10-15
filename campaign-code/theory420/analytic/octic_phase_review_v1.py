from pathlib import Path
from itertools import product
from fractions import Fraction as Q
import json,hashlib
D=Path(__file__).parent
root=Path('campaign-code/theory420/root')
def pin(p):
 b=p.read_bytes();return dict(path=str(p),sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
def mul(A,B):return [[sum(a*b for a,b in zip(r,c))for c in zip(*B)]for r in A]
J=[[0,-1],[1,0]];I=[[1,0],[0,1]];rows=[]
# Pullback C -> zeta8 C sends line L_ab to L_a,b+1.
# Therefore the coefficient at L_ab becomes cos(pi*(a+b-1-j)/2).
co=lambda j,a,b:[1,0,-1,0][(a+b-j)%4]
for a,b in product(range(8),repeat=2):
 assert co(0,a,b-1)==co(1,a,b)
 assert co(1,a,b-1)==-co(0,a,b)
for e,h in product([-1,1],repeat=2):
 M=[[8*e,-8*h],[8*h,8*e]];N=[[Q(e,16),Q(h,16)],[-Q(h,16),Q(e,16)]]
 assert mul(M,N)==I and mul(J,M)==mul(M,J)
 # Target vectors are columns of N, not its rows.
 assert [N[0][0],N[1][0]]==[Q(e,16),-Q(h,16)]
 rows.append(M)
v2=json.load(open(root/'octic-phase-reduction-output-v2.json'))
assert sorted(rows)==sorted(x['comparison']for x in v2['finite_marking_candidates'])
out=dict(schema='Theory420IndependentOcticPhaseReview-v1',status='PASS-CORRECTED-V2',inputs=[pin(root/'octic-phase-reduction-output-v2.json'),pin(root/'octic-gram-marking-derivation-v2.md'),pin(D/'octic-gram-review-v1.json')],actual_pullback='C maps zeta8*C gives L_ab pullback L_a,b+1, hence D0 maps D1,D1 maps -D0. Actual v0,v1 have the same complex action.',matrix_form='[C0 C1]=[v0 v1]8[[epsilon,-eta],[eta,epsilon]]',correct_inverse='v0=(epsilon*C0-eta*C1)/16;v1=(eta*C0+epsilon*C1)/16',failure_found='Root phase v1 displayed inverse formula took rows of M_inverse as columns; reported and corrected in append-only root v2. Matrix inverse arrays were already correct.',remaining='Determine the two oriented signs, full24 integral/Pham normalization, saturation, special fibers and general reconstruction bounds.',independent_review_credit='Only phase/cup review; root implementation and common source evidence are not independent new discoveries.',automatic_promotions=0)
(D/'octic-phase-review-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(out['status'])
