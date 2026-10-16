"""Original Gamma GEM fractional tail certificate and finite-prefix rejection obstruction."""
from sage.all import *
from pathlib import Path
import json,sys
D=Path(__file__).parent;R=RealBallField(160)
def certificate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','u','moment','tail_threshold','error_budget'} or z['schema']!='Theory421GEMTailRequest-v1' or z['receiver']!='original-Gamma-GEM-external-iid':raise ValueError('exact original iid receiver required')
 a,q,h,delta=[QQ(z[k])for k in ['u','moment','tail_threshold','error_budget']];a/=2
 if not 0<a<=8 or not 0<q<QQ(1)/2 or not 0<h<=16 or not 0<delta<1:raise ValueError('positive alpha, threshold, error and moment strictly below1/2 required')
 c=R(q+1).gamma()*a/q*R(QQ(3)/4)**q*R(1-2*q).gamma();ratio=a/(a+q);n=0
 while (c*R(ratio)**n/R(h)**q).upper()>delta:
  n+=1
  if n>10000:raise ValueError('work budget')
 bound=c*R(ratio)**n/R(h)**q
 return dict(schema='Theory421GEMTailOutput-v1',status='PASS',request=z,terms=n,tail_probability_upper=str(QQ(bound.upper())),moment_constant=str(c),ratio=str(ratio),formula='P(Z-Z_n>h)<=Gamma(1+q)*(alpha/q)*b^q*Gamma(1-2q)*(alpha/(alpha+q))^n/h^q',conditional_rejection='If certified finite_Zn_upper+h is below Gamma(a_selection) quantile(selection_uniform_lower), REJECT is valid off an event of UNCONDITIONAL probability at most error_budget. This is not a posterior/conditional error bound for the selected prefix.',iid_guard='One external iid tape and actual disjoint fair recorder allocation are necessary; deterministic prefixes alone give no probability.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':
 if len(sys.argv)>1:
  try:print(json.dumps(certificate(json.load(open(sys.argv[1]))),indent=2))
  except(ValueError,KeyError,TypeError)as e:print(json.dumps(dict(status='REJECT',reason=str(e))));sys.exit(2)
 else:
  base=dict(schema='Theory421GEMTailRequest-v1',receiver='original-Gamma-GEM-external-iid',u='3',moment='1/4',tail_threshold='1/10',error_budget='1/1000')
  rows=[certificate(base),certificate(dict(base,u='5/2',moment='1/3')),certificate(dict(base,tail_threshold='1/100',error_budget='1/1000000'))]
  hostile=[]
  for ch in [dict(moment='1/2'),dict(moment='0'),dict(receiver='deterministic-tape'),dict(error_budget='0')]:
   try:certificate(dict(base,**ch))
   except ValueError as e:hostile.append(str(e))
  assert len(hostile)==4
  out=dict(schema='Theory421GEMStoppingChecks-v1',status='PASS',rows=rows,hostiles=hostile,derivation=['For 0<q<1, (sum x_i)^q<=sum x_i^q.','G independent, E G^q=Gamma(alpha+q)/Gamma(alpha); E X^q=b^q Gamma(1-2q), finite iff q<1/2.','For GEM(alpha), E p_i^q=Gamma(1+q)Gamma(alpha+1)/Gamma(alpha+q+1) times r^(i-1), r=alpha/(alpha+q). Summing i>n gives the stated C*r^n.','Monotone convergence and Markov give the bound. Each error is unconditional; optional repeated probes require an allocated summable budget.'],exact_rejection_obstruction='Every finite recorder cylinder fixes only finitely many bits in finitely many marks. A later unqueried mark X=b/E^2 has unbounded support, and its stick weight is strictly positive. On a positive-measure subcylinder G and that weight are bounded below, so that mark makes Z exceed any finite Gamma threshold with positive probability. Thus no nonempty finite cylinder can be a zero-error REJECT certificate. This excludes exact almost-sure finite stopping for BOTH outcomes through only these raw prefixes whenever rejection probability is positive; one-sided ACCEPT remains possible.',positive_rejection_probability='P(a,Z)<1 almost surely because Z finite almost surely (the fractional moment bound gives convergence) and Gamma CDF strictly below1 at finite values; hence E[1-P(a,Z)]>0.',remaining='A bounded-error two-sided wrapper must allocate finite-prefix arithmetic and multiple-testing error, implement the recorder cost and retain physical iid/clock and original observer maps. No deterministic all-continuation upper bound follows.',automatic_promotions=0,native_composable=False)
  (D/'gem-stopping-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS Gamma GEM tail certificates', [r['terms']for r in rows])
