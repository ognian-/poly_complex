"""Summable changed Markov tails and distinct form/operator multiplier guards."""
from sage.all import QQ,AA,NumberField,PolynomialRing,matrix,vector,RealIntervalField
from pathlib import Path
import argparse,json
D=Path(__file__).parent;R=RealIntervalField(200)
K=NumberField(PolynomialRing(QQ,'x').gen()**2-1609,'r',embedding=AA(1609).sqrt());r=K.gen()
Q=matrix(K,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]]);lp=(67+r)/150;lm=(67-r)/150;J=(Q-lm*matrix.identity(K,2))/(lp-lm);h=J*vector(K,[1,1]);P=matrix(K,2,2,lambda i,j:Q[i,j]*h[j]/(lp*h[i]));pmin=min(AA(x)for x in P.list());pmax=max(AA(x)for x in P.list());pi=vector(K,[P[1,0]/(P[0,1]+P[1,0]),P[0,1]/(P[0,1]+P[1,0])]);p0=min(pmin,*[AA(v)for v in pi]);lower=QQ(1)/4;assert p0>lower
enc=lambda x:[str(R(x).lower().exact_rational()),str(R(x).upper().exact_rational())]
def check(req):
 if set(req)!={'epsilon','tail_ratio','levels'}:raise ValueError('exact fields epsilon tail_ratio levels')
 if type(req['epsilon'])is not str or type(req['tail_ratio'])is not str:raise ValueError('rational strings')
 e=QQ(req['epsilon']);a=QQ(req['tail_ratio']);N=req['levels']
 if not 0<e<QQ(1)/16 or not 0<a<1 or type(N)is not int or not 1<=N<=30:raise ValueError('epsilon/ratio/levels guard')
 # Q_j=P+e*a^j*[1,-1] in each row, j>=1. Uniform likelihood bound from log(1+u).
 rows=[]
 for j in range(1,N+1):
  Pj=P+e*a**j*matrix(K,[[1,-1],[1,-1]])
  assert all(sum(Pj[i,k]for k in range(2))==1 for i in range(2)) and all(AA(x)>0 for x in Pj.list())
  rows.append({'level':j,'perturbation':str(e*a**j),'positive':True,'row_sums_one':True})
 S=2*e*a/(lower*(1-a));density_bound=R(S).exp()-1
 # PB level-k jump rates <= C*p0^-4k. Oscillation of sqrt density tail <= C*e*a^k.
 fr=a*a/lower**4;ar=a/lower**4
 return {'input':req,'actual_P':[[str(x)for x in row]for row in P.rows()],'lower_probability':'1/4','log_likelihood_absolute_bound':str(S),'uniform_RN_minus_one_bound':enc(density_bound),'form_series_ratio':str(fr),'operator_series_ratio':str(ar),'form_multiplier_sufficient':bool(fr<1),'generator_multiplier_sufficient':bool(ar<1),'form_geometric_sum':str(1/(1-fr))if fr<1 else None,'operator_geometric_sum':str(1/(1-ar))if ar<1 else None,'finite_checks':rows,'tail_continuation_changed_at_every_level':True,'automatic_promotions':0,'native_ports':0}
def main():
 pa=argparse.ArgumentParser();pa.add_argument('--request');pa.add_argument('--output');args=pa.parse_args()
 if args.request:
  out=check(json.loads(Path(args.request).read_text()));s=json.dumps(out,indent=2)+'\n'
  if args.output:Path(args.output).write_text(s)
  else:print(s)
  return
 rows=[check({'epsilon':e,'tail_ratio':a,'levels':12})for e,a in [('1/100','1/1024'),('1/1000','1/32'),('1/200','1/4')]]
 assert rows[0]['generator_multiplier_sufficient'] and rows[1]['form_multiplier_sufficient'] and not rows[1]['generator_multiplier_sufficient'] and not rows[2]['form_multiplier_sufficient']
 host=[]
 for req in [{'epsilon':'1','tail_ratio':'1/1024','levels':3},{'epsilon':'1/100','tail_ratio':'1','levels':3},{'epsilon':'1/100','tail_ratio':'1/32','levels':True}]:
  try:check(req);raise AssertionError('accepted')
  except ValueError as e:host.append({'input':req,'rejected':str(e)})
 out={'schema':'Theory400ChangedContinuation-v1','tests':[62,70,34,10],'changed_valid':rows,'hostile':host,'proof':'For every j>=1 perturb both row0 probabilities by +epsilon a^j,-epsilon a^j. Infinite likelihood ratios converge uniformly with log bound2sum epsilon a^j/p0. Adopted kernel/RN variational estimate gives norm resolvent O(epsilon). Geometric oscillation bounds supply stronger fixed-generator multiplier guards as described in primary-proofs.','domain_guard':'The multiplier tests preserve the fixed PB form/operator domains only under their displayed sufficient bounds; equality of transported Dom(A_epsilon) with Dom(A) is not inferred from norm resolvent or bounded relative forms. Failed sufficient series is not nonconvergence.','automatic_promotions':0}
 (D/'changed-continuation-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print([(r['form_multiplier_sufficient'],r['generator_multiplier_sufficient'])for r in rows])
if __name__=='__main__':main()
