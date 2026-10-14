"""Finite hierarchy heat squares on the actual chosen AF embedding."""
from fractions import Fraction as F
from pathlib import Path
import json,hashlib
D=Path(__file__).parent
source=D/'af-intertwining-v1.json';af=json.loads(source.read_bytes())
rows=[]
for stage in af['stages'][:3]:
 d=stage['cylinders'];q=stage['matrix_size'];ranks=[[b-a for a,b in r]for r in stage['diagonal_projection_intervals']]
 # The actual target trace of the cylinder products, not merely abstractrank.
 weights=[F(sum(r[i]for r in ranks),d*q)for i in range(d)]
 assert weights==[F(1,d)]*d
 tests=[]
 for values in [[F(i%3-1)for i in range(d)],[F(int(i==0))for i in range(d)]]:
  # Matrix-side finite conditional expectation coefficients use actualranktraces.
  for m in range(stage['depth']+1):
   dm=1 if m==0 else 4*3**(m-1);size=d//dm
   c=[sum(weights[j]*values[j]for j in range(i*size,(i+1)*size))/sum(weights[j]for j in range(i*size,(i+1)*size))for i in range(dm)]
   expected=[sum(values[i*size:(i+1)*size])/size for i in range(dm)]
   assert c==expected;tests.append(dict(depth=m,conditional_coefficients=list(map(str,c))))
 rows.append(dict(depth=stage['depth'],trace_weights=list(map(str,weights)),literal_conditional_trace_tests=tests))
out=dict(schema='Theory403AFBoundedHeatIntertwining-v1',automatic_promotions=0,source=dict(path=str(source),bytes=len(source.read_bytes()),sha256=hashlib.sha256(source.read_bytes()).hexdigest()),receiver='Chosen403simpleAFalgebra with itsnu trace, finite subalgebrasphi(C(X_n)), and GNS vonNeumann closure',finite_construction='For positivea_j and finiteN, G_A=sum_(j=0)^N a_j(I-E^A_j), G_X=sum_(j=0)^N a_j(I-E^X_j). E^A_j is the trace-preserving expectation onto the actual finitecommutative cylinder image. E^A_j phi=phi E^X_j, hence exp(-tG_A)phi=phi exp(-tG_X). Each is a bounded positive symmetric Markov generator.',checks=rows,unbounded_limit_hostile='If beta_N=sum_(j<=N)a_j tendsinfinity, any nonzero L2operator orthogonalto phi(C(X)) is killedby everyE^A_j and exp(-tG_A_N)v=exp(-t beta_N)v→0 for everyt>0. This cannot extendto a stronglycontinuous unbounded heatsemigroup on allL2(A) with valuev att0. Keepa finite bound, restrictto thecommutativeclosedsubspace, or supplyadditionalnoncommutativerefinenements.',guards=['Thefiniteheat ischosen tofit the actualembedding; originalscalarAF/PFheat andWork2clock are separate.','Noncentralembedding andtracialstate do notrepairthe F2action defect.','No actualgeometriccohomology orperiodoperator isidentified.'])
(D/'af-heat-adapter-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS actual projection trace coefficients and finite hierarchy heat square; infinite ambient limit rejected')
