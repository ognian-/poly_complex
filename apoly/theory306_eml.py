"""Compile actual metric constraints to strict-real EML DAGs and exact jets.

The inherited safe macros expand literally to E and 1, never a root oracle.
The primitive evaluator applies the same value/gradient/Hessian rule at every
E node. Source derivatives serve only as an independent comparison.
"""
from functools import lru_cache
import hashlib,json
import sympy as s
from apoly import eml_safe_compiler as old
from theory306_deformation import VARIABLES,constraints

def digest(value):return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':')).encode()).hexdigest()

@lru_cache(None)
def integer(n):
    if n==1:return old.eml_one()
    if n==0:return old.A(old.eml_one(),old.N(old.eml_one()))
    if n<0:return old.N(integer(-n))
    half=integer(n//2);v=old.A(half,half)
    return old.A(v,old.eml_one()) if n%2 else v

def compile_polynomials(expressions):
    cache={}
    def build(f):
        if f in cache:return cache[f]
        if isinstance(f,s.Symbol):
            if f not in VARIABLES:raise ValueError('unknown variable')
            t=old.eml_variable(str(f))
        elif f.is_Rational:
            p,q=int(f.p),int(f.q)
            if max(abs(p),q)>10000:raise ValueError('constant budget')
            t=integer(p) if q==1 else old.M_opt(integer(p),old.R(integer(q)))
        elif f.is_Add:
            terms=[build(x) for x in f.args];t=terms[0]
            for b in terms[1:]:t=old.A(t,b)
        elif f.is_Mul:
            terms=[build(x) for x in f.args];t=terms[0]
            for b in terms[1:]:t=old.M_opt(t,b)
        elif f.is_Pow and f.exp.is_Integer and 0<=f.exp<=6:
            t=old.eml_one();b=build(f.base)
            for _ in range(int(f.exp)):t=old.M_opt(t,b)
        else:raise ValueError('bounded polynomial grammar only')
        cache[f]=t;return t
    roots=[build(s.expand(f)) for f in expressions]
    nodes=[];ids={};structural={}
    def visit(t):
        if id(t) in ids:return ids[id(t)]
        if type(t) is old.EmlOne:key=('one',)
        elif type(t) is old.EmlVariable:key=('variable',t.name)
        elif type(t) is old.EmlNode:key=('E',visit(t.left),visit(t.right))
        else:raise TypeError('pure EML syntax required')
        if key not in structural:
            structural[key]=len(nodes);nodes.append(key)
        ids[id(t)]=structural[key];return ids[id(t)]
    outputs=[visit(t) for t in roots]
    return {'nodes':[list(n) for n in nodes],'outputs':outputs,
      'domain':'all real X,Y,t; strict real logarithm at every internal node',
      'source_expressions':[str(s.expand(f)) for f in expressions],
      'macros':'existing Work127 safe A,N,M_opt,R; R applied only to positive integer denominators'}

def exact_jet(dag,point):
    from theory304_native import _rational
    if type(point) is not list or len(point)!=3:raise ValueError('exact rational point')
    point=[_rational(x) for x in point]
    values=[];domain_checks=[]
    # Do not ask simplify/powsimp to split transcendental powers across a
    # negative factor. Preserve real-positive log arguments as whole atoms.
    def simp(x):return s.cancel(s.expand(x,power_base=False,power_exp=False,log=False))
    for i,node in enumerate(dag['nodes']):
        if node[0]=='one':r=(s.Integer(1),s.zeros(3,1),s.zeros(3))
        elif node[0]=='variable':
            j=[str(v) for v in VARIABLES].index(node[1]);g=s.zeros(3,1);g[j]=1
            r=(s.Rational(point[j]),g,s.zeros(3))
        elif node[0]=='E':
            a,b=node[1:]
            if type(a)!=int or type(b)!=int or not 0<=a<i or not 0<=b<i:raise ValueError('acyclic addressed gate')
            av,ag,ah=values[a];bv,bg,bh=values[b]
            if bv.is_positive is not True:raise ValueError(f'strict real right-input positivity unproved at gate {i}: {str(bv)[:400]}')
            ea=s.exp(av);v=simp(ea-s.log(bv))
            g=(ea*ag-bg/bv).applyfunc(simp)
            h=(ea*(ah+ag*ag.T)-bh/bv+bg*bg.T/(bv*bv)).applyfunc(simp)
            r=(v,g,h);domain_checks.append(i)
        else:raise ValueError('undeclared primitive')
        values.append(r)
    if any(type(i)!=int or not 0<=i<len(values) for i in dag['outputs']):raise ValueError('valid output address')
    return [values[i] for i in dag['outputs']],domain_checks

def receipt():
    F=constraints();dag=compile_polynomials(F)
    point=[1,0,1];jets,guards=exact_jet(dag,point)
    p=dict(zip(VARIABLES,point))
    for f,(value,g,h) in zip(F,jets):
        assert value==f.subs(p)
        assert g==s.Matrix([s.diff(f,x).subs(p) for x in VARIABLES])
        assert h==s.hessian(f,VARIABLES).subs(p)
    from theory306_deformation import serial
    return {'schema':'Theory306CompiledMetricEML-v1','dag':dag,'dag_digest':digest(dag),
      'gate_count':len(guards),'node_count':len(dag['nodes']),'point':point,
      'primitive_jets':serial(jets),'every_gate_positive_right_checked':True,
      'comparison':'independent polynomial Jacobian and Hessian',
      'local_root_selection_constructed':False,'numeric_stability_claimed':False,
      'automatic_promotions':0}

if __name__=='__main__':
    from theory257_adjudication import install,json_data
    install('theory306-eml.json',json_data(receipt()))
