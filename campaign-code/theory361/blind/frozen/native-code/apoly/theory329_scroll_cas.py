"""One actual integral cubic, with finite-field polynomial smoothness certificates.

This script searches only until one receiver is pinned. The equation is an
input producer, not a probability argument for smoothness or Hodge rank.
"""
import json, random, sys
from sage.all import PolynomialRing, GF, ZZ, QQ
from theory257_adjudication import install, json_data

def construct():
    r=PolynomialRing(GF(101), names=tuple('x'+str(i) for i in range(6)), order='degrevlex')
    x=r.gens(); q=[x[0]*x[2]-x[1]**2,x[0]*x[4]-x[1]*x[3],x[1]*x[4]-x[2]*x[3]]
    rng=random.Random(329)
    linear=[[rng.randint(-2,2) for _ in x] for _ in q]
    quadratics=[(i,j,rng.randint(-2,2)) for i in range(6) for j in range(i,6)]
    f=sum(sum(c*z for c,z in zip(row,x))*a for row,a in zip(linear,q))
    f+=x[5]*sum(c*x[i]*x[j] for i,j,c in quadratics)
    gradients=[f.derivative(z) for z in x]; ideal=r.ideal(gradients)
    basis=ideal.groebner_basis()
    print('groebner',len(basis),'dimension',ideal.dimension(),flush=True)
    assert ideal.dimension()==0
    certificates=[]
    for i,z in enumerate(x):
        power=next(n for n in range(1,33) if ideal.reduce(z**n)==0)
        # Singular lift gives actual polynomial coefficients, not only a rank receipt.
        coefficients=(z**power).lift(ideal)
        assert sum(a*g for a,g in zip(coefficients,gradients))==z**power
        certificates.append({'variable':i,'power':int(power),'coefficients':[str(a) for a in coefficients]})
    rz=PolynomialRing(ZZ,names=r.variable_names());y=rz.gens()
    qq=[y[0]*y[2]-y[1]**2,y[0]*y[4]-y[1]*y[3],y[1]*y[4]-y[2]*y[3]]
    fz=sum(sum(c*z for c,z in zip(row,y))*a for row,a in zip(linear,qq))
    fz+=y[5]*sum(c*y[i]*y[j] for i,j,c in quadratics)
    data={'schema':'Theory329PinnedScrollReceiver-v1','prime':101,'linear_coefficients':linear,
          'quadratic_coefficients':quadratics,'integral_cubic':str(fz),
          'scroll_ideal':['x5']+[str(a) for a in qq],
          'gradient_certificate':certificates,'authority':'literal polynomial certificate, char0 transfer proved separately',
          'equation_pinned_before_intersection_conclusions':True,'automatic_promotions':0}
    install('theory329-scroll-receiver.json',json_data(data))
    print('PINNED',str(fz),flush=True)

def verify():
    from theory257_adjudication import ROOT
    d=json.loads((ROOT/'theory329-scroll-receiver.json').read_text())
    r=PolynomialRing(GF(d['prime']),names=tuple('x'+str(i) for i in range(6)),order='lex')
    x=r.gens();f=r(d['integral_cubic']);g=[f.derivative(z) for z in x]
    for c in d['gradient_certificate']:
        assert sum(r(a)*b for a,b in zip(c['coefficients'],g))==x[c['variable']]**c['power']
    p=PolynomialRing(QQ,names=('u','v','l','m'));u,v,l,m=p.gens()
    values=[v*l*l,v*l*m,v*m*m,u*l,u*m,p(0)]
    for a in d['scroll_ideal']+[d['integral_cubic']]:assert r.change_ring(QQ)(a)(*values)==0
    return {'verified_polynomial_identities':6,'inclusion_identities':5,'prime':d['prime'],
            'independent_ring_order':'lex vs producing degrevlex','automatic_promotions':0}

if __name__=='__main__':
    if sys.argv[1:]==['--construct']:construct()
    elif sys.argv[1:]==['--verify']:
        install('theory329-scroll-independent.json',json_data(verify()));print('PASS independent literal lift identities')
    else:raise SystemExit('--construct or --verify')
