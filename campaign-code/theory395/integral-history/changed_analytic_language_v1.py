from pathlib import Path
from fractions import Fraction as Q
from math import factorial
import json
D=Path(__file__).parent
# Explicit changed register instructions: scan/save p,scan/save q,emit q,separator,emit p,separator.
def reciprocal_code(word):
 if not isinstance(word,str)or any(c not in'01'for c in word):raise ValueError('binary word')
 chunks=word.split('0')
 if len(chunks)!=3 or chunks[-1]!=''or not chunks[0]or not chunks[1]:raise ValueError('canonical positive unary pair')
 p,q=len(chunks[0]),len(chunks[1]);trace=[];regs=[0,0]
 for j,c in enumerate(chunks[:2]):
  for _ in c:regs[j]+=1;trace.append(['scan-and-increment',j,regs.copy()])
 out=''
 for j in[1,0]:
  n=regs[j]
  while n:out+='1';n-=1;trace.append(['emit1-decrement',j,n])
  out+='0';trace.append(['emit-separator',j])
 return dict(output=out,retained_input=word,registers=regs,trace=trace,value=str(Q(q,p)))
def exp_interval(x,n):
 x=Q(x)
 if x<0:lo,hi=exp_interval(-x,n);return1=1/hi;return(return1,1/lo)
 if n+2<=x:raise ValueError('tail ratio below1')
 lo=sum((x**k/Q(factorial(k))for k in range(n+1)),Q());first=x**(n+1)/factorial(n+1);hi=lo+first/(1-x/Q(n+2));return lo,hi

def log_interval(x,n):
 x=Q(x)
 if x<=0:raise ValueError('positive real branch')
 z=(x-1)/(x+1);v=abs(z);sum0=2*sum((v**(2*k+1)/Q(2*k+1)for k in range(n)),Q());tail=2*v**(2*n+1)/(Q(2*n+1)*(1-v*v));return (sum0,sum0+tail)if z>=0 else(-sum0-tail,-sum0)
rows=[]
for p in range(1,7):
 for q in range(1,7):
  z=reciprocal_code('1'*p+'0'+'1'*q+'0');assert reciprocal_code(z['output'])['output']==z['retained_input'];rows.append(z)
intervals=[]
for x in[Q(1,2),Q(1),Q(2),Q(3)]:
 for typ,fn in [('exp',exp_interval),('Log',log_interval)]:
  a,b=fn(x,32);aa,bb=fn(x,64);assert a<=aa<=bb<=b
  intervals.append(dict(operation=typ,input=str(x),coarse=[str(a),str(b)],fine=[str(aa),str(bb)],nested=True))
for hostile in['0','11010junk','110100']:
 try:reciprocal_code(hostile);raise AssertionError
 except ValueError:pass
try:log_interval(0,32);raise AssertionError
except ValueError:pass
out=dict(schema='Theory395ChangedAnalyticLanguage-v1',test=44,reciprocal_rows=rows,interval_rows=intervals,changed_primitive_set=['guarded canonical two-register scanner','increment/decrement with saved input/history','output unary emitter','exact rational arithmetic','positive-branch Taylor/atanh interval evaluator'],native_guard='These are explicitly new instructions/real-output encoding. They do not alter the saved tag transitiontable and do not evade its length obstruction in its original signature.',proof='Exp nonnegative Taylor has positive remainder whose terms after n+1 decrease by ratio at mostx/(n+2)<1. Log x=2atanh((x-1)/(x+1)); bound each tail denominator below2n+1 and sumgeometric powers. Negativeexp uses reciprocalinterval. Therefore each finiteoutputis a certified enclosure of the exact real function. This is a computable-real Cauchyname recipe, not a finite exactrational value.',HSI_guard='Source HSI has +,multiplication,binary exponentiation,1. Reciprocal and Log are additional partial operations; source identities are not automatically operation-closed under this extension. Onpositive reals power can be defined exp(yLogx), with sharedarguments and branch retained.',completeness_invariant='Any finite expression built from rational constants,+,-,multiplication,and guarded reciprocal remains rational by induction. The demanded exactexp(1)=e isirrational, so no such rational-output native language is complete for this extendedanalytic signature. Cauchyname output is an explicit necessary encodingchange; it doesnot prove universality ofthe fullEML instructions.',next='Compile these bounded new register operations into actual allowed primitive transitions or supply a formally typed real-output observer; preserve every source signature/branch and historyguard.',automatic_promotions=0)
(D/'changed-analytic-language-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('reciprocal36, realinterval8,hostiles4')
