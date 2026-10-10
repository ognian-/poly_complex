"""Build a complete primitive S+1 DAG for the global real cubic inverse."""
from pathlib import Path
from functools import lru_cache
import json,hashlib,sympy as sy
O=Path(__file__).resolve().parent;nodes=[];cache={};guards=[];macro=[]
def node(op,*args):
 key=(op,*args)
 if key not in cache:cache[key]=len(nodes);nodes.append(dict(op=op,args=list(args)))
 return cache[key]
one=node('constant',1);x=node('input','x')
def S(a,b):return node('S',a,b)
def E(a):return S(a,one)
e=E(one);zero=S(one,E(e));em1=S(one,e)
def C(a):return S(zero,E(a))
def L(a):return C(S(zero,a))
def T(a,b):return S(L(a),E(b))
def neg(a):return T(em1,T(e,C(a)))
def difference(a,b):return S(a,E(T(S(a,E(a)),neg(b))))
def add(a,b):return difference(a,neg(b))
two=add(one,one)
def pp(a,b):return E(add(L(a),L(b)))
def square(a):
 b=E(a);u=S(a,b)
 return difference(add(pp(b,b),pp(u,u)),pp(two,pp(b,u)))
half=E(neg(L(two)))
def scale(a,c):
 b=E(a);u=S(a,b);return difference(pp(b,c),pp(u,c))
def mul(a,b):return scale(difference(difference(square(add(a,b)),square(a)),square(b)),half)
def inv(a):return scale(a,E(neg(L(square(a)))))
def div(a,b):return mul(a,inv(b))
def power(a,b):return E(mul(b,L(a)))
def remember(name,n,value,guard):macro.append(dict(name=name,node=n,semantic_value=value,guard=guard));return n
three=remember('three',add(two,one),'3','positive')
sqrt3=remember('sqrt3',power(three,half),'sqrt(3)','3>0; exponent1/2')
a=remember('a',mul(div(mul(three,sqrt3),two),x),'3sqrt(3)x/2','all real x')
rad=remember('positive_radicand',add(square(a),one),'a^2+1','>=1')
r=remember('r',power(rad,half),'sqrt(a^2+1)','radicand>0')
z=remember('z',add(a,r),'a+sqrt(a^2+1)','sqrt(a^2+1)>abs(a), hence z>0')
third=remember('one_third',inv(three),'1/3','3!=0')
v=remember('v',power(z,third),'exp(log(z)/3)','z>0 and v>0')
vi=remember('v_inverse',inv(v),'1/v','v>0')
h=remember('cubic_inverse',div(difference(v,vi),sqrt3),'(v-v^-1)/sqrt3','sqrt3>0; all real x')
seen=set();stack=[h]
while stack:
 n=stack.pop()
 if n in seen:continue
 seen.add(n)
 if nodes[n]['op']=='S':stack.extend(nodes[n]['args'])
assert all(type(a)==int and 0<=a<i for i,n in enumerate(nodes)if n['op']=='S'for a in n['args'])
assert set(n['op']for n in nodes)<= {'S','constant','input'}
# Exact algebraic certificate: (v-v^-1)^3+3(v-v^-1)=v^3-v^-3.
y=sy.symbols('v',nonzero=True);expr=sy.factor((y-1/y)**3+3*(y-1/y)-(y**3-y**-3));assert expr==0
# (a+r)(r-a)=1 follows from r^2=a^2+1, then z-z^-1=2a.
aa,rr=sy.symbols('a r');unit=sy.expand((aa+rr)*(rr-aa));assert unit==rr**2-aa**2
# The map x(y)=y+y^3 is globally monotone, derivative1+3y^2>0;
# its exact differential inverse/metrics need no inherited local branch assumption.
t=sy.symbols('t',real=True);s=1/(1+3*t*t)
metric1=sy.factor(1+s*s);metric2=sy.factor(1+2*s*s)
# Rational exact graph-algebra samples use y input and x=y+y^3; no floating S evaluation.
rows=[]
for q in [sy.Rational(-13,4),sy.Rational(-1),sy.Rational(-1,7),sy.Rational(0),sy.Rational(2,9),sy.Rational(1),sy.Rational(17,3)]:
 xx=q+q**3;ss=1/(1+3*q*q);rows.append(dict(y=str(q),x=str(xx),inverse_derivative=str(ss),one_graph_metric=str(1+ss**2),duplicated_graph_metric=str(1+2*ss**2)))
# Closed recurrence for expanded S count avoids materializing the exponentially larger tree.
expanded={}
for i,n in enumerate(nodes):expanded[i]=1+sum(expanded[a]for a in n['args'])if n['op']=='S'else 0
out=dict(schema='Theory371GlobalCubicInverseRealEMLDAG-v1',status='PASS',automatic_promotions=0,primitive='S(x,y)=exp(x)-log(y), x real,y>0; constant1 only',nodes=nodes,targets=macro,root=h,distinct_total_nodes=len(nodes),root_reachable_nodes=len(seen),root_reachable_S=sum(nodes[i]['op']=='S'for i in seen),expanded_tree_S=expanded[h],topological_and_primitive_sort_checks=True,analytic_domain_proof='Base real EML arithmetic kernel from370 supplies guarded macro equalities. Radicand>=1; sqrt(a^2+1)>|a| implies z>0 globally, v>0,sqrt3>0. Every internal Log has positive operand by the macro guards exp(t)-t>=1, positive products and nonzero reciprocal inputs.',global_identity='Let c=sqrt3,a=3cx/2,r=sqrt(a²+1),z=a+r,v=exp(log(z)/3). Then c²=3,z^-1=r-a,v³=z, hence h+h³=(v³-v^-3)/(3c)=(z-z^-1)/(3c)=2a/(3c)=x. Since y+y³ strictly increases from -infinity to infinity, this is its unique global real inverse.',algebraic_identity_checks=dict(cubic_difference_identity=True,radical_unit_identity=True),graph_samples=rows,retained_metrics=dict(original_single_graph='dx²+dy²=(1+(1+3y²)^-2)dx²',duplicate_graph='dx²+2dy²=(1+2(1+3y²)^-2)dx²',metric_ratio_bounds='2/3 <= g1/g2 < 1 globally; duplicate/single at y=0 is3/2; tends1 at infinity',compact_guard='Onx[-2,2],y[-1,1], g1/g2 in[2/3,17/18]'),authority='Written actual real-domain mathematics plus primitiveDAG structural and exact algebra checks; no arbitrary-precision numerical evaluation of all primitive nodes or fullDAG Lean kernel proof claimed.',native_operation_port=False,full_parent_closed=False,unchanged_debt=['Actualnative generator grammar and compiler transition operand binding.','Retaingraph multiplicity, volume prior, heat/form and EML presentation costs; equality of inverse values doesnot identify metrics/states/clocks.','Compare positiveHSI/Fold operation guards; this signed Log/subtraction DAG lies outside unqualified positive-term syntax.'])
(O/'global-cubic-inverse-EML-receipt-v1.json').open('x').write(json.dumps(out,sort_keys=True,indent=2)+'\n')
print(json.dumps(dict(status='PASS',nodes=len(nodes),reachable_S=out['root_reachable_S'],expanded_tree_S=out['expanded_tree_S'])))
