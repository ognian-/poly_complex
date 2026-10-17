"""Guarded actual integral H1 maps to the C15 elliptic factor."""
from pathlib import Path
import json,hashlib,sys,math
D=Path(__file__).resolve().parent
PIN='9b89d5d46be9b7ae97290a9e3303cc23ed136aa0d20edd0a3aea22736b6c6e51'
def mm(A,B):return [[sum(x*y for x,y in zip(a,b))for b in zip(*B)]for a in A]
def tr(A):return list(map(list,zip(*A)))
def add(A,B):return [[x+y for x,y in zip(a,b)]for a,b in zip(A,B)]
def execute(o):
    if type(o)is not dict or set(o)!={'schema','receiver','coefficients'}:raise ValueError('Exact request fields required')
    if o['schema']!='Theory430CM3H1Input-v1' or o['receiver']!='original-CM3-to-C15-elliptic-factor':raise ValueError('Receiver guard: primitive C15 or arbitrary marking not admitted')
    c=o['coefficients']
    if type(c)is not list or len(c)!=4 or any(type(x)is not int or abs(x)>1000 for x in c)or not any(c):raise ValueError('Four bounded integer coefficients, nonzero pair, required')
    b=(D/'cm3-curve-maps-output-v1.json').read_bytes()
    if hashlib.sha256(b).hexdigest()!=PIN:raise ValueError('Changed exact geometric map input')
    old=json.loads(b);T=[[int(x)for x in row]for row in old['curve_transfer']];P=[[int(x)for x in row]for row in old['curve_pushforward']];J=[[int(x)for x in row]for row in old['intersection_C15']]
    U=[[1,1,-1,-1],[0,1,1,3],[0,-1,-2,-6],[0,1,1,4]]
    a,b,c,d=c;M1=[[a,-b],[b,a+b]];M2=[[c,-d],[d,c+d]]
    Q=add(mm(M1,U[:2]),mm(M2,U[2:]));N=[[0,1],[-1,0]];E=mm(N,Q);M=mm(T,E)
    assert mm(P,M)==[[5*x for x in row]for row in E]
    divisors=[abs(E[0][i]*E[1][j]-E[0][j]*E[1][i])for i in range(4)for j in range(i+1,4)]
    index=math.gcd(*divisors);assert index>0
    return dict(schema='Theory430CM3H1Output-v1',status='PASS',coefficients=[a,b,c,d],original_H1_to_C3=E,original_H1_to_JacC15=M,cohomology_pullback=tr(M),pulled_back_principal_cup=mm(mm(tr(M),J),M),elliptic_lattice_image_index=index,algebraic_map='f_C15^* composed with ((a+b*omega)pi1+(c+d*omega)pi2): E3^2 -> E3 -> Jac(C15)',E3='y²=x³−1',CM_automorphism='[omega](x,y)=(zeta3²*x,-y), omega=exp(pi*i/3), zeta3=omega²',curve_map='f_C15(u,v)=(u^5,v)',original_to_product_basis=U,primitive_CM15_component_zero=True,period_mark='delta0=Omega*omega,delta1=-Omega; Omega=Gamma(1/6)Gamma(1/2)/(3Gamma(2/3))',guard='Chosen original CM3 complex structure and exact transported marking. Map is to the elliptic C15 factor, never its primitive simple fourfold. The (1,6) original polarization is transported; no product-polarization identification.',automatic_promotions=0,native_composable=False,formally_verified=False)
def main():
    if len(sys.argv)!=2:raise ValueError('Request JSON path required')
    b=Path(sys.argv[1]).read_bytes()
    if len(b)>4096:raise ValueError('Input byte bound')
    def pairs(xs):
        d={}
        for k,v in xs:
            if k in d:raise ValueError('Duplicate field')
            d[k]=v
        return d
    o=json.loads(b,object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('Nonfinite input')))
    print(json.dumps(execute(o),sort_keys=True))
if __name__=='__main__':
    try:main()
    except(ValueError,TypeError,KeyError)as e:
        print(json.dumps(dict(status='REJECT',reason=str(e),automatic_promotions=0)));sys.exit(2)
