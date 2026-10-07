"""Universal identity check: CE/compound construction versus irreducible formulas."""
import hashlib
import json
from pathlib import Path
import sympy as s
import theory346_lie as lie


def verify():
    x,y,z=s.symbols('x y z',real=True); determinant=x*y-z*z
    p=s.Matrix([[x,z],[z,y]])
    g=s.kronecker_product(2*p,s.eye(3))
    gi=s.kronecker_product(s.Matrix([[y,-z],[-z,x]])/(2*determinant),s.eye(3))
    d1,d2=lie.differential(1),lie.differential(2)
    b=lie.exact_basis(); left=(b.T*b).inv()*b.T
    actual=left*d2*lie.compound(g,2)*d2.T*lie.compound(gi,3)*b
    a=(x*x*y+x*y*y+2*z**3)/(2*determinant**2)
    c=z*(2*x*y+x*z+y*z)/(2*determinant**2)
    involution=s.zeros(9)
    for i in range(3):
        for j in range(3):
            involution[3*i+j,3*j+i]-=1
            if i==j:
                for k in range(3):involution[3*i+j,3*k+k]+=1
    assert all(s.cancel(v)==0 for v in actual-a*s.eye(9)-c*involution)
    actual1=g*d1.T*lie.compound(gi,2)*d1
    target=s.kronecker_product(p*p.inv().multiply_elementwise(p.inv())/2,s.eye(3))
    assert all(s.cancel(v)==0 for v in actual1-target)
    assert s.cancel((a-c)-(x+y-2*z)/(2*determinant))==0
    assert s.cancel((a+c)-(x*y+z*z)*(x+y+2*z)/(2*determinant**2))==0
    root=Path(__file__).resolve().parents[1]
    return dict(schema='Theory346UniversalLieSymbolicCheck-v1',
        identities=['81 exact-range entries','36 degree1 entries','symmetric-traceless eigenvalue factor','skew eigenvalue factor'],
        variables=['x','y','z'],guard='positive P: x>0,y>0,xy-z²>0',
        method='symbolic rational identities from constant CE and compound minors; independent of source product flow formulas',
        proves_global_flow=False,formal_verification=False,automatic_promotions=0,
        pins=[dict(path=p,sha256=hashlib.sha256((root/p).read_bytes()).hexdigest())
              for p in ('apoly/theory346_lie.py','apoly/theory346_symbolic_check.py')])


if __name__=='__main__':print(json.dumps(verify(),sort_keys=True,indent=2))
