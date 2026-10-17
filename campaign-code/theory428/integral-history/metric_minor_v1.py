"""Exact source principal-minor lower bound on actual original metric receivers."""
from sage.all import *
from pathlib import Path
from itertools import combinations
import json,sys
D=Path(__file__).resolve().parent;R=D.parents[2]
def source_inequality(G,weights,B):
 if not G.is_symmetric()or not G.is_positive_definite()or any(v<=0 for v in weights):raise ValueError('positive definite symmetric Gram and positive weights required')
 k=G.nrows();W=diagonal_matrix(weights);Delta=(identity_matrix(QQ,k)+W*G).det();lhs=B.T*(W.inverse()+G).inverse()*B;num=zero_matrix(QQ,B.ncols());theta=vector(QQ,k);rows=[]
 for n in range(1,k+1):
  for S in combinations(range(k),n):
   GS=G.matrix_from_rows_and_columns(S,S);BS=B.matrix_from_rows(S);mass=prod(weights[i]for i in S)*GS.det();part=BS.T*GS.inverse()*BS;assigned=min(S);single=B.row(assigned).column()*B.row(assigned).row()/G[assigned,assigned]
   assert (part-single).is_positive_semidefinite();num+=mass*part;theta[assigned]+=mass;rows.append(dict(subset=list(S),mass=str(mass),assigned_to=assigned))
 assert num==Delta*lhs;theta/=Delta-1;assert sum(theta)==1
 lower=(1-1/Delta)*sum((theta[i]*(B.row(i).column()*B.row(i).row())/G[i,i]for i in range(k)),zero_matrix(QQ,B.ncols()));assert(lhs-lower).is_positive_semidefinite()
 return dict(det_I_DG=str(Delta),weights=list(map(str,weights)),theta=list(map(str,theta)),principal_minors=rows,lhs=[list(map(str,r))for r in lhs],lower=[list(map(str,r))for r in lower],exact_identity=True,Loewner_residual_PSD=True)
def receiver(name):
 if name=='actual-Work2-new-phase-Jacobian':
  p=json.load(open(D/'work2-two-parameter-output-v1.json'));P=PolynomialRing(QQ,names=('a','b'));a,b=P.gens();fs=list(map(P,p['scaled324']));J=matrix(QQ,[[f.monomial_coefficient(a),f.monomial_coefficient(b)]for f in fs]);G=J.T*J;return G,identity_matrix(QQ,2),'Jacobian of all324 scaled originalcochains with originalweighted norm; exactrank2 phase.'
 if name=='actual-Q8-original-T4-pullback':
  p=json.load(open(R/'campaign-code/theory427/integral-history/original-q8-map-output-v1.json'));return matrix(QQ,p['rows'][0]['metric']),identity_matrix(QQ,4),'Retained Q8 averagedmetric pulledback through actualU→T8; not originalWork2metric.'
 raise ValueError('unknown actual receiver')
def execute(q):
 if type(q)is not dict or set(q)!={'schema','receiver','weights','claim'}or q['schema']!='Theory428MetricMinorRequest-v1'or q['claim']!='guarded-Schur-lower-bound':raise ValueError('exact schema claim')
 G,B,scope=receiver(q['receiver']);w=q['weights']
 if type(w)is not list or len(w)!=G.nrows()or any(type(v)is not int or not 1<=v<=100 for v in w):raise ValueError('positive bounded integer weights of actual Gram dimension')
 out=source_inequality(G,list(map(QQ,w)),B);n=G.nrows();C=matrix(QQ,n+2,n+2,lambda i,j:0 if i==j else 1 if i==0 or j==0 else(G[i-2,i-2]if j==1 else G[j-2,j-2]if i==1 else G[i-2,i-2]+G[j-2,j-2]-2*G[i-2,j-2]))
 assert C.det()==(-1)**(n+1)*2**n*G.det()
 return dict(status='PASS',receiver=q['receiver'],scope=scope,Gram=[list(map(str,r))for r in G],Gram_det=str(G.det()),Cayley_Menger_det=str(C.det()),source_lower_bound=out,native_composable=False,automatic_promotions=0)
if len(sys.argv)==2:
 try:
  def pairs(xs):
   d={}
   for k,v in xs:
    if k in d:raise ValueError('duplicate key')
    d[k]=v
   return d
  raw=Path(sys.argv[1]).read_bytes()
  if len(raw)>4096:raise ValueError('size cap')
  q=json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('nonfinite')));out=execute(q)
 except(ValueError,KeyError,TypeError,OSError)as e:out=dict(status='REFUSED',reason=str(e),automatic_promotions=0)
 print(json.dumps(out));raise SystemExit
rows=[]
for name,w in [('actual-Work2-new-phase-Jacobian',[1,2]),('actual-Work2-new-phase-Jacobian',[3,5]),('actual-Q8-original-T4-pullback',[1,2,3,4]),('actual-Q8-original-T4-pullback',[2,3,5,7])]:rows.append(execute(dict(schema='Theory428MetricMinorRequest-v1',receiver=name,weights=w,claim='guarded-Schur-lower-bound')))
(D/'metric-minor-output-v1.json').write_text(json.dumps(dict(schema='Theory428ActualMetricPrincipalMinor-v1',status='PASS',source='2609.20517v1 lemma matrix-inequality lines623-674',rows=rows,guard='No endpoint-curvature graph realization, C49 marking, geometric Jacobian or metric equality is inferred; actualGram and supplied positive weights are retained.',automatic_promotions=0),indent=2)+'\n');print('PASS4actualmetricminorinstances',flush=True)
