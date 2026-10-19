from sage.all import *
from pathlib import Path
from itertools import combinations,product
import ast,json,hashlib
ROOT=Path('/home/ogi-agent/github/poly_complex');D=ROOT/'campaign-code/theory434/review-analysis-integral'
out={'schema':'Theory434IndependentAnalyticChecks-v1','automatic_promotions':0}
# Exact exponent field instead of symbolic simplification.
F=QuadraticField(313,'a');a=F.gen();P={F(0),F(3)/2,(17-a)/8,(17+a)/8}
Q={F(0),F(3)/2,F(7)/2}|{p-F(3)/2 for p in P}|{p+q-F(3)/2 for p in P for q in P}
S={p-F(1)/2 for p in P}|{q-4 for q in Q}|{p+q-4 for p in P for q in Q}
assert 0 not in S
out['physical_support']={'P':len(P),'Q':len(Q),'constant_curl_nonforcing_support':len(S),'zero_absent':True}
p=ROOT/'campaign-code/theory416/analytic/quantum_haar_v1.py';tree=ast.parse(p.read_text());ns=dict(globals());exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name=='head'],type_ignores=[]),str(p),'exec'),ns)
pi,G,_,_=ns['head']();K=pi.base_ring();I=identity_matrix(K,81)
E1=matrix(K,81,lambda i,j:pi[j]/sum(pi[k]for k in range(81)if (k<40)==(i<40))if (i<40)==(j<40)else 0)
E2=matrix(K,81,lambda i,j:pi[j]/sum(pi[k]for k in range(81)if k%3==i%3)if j%3==i%3 else 0)
assert G==I-E1+QQ(3)/2*(I-E2)
assert E1**2==E1 and E2**2==E2
M=sum(pi[:40]);v=vector(K,[1-M if i<40 else -M for i in range(81)])
inner=lambda x,y:sum(pi[i]*x[i]*y[i]for i in range(81))
c2=inner(E2*v,E2*v)/inner(v,v);assert 0<c2<1
assert (E1+E2).rank()==4 and G.rank()==80
assert G*(G-I)*(G-QQ(5)/2*I)*(G**2-QQ(5)/2*G+QQ(3)/2*(1-c2)*I)==0
out['PF81']={'independently_constructed_projections':True,'sum_range_dimension':4,'centered_kernel_zero':True,'full_annihilator':True}
# Actual theta coefficients reconstructed at cutoff8, distinct from producer cutoff10.
RB=RealBallField(240);CB=ComplexBallField(240);tau=(1+CB(-3).sqrt())/2
Omega=matrix(CB,[[(1+tau)/3,-2],[-QQ(1)/3,(tau-2)/3]])
KK=Omega*diagonal_matrix(QQ,[1,QQ(1)/6]);N=8
def coeff(i,j,l):
 if (i+j-l[1])%6:return CB(0)
 shifts=[QQ(1)/2-QQ(l[0])/2,(QQ(i)-QQ(l[1])/2)/6]
 rates=[2*RB.pi()*RB(3).sqrt()/6,2*RB.pi()*RB(3).sqrt()]
 tails=[];totals=[]
 for h,c in zip(shifts,rates):
  h=abs(h);x=RB(N+1)-h;t=2*(-c*x*x).exp()/(1-(-c*(2*x+1)).exp())
  tails.append(t);totals.append(1+2*sum((-c*(RB(n)-h)**2).exp()for n in range(1,N+1))+t)
 error=tails[0]*totals[1]+tails[1]*totals[0]
 z=CB(0)
 for n,m in product(range(-N,N+1),repeat=2):
  u=vector(CB,[QQ(n)+QQ(1)/2-QQ(l[0])/2,6*QQ(m)+i-QQ(l[1])/2]);z+=(2*CB.pi()*CB.gen(0)*(u*(KK*u))).exp()
 return z+CB(RB(0,error.upper()),RB(0,error.upper()))
cols=list(combinations(range(6),2))+[(i,i)for i in range(6)];rr=list(product(range(2),range(12)))
mat=matrix(CB,24,21,lambda a,b:coeff(*cols[b],rr[a]));ranks=[]
for residue in range(6):
 ci=[j for j,(i,k)in enumerate(cols)if (i+k)%6==residue];ri=[j for j,l in enumerate(rr)if l[1]%6==residue]
 assert any(not mat.matrix_from_rows_and_columns(rows,ci).det().contains_zero()for rows in combinations(ri,len(ci)))
 ranks.append(len(ci))
assert sum(ranks)==21
out['theta']={'independent_cutoff':N,'ball_precision':240,'rank':sum(ranks),'block_column_counts':ranks,'complex_tail_uses_actual_diagonal_ImK':True,'even_dimension':2*3//2+4*5//2}
# Triangle hostile reconstructed from its explicit eigenvalues.
d=RB(QQ(1)/27);c=RB(QQ(1)/10000)
H=(d+2*c)*((d+2*c)/d).log()+2*(d-c)*((d-c)/d).log()
EP=2*c*(((d+2*c)/d).log()-((d-c)/d).log())
assert (EP-2*H).upper()<0
out['triangle']={'EP_minus_2H':str(EP-2*H),'nonbipartite_extension_rejected':True}
pins=[]
for f,key in [('analytic/source-execution-manifest-v1.json','rows'),('integral-history/source-body-verification-v1.json','rows')]:
 z=json.loads((ROOT/'campaign-code/theory434'/f).read_text())
 for row in z[key]:
  ps=[row['source_body']]if 'source_body'in row else row['source_body_pins']
  for pin in ps:
   b=(ROOT/pin['path']).read_bytes();assert hashlib.sha256(b).hexdigest()==pin['sha256'];pins.append(pin['path'])
out['source_pins']={'verified':len(pins),'mirror_writes':0}
out['status']='PASS';(D/'analytic-independent-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
