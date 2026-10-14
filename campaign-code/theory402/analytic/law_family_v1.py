"""Guarded Gamma-power GGC laws and requested-error original-law budgets.

Run with the repository Sage wrapper; --request consumes a JSON budget request.
This is a separately callable mathematical evaluator, not a native sampler.
"""
from sage.all import QQ, RealIntervalField
from pathlib import Path
import argparse, hashlib, json
D=Path(__file__).parent
R=RealIntervalField(240)
def enc(x):
 x=R(x); return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
def rational(x):
 if type(x) is not str or len(x)>100 or not x or any(c not in '-/0123456789' for c in x):
  raise ValueError('literal rational string required')
 return QQ(x)
def family(alpha,k,r,b,p):
 vals=[rational(x) for x in (alpha,k,r,b,p)];a,k,r,b,p=vals
 if min(vals)<=0 or p>=min(1,k/r):raise ValueError('positive parameters and 0<p<min(1,k/r)')
 moment=R(b)**p*R(p+1).gamma()*R(k-r*p).gamma()/R(k).gamma()
 q=a/(a+p);bound=a/p*moment
 return {'parameters':list(map(str,vals)),'jump_moment':enc(moment),'perpetuity_p_moment_upper':enc(bound),
  'contraction_moment':str(q),'jump_Mellin_strip':[str(QQ(0)),str(1+k/r)],
  'perpetuity_Mellin_strip':[str(1-a),str(1+k/r)],
  'jump_Fox_H':{'prefactor':str(1/b)+' / Gamma('+str(k)+')','argument':'x/('+str(b)+')',
   'upper':[[str(1-k-r),str(r)]],'lower':[['0','1']],'indices':'H_1,1^1,1'},
  'whole_perpetuity_Fox_H_identity_claimed':False}
def budget(req):
 if set(req)!={'accuracy','failure_probability','legs'}:raise ValueError('exact request fields')
 e=rational(req['accuracy']);p=rational(req['failure_probability']);legs=req['legs']
 if not 0<e<=QQ(1)/10 or not 0<p<=QQ(1)/10 or type(legs)is not int or legs not in (1,2):raise ValueError('bounded positive errors and one or two legs')
 delta=e/3;perleg=p/legs;n=1
 while 15*(QQ(10)/11)**n > perleg/2*R(delta)**(QQ(1)/4):n+=1
 if n>4096:raise ValueError('term budget exceeds 4096')
 eta=perleg/(24*n)
 # Exact conservative bounds a=-log(1-eta)>=eta and b=-log eta<=1/eta.
 K=QQ(3)/(4*eta**3);CV=QQ(3)/(4*eta**3);CW=QQ(3)/(2*eta**5)
 L=n*(n+1)*K/(5*eta)+n*(CV+CW)
 digits=1
 while L/(2*3**digits)>e/3 or QQ(1)/(2*3**digits)>=eta:digits+=1
 # Each rounded root/log is given absolute enclosure width zeta.
 # Use denominator log >=eta/2. Fixed products accumulate at most j*zeta.
 arithmetic_lipschitz=K*n*(n+1)/2+n*(3/eta**2+12/eta**4)
 bits=1
 # 1-u^(2/5)>=2eta/5 on the safe box; eta/4 keeps root enclosures in[0,1].
 while arithmetic_lipschitz/2**bits>e/3 or QQ(1)/2**bits>eta/4:bits+=1
 # Artanh range reduction y in [1,2], including log2, is uniform on safe cells.
 range_bound=1
 while QQ(1)/2**range_bound>eta:range_bound+=1
 terms=1
 while (range_bound+1)*(QQ(9)/4)*(QQ(1)/3)**(2*terms+1)/(2*terms+1)>QQ(1)/2**bits:terms+=1
 tail=15*R(QQ(10)/11)**n/R(delta)**(QQ(1)/4)
 return {'request':req,'terms':n,'safe_eta':str(eta),'ternary_digits_per_uniform':digits,
  'fifth_root_bits':bits,'log_artanh_terms':terms,'range_reduction_bound':range_bound,
  'per_leg_tail_probability_upper':enc(tail),'per_leg_endpoint_probability':str(12*n*eta),
  'per_leg_rounding_error':str(L/(2*3**digits)),'per_leg_arithmetic_error':str(arithmetic_lipschitz/2**bits),
  'combined_good_event_error_upper':str(delta+L/(2*3**digits)+arithmetic_lipschitz/2**bits),
  'combined_failure_probability_upper':enc(legs*(tail+R(12*n*eta))),
  'primitive_uniform_registers':3*n*legs,'event_register':'independent original retained81 cell register;20 accepted cells',
  'native_ports':0,'automatic_promotions':0}
def changed_evaluation(plan,leg):
 n=plan['terms'];M=3**plan['ternary_digits_per_uniform']; eta=QQ(plan['safe_eta']);prod=R(1);total=R(0);addresses=[];minlog=None
 # Deterministic changed input, not a stochastic sample or independence certificate.
 for j in range(n):
  uu=[]
  for name in ['U','V','W']:
   address=f't402-leg{leg}-{name}-{j}';addresses.append(address)
   digest=int(hashlib.sha256(address.encode()).hexdigest(),16)
   k=M//4+digest%(M//2);uu.append(QQ(2*k+1)/(2*M))
  u,v,w=map(R,uu);lv=-v.log();lw=-w.log();prod*=u**(QQ(2)/5);total+=prod*3*lv/(4*lw**2)
  minlog=lw if minlog is None or lw.lower()<minlog.lower() else minlog
 assert total.absolute_diameter()<QQ(plan['request']['accuracy'])/3
 return {'leg':leg,'input_kind':'changed deterministic retained midpoint tape','terms_executed':n,
  'interval':enc(total),'minimum_denominator_log':enc(minlog),'primitive_addresses':addresses,
  'source_addresses_digest':hashlib.sha256('\n'.join(addresses).encode()).hexdigest()}
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--request');a=ap.parse_args()
 if a.request:print(json.dumps(budget(json.loads(Path(a.request).read_text())),indent=2));return
 laws=[family('5/2','1','2','3/4','1/4'),family('7/3','3/2','2/3','5/7','1/2'),family('11/4','4','3','2/5','2/3')]
 plans=[budget({'accuracy':e,'failure_probability':p,'legs':l})for e,p,l in [('1/100','1/100',1),('1/1000','1/10000',2)]]
 runs=[changed_evaluation(plans[1],j)for j in range(2)]
 assert not set(runs[0]['primitive_addresses'])&set(runs[1]['primitive_addresses'])
 hostile=[]
 for bad in [{'accuracy':'0','failure_probability':'1/10','legs':1},{'accuracy':'1e-3','failure_probability':'1/10','legs':1},{'accuracy':'1/10','failure_probability':'1/10','legs':True}]:
  try:budget(bad);raise AssertionError('accepted hostile')
  except ValueError as x:hostile.append(str(x))
 out={'schema':'Theory402GammaPowerLawFamily-v1','laws':laws,'requested_error_plans':plans,'changed_tapes':runs,'hostiles':hostile,
  'source':'James Roynette Yor0708.3932v2 Proposition1.6, receiver-local Mellin and error derivations in primary-proofs-v1.md',
  'authority':'Written infinite-law/Mellin proof plus separately callable outward interval budget and finite evaluator; no native/Lean claim',
  'automatic_promotions':0}
 (D/'law-family-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print([(p['terms'],p['ternary_digits_per_uniform'],p['fifth_root_bits'])for p in plans])
if __name__=='__main__':main()
