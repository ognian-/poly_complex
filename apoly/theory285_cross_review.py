"""Root's independent geometry checks and selective formal receipt."""
from pathlib import Path
from hashlib import sha256
import json
import subprocess
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
def pin(p):return {'path':p,'sha256':sha256((ROOT/p).read_bytes()).hexdigest()}
def write(p,d):
    path=ROOT/p
    if path.exists():raise RuntimeError('append new receipt')
    path.write_text(json.dumps(d,sort_keys=True,indent=2)+'\n')

def build():
    h=json.loads((ROOT/'theory285-hodge.json').read_text())
    rays={k:[sp.Rational(x) for x in v] for k,v in h['rays'].items()}
    determinants=[]
    for cone in h['smooth_maximal_cones']:
        value=abs(sp.Matrix.hstack(*(sp.Matrix(rays[r]) for r in cone)).det())
        assert value==sp.Rational(1,4);determinants.append(str(value))
    mat=sp.Matrix.hstack(*(sp.Matrix([sp.Rational(x) for x in v]) for v in h['each_E_incidence_columns']))
    assert mat.det()==1 and mat.rank()==3
    assert 1+4+8*3==h['boundary_components']['total']==29
    z,s,w=sp.symbols('z s w')
    polynomial=w*(s-z)-(s-1)
    assert sp.solve(polynomial.subs(s,0),w)==[1/z]
    assert sp.solve(polynomial.subs(w,0),s)==[1]
    # Homogeneous infinity faces checked independently from the printed equation.
    Z0,Z1,S0,S1,W0,W1=sp.symbols('Z0 Z1 S0 S1 W0 W1')
    p=Z1*(W0*S0-W1*S0+W1*S1)-Z0*W0*S1
    assert sp.factor(p.subs({S0:1,S1:0}))==Z1*(W0-W1)
    assert sp.expand(p.subs({W0:1,W1:0}))==Z1*S0-Z0*S1
    base=['theory285-hodge.md','theory285-hodge.json','theory285-cycles.md','theory285-cycles.json','theory285-hodge-cycles-review.md']
    write('theory285-hodge-cycles-review.json',{'schema':'Theory285GeometryReview-v1','reviewer':'root, independent author',
        'verdict':'accept specified resolution and native cubical primitive',
        'pins':[pin(p) for p in base],'normalized_cone_determinants':determinants,
        'block_rank':3,'boundary_components':29,'native_face_signs_checked':True,
        'global_benchmark_discharge':False,'automatic_promotions':0})
    cmd=['./lean-env.sh','lake','env','lean','EnvLean/Theory285Core.lean']
    result=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True)
    assert result.returncode==0,result.stderr+result.stdout
    src=(ROOT/'env-lean/EnvLean/Theory285Core.lean').read_text()
    assert 'sorry' not in src and '\naxiom ' not in src
    write('theory285-formal.json',{'schema':'Theory285Formal-v1','command':cmd,'exit_code':result.returncode,
        'stdout':result.stdout,'stderr':result.stderr,'source':pin('env-lean/EnvLean/Theory285Core.lean'),
        'theorems':['pole_order_jump','geometric_residual','doubledWord_length','translated_labels_injective'],
        'deep_geometric_analytic_claims_formalized':False,'automatic_promotions':0})
    print('independent geometry and four formal kernels pass')

if __name__=='__main__':build()
