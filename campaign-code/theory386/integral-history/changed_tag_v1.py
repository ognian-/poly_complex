from pathlib import Path
from fractions import Fraction as Q
import sympy as S
import json,gzip
D=Path(__file__).resolve().parent
nodes=[];memo={};construction=[]
def node(op,*args):
 key=(op,)+args
 if key not in memo:memo[key]=len(nodes);nodes.append(key)
 return memo[key]
inp=node('input')
def pw(a,b):return node('pow',a,b)
def lg(a,b):return node('log',a,b) # base, argument
one=lg(inp,inp);minus=lg(inp,lg(pw(inp,inp),inp))
def mul(a,b):return lg(inp,pw(pw(inp,a),b))
def add(a,b):return lg(inp,lg(inp,pw(pw(inp,pw(inp,a)),pw(inp,b))))
def neg(a):return mul(minus,a)
def subn(a,b):return add(a,neg(b))
def inv(a):return pw(a,minus)
def div(a,b):return mul(a,inv(b))
ints={1:one,-1:minus}
def integer(n):
 if n not in ints:
  if n==0:ints[n]=add(one,minus)
  elif n<0:ints[n]=neg(integer(-n))
  elif n%2==0:ints[n]=add(integer(n//2),integer(n//2))
  else:ints[n]=add(integer(n-1),one)
 return ints[n]
two,four=integer(2),integer(4)
def J(u):
 half=div(one,two);theta=subn(one,mul(two,u));unit=pw(minus,theta)
 return add(subn(u,half),mul(half,lg(minus,unit)))
quot=J(div(inp,four));length=J(lg(two,inp));digit=subn(inp,mul(two,J(div(inp,two))))
production=add(mul(digit,subn(integer(7),integer(29))),integer(29))
final=add(quot,mul(pw(two,subn(length,two)),subn(production,one)))
class E:
 def __init__(self,x):self.x=x
 def __repr__(self):return 's^('+str(self.x)+')'
class Circle:
 def __init__(self,t):self.t=S.simplify(t)
 def __repr__(self):return 'exp(i*pi*('+str(self.t)+'))'
def ordinary(v):
 assert not isinstance(v,(E,Circle));return S.simplify(v)
def product_value(a,b,s):
 if isinstance(a,E)and isinstance(b,E):return E(S.simplify(a.x+b.x))
 if isinstance(a,E) and not isinstance(b,(E,Circle)):
  assert b>0;return E(S.simplify(a.x+S.log(b)/S.log(s)))
 if isinstance(b,E) and not isinstance(a,(E,Circle)):
  assert a>0;return E(S.simplify(b.x+S.log(a)/S.log(s)))
 assert not isinstance(a,(E,Circle))and not isinstance(b,(E,Circle)), (a,b)
 return S.simplify(a*b)
def exact_floor(v):
 v=S.simplify(v)
 if v.is_Rational:return int(S.floor(v))
 # Here the only nonrational floor operand is log_2(s), with s positive rational.
 return int(S.floor(v))
def evaluate(s):
 s=S.Rational(s.numerator,s.denominator);values=[];audit=[]
 for ix,n in enumerate(nodes):
  op=n[0]
  if op=='input':v=s;domain='s>1';assert s>1
  else:
   a,b=values[n[1]],values[n[2]]
   if op=='pow':
    if isinstance(a,E):v=E(product_value(a.x,b,s));domain='strictly positive transport power base'
    elif a==s:v=E(b);domain='input transport base s>1'
    elif a==-1 and b!=-1:v=Circle(b);domain='nonzero power base -1, exact principal convention'
    else:
     a,b=ordinary(a),ordinary(b);assert a!=0;v=S.simplify(a**b);domain='nonzero real power base; rational or positive-base exponent'
   else:
    if a==s and isinstance(b,E):v=b.x;domain='base s>1, strictly positive transport-power argument'
    elif isinstance(a,E):
     assert ordinary(a.x)!=0
     if b==s:v=S.simplify(1/a.x)
     elif isinstance(b,E):v=S.simplify(b.x/a.x)
     else:raise AssertionError((ix,a,b))
     domain='positive transport-power base distinct from 1; nonzero argument'
    elif a==-1 and isinstance(b,Circle):
     u=S.simplify((1-b.t)/2);f=exact_floor(u);v=S.simplify(1-2*(u-f));domain='base -1, nonzero unit circle argument; Arg in (-pi,pi] including -1 endpoint'
    else:
     a,b=ordinary(a),ordinary(b);assert a!=0 and a!=1 and b!=0
     v=S.simplify(S.expand_log(S.log(b)/S.log(a),force=True));domain='explicit nonzero argument/base and base !=1'
  if isinstance(v,E) and not isinstance(v.x,(E,Circle)):
   x=S.simplify(v.x)
   if x in (-1,0):v=S.simplify(s**x)
  if not isinstance(v,(E,Circle)):v=S.simplify(S.expand_log(v,force=True))
  values.append(v);audit.append(dict(node=ix,op=op,children=list(n[1:]),domain=domain,value=str(v)))
 return values,audit

if __name__=='__main__':
 rows=[]
 for state in [4,5,8,9,10,11,14,15,16,31]:
  vals,audit=evaluate(Q(state));value=ordinary(vals[final]);N=state.bit_length()-1;bits=[(state>>j)&1 for j in range(N)];P0=[1,0,1,1];P1=[1,1];nextbits=bits[2:]+(P0 if bits[0]==0 else P1);out=2**len(nextbits)+sum(b*2**j for j,b in enumerate(nextbits));assert value==out
  newN=out.bit_length()-1;plen=newN-N+2;first=0 if plen==4 else 1;assert plen in(2,4);second=bits[1];tail=out%(2**(N-2));recovered=2**N+4*tail+2*second+first;assert recovered==state
  rows.append(dict(state=state,output=out,old_length=N,discarded_second_bit=second,inverse=recovered,all_subterms=audit))
 seams=[]
 for state in [Q(255,16),Q(16),Q(257,16)]:
  vals,audit=evaluate(state);seams.append(dict(state=str(state),domain_accepted=state.denominator==1 and state>=4,quotient=str(vals[quot]),length=str(vals[length]),first_digit=str(vals[digit]),output=str(ordinary(vals[final])),audit=audit))
 out=dict(schema='Theory386ChangedPureLogTag-v1',production={'0':'1011','1':'11'},deletion=2,signature=['pow','principal_log'],nodes=[dict(id=i,op=n[0],args=n[1:])for i,n in enumerate(nodes)],root=final,node_count=len(nodes),rows=rows,seams=seams,exact_inverse='WithNoldanddiscardedbitb: nnew= floorlog2output; a=0ifnnew-Nold+2=4else 1if=2;tail=outputmod2^(Nold-2);s=2^Nold+4tail+2b+a. Rejectwronglength/production suffix.',history_extension='Retain(Nold,b)perstepstack;thisisafinite-historyinvertibleextensionofthechangedtagmachine,notidentificationwithsource376.',automatic_promotions=0)
 (D/'changed-pure-log-tag-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,default=str).encode(),mtime=0));print('changedtag',len(nodes),'nodes',len(rows),'inversechecks')
