"""Finite witness for the all-degree written induction; not prefix extrapolation."""
import json
import sympy as sp
from theory257_adjudication import ROOT,install,json_data,file_sha

def build():
    receiver=json.loads((ROOT/'theory329-scroll-receiver.json').read_text())
    x=sp.symbols('x0:6');f=sp.sympify(receiver['integral_cubic'].replace('^','**'),locals=dict(zip(map(str,x),x)))
    exps=[e for e in __import__('itertools').product(range(4),repeat=6) if sum(e)==3]
    mon=[sp.prod(z**a for z,a in zip(x,e)) for e in exps]
    grad=[sp.Poly(sp.diff(f,z),*x) for z in x]
    def op(g,m):
        return sp.expand(sum(c*sp.diff(m,*[(z,a) for z,a in zip(x,e) if a]) for e,c in g.terms()))
    columns=[[sp.Poly(op(g,m),*x).coeff_monomial(z) for g in grad for z in x] for m in mon]
    matrix=sp.Matrix(36,len(mon),lambda i,j:columns[j][i]); rhs=sp.Matrix([int(i==j) for i in range(6) for j in range(6)])
    sol,params=matrix.gauss_jordan_solve(rhs)
    vals=sol.subs({v:0 for v in params});q=sp.expand(sum(v*m for v,m in zip(vals,mon)))
    assert all(op(g,q)==z for g,z in zip(grad,x))
    # Independent differentiation of reparsed Q1, outside the matrix coefficient extraction.
    q2=sp.sympify(str(q),locals=dict(zip(map(str,x),x)))
    for z in x:
        dz=sp.diff(f,z); result=0
        for term in sp.Add.make_args(dz):
            coeff,powers=term.as_coeff_Mul();powers=powers.as_powers_dict();value=q2
            for v in x:value=sp.diff(value,v,int(powers.get(v,0)))
            result+=coeff*value
        assert sp.expand(result-z)==0
    out={'schema':'Theory330PDEFirstStep-v1','receiver':{'path':'theory329-scroll-receiver.json','sha256':file_sha(ROOT/'theory329-scroll-receiver.json')},
         'Q0':'1','Q1':str(q),'variables':list(map(str,x)),'degree':3,'linear_map_shape':[36,56],
         'linear_map_rank':matrix.rank(),'exact_equations_checked':6,'independent_reparsed_checks':6,
         'all_degree_proof':'theory330-geometry.md','finite_prefix_is_proof':False,'sympy_version':sp.__version__,
         'automatic_promotions':0}
    install('theory330-PDE-first-step.json',json_data(out));print('PASS actual cubic Q1: six equations, independent differentiation')
if __name__=='__main__':build()
