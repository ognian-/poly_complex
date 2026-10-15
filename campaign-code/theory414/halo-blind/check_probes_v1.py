"""Independent exact checks of the fresh probe outputs; no imported service code."""
from pathlib import Path
from fractions import Fraction as Q
import json
P=Path(__file__).resolve().parent/'outputs'
read=lambda n:json.loads((P/(n+'.stdout.txt')).read_text())
e2=read('native-euler-budget-2')['result']['result']
e3=read('native-euler-budget-3')['result']['result']
assert e2['status']=='budget-stop' and e2['checker_calls']==2
assert e3['status']=='constructed' and e3['checker_calls']==3
partial_sorts=sorted(p['value']['sort'] for p in e2['partial_constructions'].values())
assert partial_sorts==['BetaInterval388','SharedEulerFactors388']
v=e3['result']; b=v['Beta']; d=v['interval']
# Integrate x(1-x)^2 = x-2x^2+x^3 exactly on [0,1].
beta=Q(1,2)-Q(2,3)+Q(1,4)
assert beta==Q(1,12)
assert Q(b['lo'])<=beta<=Q(b['hi'])
assert Q(d['lo'])<=1/beta<=Q(d['hi'])
service=read('service-monodromy-valid');m=service['output']['monodromy_matrix'];g=service['output']['root_Gram'];n=len(m)
ident=[[int(i==j) for j in range(n)]for i in range(n)]
def mul(a,b):return [[sum(a[i][k]*b[k][j] for k in range(n)) for j in range(n)]for i in range(n)]
def transpose(a):return [list(x) for x in zip(*a)]
power=ident;traces=[]
for k in range(1,8):
 power=mul(power,m)
 if k<=6:traces.append(sum(power[j][j]for j in range(n)))
assert power==ident and m!=ident
assert mul(mul(transpose(m),g),m)==g
# Newton identities for monic characteristic polynomial coefficients.
coeff=[Q(1)]
for k in range(1,n+1): coeff.append(-sum(coeff[k-i]*traces[i-1]for i in range(1,k+1))/k)
assert coeff==[1]*7
hostile=read('service-monodromy-wrong-receiver')
assert hostile['status']=='guard-rejected' and hostile['output']['status']=='GUARD_REJECTED'
print(json.dumps(dict(schema='Theory414BlindIndependentProbeChecks-v1',beta_exact=str(beta),beta_interval=b,reciprocal_exact='12',reciprocal_interval=d,partial_sorts=partial_sorts,native_calls=[e2['checker_calls'],e3['checker_calls']],monodromy_order=7,order_reason='M^7=I and M!=I; 7 is prime',preserves_root_Gram=True,characteristic_polynomial_ascending=[int(c)for c in reversed(coeff)],wrong_receiver_rejected=True,automatic_promotions=0,claim='Checks supplied numeric instances only; no geometric family or native benchmark output inferred.'),sort_keys=True,indent=2))
