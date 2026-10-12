"""Exact finite guard for actual primitive cyclotomic polarization constructions.
Public: python campaign-code/theory390/geometry/run_sage_v1.py primitive_orbit_service_v1.py --self-test
The output checks algebra. Geometric realization is a separate proved binding.
"""
from sage.all import *
import os
os.chdir("/home/ogi-agent/github/poly_complex")
from pathlib import Path
import argparse,json

def check(n,q,a=1,primitive_factors=None):
    if any(type(v) is not int for v in [n,q,a]): raise ValueError('exact integer n,q,a required; bool rejected')
    if n<=2 or gcd(a,n)!=1 or gcd(q,n)!=1: raise ValueError('primitive exponent/unit action guard')
    if primitive_factors!=[n]: raise ValueError('whole receiver must have only Phi_n action')
    pairs={min(k,n-k) for k in range(1,n) if gcd(k,n)==1}
    orbit=[];v=a%n
    while min(v,n-v) not in orbit:
        orbit.append(min(v,n-v));v=v*q%n
    if set(orbit)!=pairs: raise ValueError('arithmetic inverse-pair orbit is not transitive')
    K=CyclotomicField(n);z=K.gen();norm=-sum(z**e+z**(-e) for e in orbit)
    assert norm==-moebius(n)
    return {'n':n,'q':q,'a':a,'inverse_pair_orbit':orbit,'norm_scalar':str(norm),'mu':int(moebius(n)),'divisibility_modulus':len(orbit) if moebius(n) else None,'squareful_zero_norm_no_divisibility':not bool(moebius(n)),'scope':'exact cyclotomic guard; geometry supplied by separate receiver binding'}

def actual_prime_jacobian(n,p):
    if not is_prime(n) or n==2 or not is_prime(p) or p==2 or p==n: raise ValueError('smooth odd prime hyperelliptic receiver required')
    R=PolynomialRing(GF(p),'x');x=R.gen();f=x**n-1
    assert gcd(f,f.derivative())==1
    c=check(n,p,1,[n]);g=(n-1)//2
    counts=[]
    for k in range(1,min(4,g+1)):
        F=GF(p**k,'a');count=1+sum(1 if t**n-1==0 else 2 if (t**n-1).is_square() else 0 for t in F)
        counts.append({'extension_degree':k,'points':int(count)})
    return dict(c,receiver=f'Jacobian of y^2=x^{n}-1 over F{p}',genus=g,actual_curve_smooth=True,rational_infinity=True,point_counts=counts,sharp_degree_ideal=g,proof_binding='geometry-derivations-v1.md: primitive Jacobian construction')

def self_test():
    positive=actual_prime_jacobian(7,3);changed=actual_prime_jacobian(5,3)
    squareful=check(9,2,1,[9]);host=[]
    for args in [(15,2,1,[3,5,15]),(7,1,1,[7]),(7,3,7,[7]),(True,3,1,[7])]:
        try:check(*args)
        except ValueError as e:host.append({'input':args,'rejection':str(e)})
        else:raise AssertionError(args)
    K=CyclotomicField(15);z=K.gen();e=[1,2,4,7]
    sectors={str(d):str(-sum(CyclotomicField(d).gen()**j+CyclotomicField(d).gen()**(-j)for j in e))for d in [3,5,15]}
    assert sectors=={'3':'4','5':'2','15':'-1'}
    return {'schema':'Theory390PrimitiveOrbitReceiver-v1','automatic_promotions':0,'positive':positive,'changed':changed,'squareful':squareful,'full_C15_sector_hostile':sectors,'hostiles':host,'native_composable':False,'separately_callable_checked_service':True}
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--self-test',action='store_true');ap.add_argument('--input');ap.add_argument('--output');a=ap.parse_args()
    out=self_test() if a.self_test else check(**json.load(open(a.input)))
    payload=json.dumps(out,indent=2)+'\n'
    if a.output:Path(a.output).write_text(payload)
    else:print(payload,end='')
