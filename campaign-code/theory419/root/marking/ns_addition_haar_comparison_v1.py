"""Compare the actual algebraic addition factors to compact Haar projectors."""
from sage.all import matrix,QQ,ZZ,zero_matrix
from pathlib import Path
import json,gzip,hashlib
D=Path(__file__).parent
p=D/'ns-prym-addition-matrices-v1.json.gz';q=D/'ns-cellular-haar-matrices-v1.json.gz'
a=json.loads(gzip.decompress(p.read_bytes()));h=json.loads(gzip.decompress(q.read_bytes()))
A=matrix(QQ,a['total_addition']);Ai=A.inverse();E=matrix(QQ,a['pullback_polarization']);gens=matrix(QQ,a['kernel_generators']);assert(E*gens).denominator()==1
cumulative=[]
for rank,H in zip([2,10,26,50,98],h['H1_averages']):
 B=zero_matrix(QQ,98)
 for j in range(rank):B[j,j]=1
 P=A*B*Ai;actual=matrix(QQ,H);assert P==actual
 cumulative.append(dict(rank=rank,projector_denominator=int(P.denominator()),exact_original_haar_equality=True))
def pin(p):
 b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
out=dict(schema='Theory419AdditionHaarComparison-v1',status='PASS',automatic_promotions=0,inputs=[pin(p),pin(q),pin(Path(__file__))],cumulative_factors=cumulative,kernel_inside_polarization_kernel=True,interpretation='The algebraic addition-isogeny factor projections are exactly the prior actual compact Haar averages, in the same integral H1 basis. Its nontrivial finite kernel records the loss in replacing integral gluing by rational scale factors.',remaining='Positive period metrics, explicit factor equations and the original in-house geometric marking remain.')
(D/'ns-addition-haar-comparison-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(cumulative,indent=2))
