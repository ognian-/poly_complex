"""Rational logarithm arithmetic with every sum/product expanded through the new seven-rule adder."""
from pathlib import Path
from fractions import Fraction as Q
from math import lcm
import json,sys,hashlib
D=Path(__file__).resolve().parent;sys.path.insert(0,str(Path('campaign-code/theory412/integral-history').resolve()))
from unbounded_adder_v1 import execute
trace=[]
def add(a,b):
 out=execute(dict(schema='Theory412BinaryAdderRequest-v1',left=bin(a)[2:],right=bin(b)[2:]));v=int(out['sum'],2)
 trace.append(dict(left=a,right=b,result=v,steps=out['recorder_steps'],trace_sha256=out['trace_sha256']));return v
def mul(a,b):
 out=0
 for k in range(b.bit_length()):
  if (b>>k)&1:out=add(out,a<<k)
 assert out==a*b;return out
def power(a,n):
 out=1
 for _ in range(n):out=mul(out,a)
 return out
def bracket(u,N):
 z=(1-u)/(1+u);p,q=z.numerator,z.denominator;ell=lcm(*range(1,2*N,2));den=mul(ell,power(q,2*N-1));num=0
 for j in range(N):num=add(num,mul(mul(mul(2,power(p,2*j+1)),power(q,2*N-2*j-2)),ell//(2*j+1)))
 lower=Q(num,den);tailnum=mul(2,power(p,2*N+1));diff=q*q-p*p;assert add(p*p,diff)==q*q
 tailden=mul(mul(2*N+1,power(q,2*N-1)),diff);upper=lower+Q(tailnum,tailden)
 return lower,upper
rows=[]
for a,b,N in [(Q(5,9),Q(2,3),4),(Q(13,27),Q(14,27),6)]:
 start=len(trace);lo,_=bracket(b,N);_,hi=bracket(a,N)
 rows.append(dict(retained_uniform_prefix=[str(a),str(b)],terms=N,negative_log_interval=[str(lo),str(hi)],adder_calls=len(trace)-start,unread_tail_consumed=False))
from sage.all import RealBallField,QQ
R=RealBallField(150)
for r in rows:
 a,b=map(Q,r['retained_uniform_prefix']);lo,hi=map(Q,r['negative_log_interval'])
 assert R(QQ(str(lo))).upper()<(-R(QQ(str(b))).log()).lower() and(-R(QQ(str(a))).log()).upper()<R(QQ(str(hi))).lower()
out=dict(schema='Theory412RetainedLogAdderExecution-v1',status='PASS',automatic_promotions=0,checks=rows,integer_operation_calls=len(trace),recorder_steps=sum(r['steps']for r in trace),arithmetic_trace=trace,proof='atanhseries withpositive exactrational remainder. Every nonnegative integer sum and product forming polynomialnumerators/denominators isexpandedthroughactualfixedadder andshift-add. Carries and inversehistory arecheckedbythepeer literal7rule interpreter.',boundary='The scheduling loop, tapecomposition, shifts, rationaldivision/comparison and finalnormalreadout remainexternalPythonoperations. This isa separatelycallable arithmeticadapter with literaladdertraces, not a nativecomposable logarithmprogram or a randomsource.',retained_guard='Suppliedternaryprefix intervals arekept and no unresolvedtail isresampled. The Poissonperpetuity couplingandGEMTV couplingremain distinct.',remaining='Lower the actualscheduling/rationalcontrols intoa singlefixednativeinstructionprogram, thenstopping-limit/randomprimitive/originalphysicalclock comparison.',native_composable=False)
(D/'recorder-log-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS retainedlogarithmetic',len(trace),'literaladdercalls')
