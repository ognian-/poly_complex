"""Fresh source trace-power bound on the actual unequal-PF coherence block."""
from noncentral_entropy_v1 import *
import json
D=Path(__file__).parent;rows=[]
for i,j,eps,tt,power in [(0,40,QQ(1)/3,QQ(2),QQ(1)/2),(2,42,QQ(1)/4,QQ(3),QQ(1)/3)]:
 pp=AA(pi[i]);qq=AA(pi[j]);A=diagonal_matrix(AA,[pp,qq]);u=vector(AA,[AA(2).sqrt()/2]*2);b=A*u;B=b.column()*b.row();M=matrix(AA,[[pp,eps*(pp*qq).sqrt()],[eps*(pp*qq).sqrt(),qq]]);al=min(pp,qq);m=al*al*(1/pp+1/qq)
 assert min(((m/(al*al))*A*A-M).eigenvalues())>=0 and M*B!=B*M
 inc=sum(R(x)**power for x in(M+tt*B).eigenvalues())-sum(R(x)**power for x in M.eigenvalues());lower=R(m+tt*al*al)**power-R(m)**power;assert(inc-lower).lower()>0
 rows.append(dict(head_pair=[i,j],epsilon=str(eps),perturbation=str(tt),power=str(power),increment=str(inc),proved_lower=str(lower),strict_gap=str(inc-lower),matrix_order_guard=True,noncommuting=True))
out=dict(schema='Theory428ActualPFTracePower-v1',status='PASS',source=pin('../poly-assist/sources/arxiv/2609.28447/source/sections/06_supporting_proofs.tex'),source_anchor='lines61-88, correlated rank-one trace-power increment',rows=rows,proof='For b=A*u, ||u||=1, bb*<=A². If M<=(m/alpha²)A², then M+sbb*<=[(m+salpha²)/alpha²]A². For0<p<1, operator monotonicity of t^(p-1) reverses this order; pairing with b gives >=alpha²(m+salpha²)^(p-1). Integrating p*Tr[bb*(M+sbb*)^(p-1)] yields the scalar lower bound.',guard='This is an actual noncommuting PF-block positive regularization inequality. Adding rank-one mass is not a trace-preserving NPT variation, so it is not an entropy quotient derivative, MLSI lower bound or automatic Work2 metric comparison.',remaining='A trace-preserving or renormalized version with the actual quotient denominator would need a separate derivation; retain for regularization/domain comparison.',automatic_promotions=0)
(D/'trace-power-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS fresh source noncommuting PF trace-power adapter')
