"""Explicit primitive EML DAG and exact guarded macro identities.

The symbolic reductions corroborate the written real proof; they are not an
analytic Lean proof or an interpreter for arbitrary smooth-operation equality.
"""
from pathlib import Path
import json,hashlib
import sympy as s
from functools import lru_cache
O=Path(__file__).resolve().parent
nodes=[];cache={}
def node(op,*args):
 k=(op,*args)
 if k not in cache:cache[k]=len(nodes);nodes.append(dict(op=op,args=list(args)))
 return cache[k]
one=node('constant',1);x=node('input','x');y=node('input','y')
def S(a,b):return node('S',a,b)
def E(a):return S(a,one)
e=E(one);zero=S(one,E(e));eminusone=S(one,e)
def C(a):return S(zero,E(a))
def L(a):return C(S(zero,a))
def T(a,b):return S(L(a),E(b))
def minus1(a):return T(eminusone,T(e,a))
def plus1(a):return T(e,T(eminusone,a))
def neg(a):return minus1(C(a))
def difference(a,b):
 u=S(a,E(a));return S(a,E(T(u,neg(b))))
def add(a,b):return difference(a,neg(b))
two=add(one,one)
def pp(a,b):return E(add(L(a),L(b)))
def square(a):
 b=E(a);u=S(a,b)
 return difference(add(pp(b,b),pp(u,u)),pp(two,pp(b,u)))
half=E(neg(L(two)))
def scale_positive(a,c):
 b=E(a);u=S(a,b);return difference(pp(b,c),pp(u,c))
def multiply(a,b):return scale_positive(difference(difference(square(add(a,b)),square(a)),square(b)),half)
def inverse(a):return scale_positive(a,E(neg(L(square(a)))))
targets=dict(zero=zero,e=e,eminusone=eminusone,two=two,neg=neg(x),plus1=plus1(x),minus1=minus1(x),difference=difference(x,y),addition=add(x,y),positive_product=pp(x,y),square=square(x),multiplication=multiply(x,y),inverse=inverse(x),division=multiply(x,inverse(y)),exp=E(x),positive_log=L(x),positive_power=E(multiply(y,L(x))))
@lru_cache(None)
def reachable(a):
 z={a}
 for k in nodes[a]['args']if nodes[a]['op']=='S'else []:z|=reachable(k)
 return z
tree={}
def expanded(a):
 if a not in tree:tree[a]=1+sum(expanded(k)for k in nodes[a]['args'])if nodes[a]['op']=='S'else 0
 return tree[a]
costs={k:dict(distinct_primitive_S=len([a for a in reachable(v)if nodes[a]['op']=='S']),expanded_primitive_S=expanded(v),per_S_fixed_cost=dict(exp=1,positive_log=1,subtraction=1))for k,v in targets.items()}
# Independent finite algebraic reductions after applying declared guarded identities.
u,v=s.symbols('u v',real=True);a,b,c=s.symbols('a b c',positive=True)
checks=dict(reflection=s.expand(1-(1-u))-u,negative=s.expand((1-u)-1)+u,shift=s.expand(s.E-((s.E-1)-u))-(u+1),difference=s.expand(s.exp(u)-((s.exp(u)-u)+v))-(u-v),positive_product=s.exp(s.log(a)+s.log(b))-a*b,square=s.expand(b*b+(b-u)**2-2*b*(b-u))-u*u,scale=s.expand(b*c-(b-u)*c)-u*c,multiplication=s.expand(((u+v)**2-u*u-v*v)/2)-u*v,inverse=s.cancel(u/u**2-1/u))
assert all(s.simplify(z)==0 for z in checks.values())
# Necessary domain inequality is mathematical, not supplied by a positivity tag.
# exp(t)>=1+t follows from convexity/derivative minimization, hence exp(t)-t>=1.
guards=dict(base='S:R x R_{>0}->R;one=1; all variables real',universal_positive='E(t)>0; exp(t)-t>=1; e-1>0;two=2>0;half=1/2>0',log='L(a) only a>0',positive_product='both operands>0',inverse='a!=0 implies square(a)>0',division='denominator!=0',complex='No complexexp/Log inversion or trigonometric completeness inferred',zero='zero appears only as first S argument; second argument is never zero in this macrochain')
out=dict(schema='Theory370CleanRealEMLMacroDAG-v1',status='PASS',automatic_promotions=0,nodes=nodes,targets=targets,fixed_primitive_costs=costs,exact_symbolic_identity_checks=list(checks),guards=guards,all_real_reconstruction='Using only S and constant1, the displayed DAG reconstructs neg,addition,subtraction,square,multiplication,division,exp and positiveLog on their full real domains. The analytic premises exp/log inversion and exp(t)-t>=1 are stated in the written proof.',presentation_metric='Primitive DAG/tree costs depend on chosen expression presentation; semantic equality alone does not identify these costs or any physical fullfield metric.',closed_term_parity_reopening='With c=1 the previous c=0 parity invariant no longer applies to this EXP primitive. An algebraic cubic primitive still stays semialgebraic under finite composition/inverse and cannot produce exp, even after adding1.',native_operation_port=False,arbitrary_generator_classification=False,Lean_kernel_verified=False)
(O/'clean-real-eml-receipt-v1.json').open('x').write(json.dumps(out,indent=2,sort_keys=True)+'\n');print('PASS fullreal cleanEML arithmetic/exp/positiveLog DAG;',len(nodes),'nodes; target costs',costs['multiplication'])
