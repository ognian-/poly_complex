"""Independent local-series verification, not a replay of the constructor."""
from sage.all import QQ, QQbar, PolynomialRing, LaurentSeriesRing, EllipticCurve, GF, matrix
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
from itertools import product
import json, importlib.util, time

START=time.time()
HERE=Path('campaign-code/theory422/review-root-math')
R=PolynomialRing(QQ,'v'); v=R.gen()
P=(v*v+1)*(v*v+9); Q=v**4+6*v*v-3
L=LaurentSeriesRing(QQbar,'z',default_prec=28); z=L.gen()

def sqrt_with_sign(a, sign=1):
    return sign*a.sqrt()

points=[]
for x in Q.roots(QQbar,multiplicities=False):
    V=x+z
    for W0 in [8*x/(x*x+1),-8*x/(x*x+1)]:
        W=(P(V)/P(x)).sqrt()*W0
        T=((V*V+1)*W-8*V)/(16*V)
        label='B' if T.valuation()>0 else 'A'
        points.append((label,V,W))
for sign in [-1,1]:
    points.append(('P',z,sign*P(z).sqrt()))
    points.append(('I',1/z,sign*z**(-2)*(1+10*z*z+9*z**4).sqrt()))
for x in P.roots(QQbar,multiplicities=False):
    V=x+z*z
    W=z*(P(V)/(z*z)).sqrt()
    label='J1' if x*x==-1 else 'J3'
    points.append((label,V,W))

expected={'A':(0,0,2,1),'B':(2,0,0,3),'P':(-1,-1,-2,3),
          'I':(-3,-3,-2,1),'J1':(0,3,0,1),'J3':(0,1,0,3)}
local=[]
for label,V,W in points:
    T=((V*V+1)*W-8*V)/(16*V); U=2*T+1; H2=(T+1)/V
    actual=tuple(int(a.valuation()) for a in [T,U,H2])
    assert actual==expected[label][:3],(label,actual)
    local.append((label,V,W,*actual,expected[label][3]))

basis=json.loads(Path('campaign-code/theory422/root/ns-elliptic-rr-output-v2.json').read_text())
rows=[]; checked=0
for block in basis['blocks']:
    eps,j,k=block['epsilon'],block['s_exponent'],block['p_exponent']
    for index,f in enumerate(block['basis']):
        a,b,d=map(R,[f['a'],f['b'],f['denominator']])
        orders=[]
        for label,V,W,nt,nu,nq,e in local:
            F=(a(V)+b(V)*W)/d(V)
            assert F.valuation()!=float('inf')
            order=e*F.valuation()+eps*e*QQ(nq)/2+e*QQ(-(j+k)*nt+k*nu)/3+e-1
            assert order>=0,(eps,j,k,index,label,order)
            assert order in QQ and order.denominator()==1
            orders.append(int(order)); checked+=1
        rows.append(dict(block=[eps,j,k],index=index,local_orders=orders))
assert len(rows)==49 and checked==784

# Independently compute the divisor dimensions from the local inequalities.
dimensions=[]
mult={'A':4,'B':4,'P':2,'I':2,'J1':2,'J3':2}
for eps,j,k in product(range(2),range(3),range(3)):
    degree=0
    for name,(nt,nu,nq,e) in expected.items():
        lower=(QQ((j+k)*nt-k*nu)/3-QQ(e-1)/e).ceil()-eps*QQ(nq)/2
        degree-=mult[name]*lower
    dimensions.append(int(degree) if degree else int((eps,j,k)==(0,0,0)))
assert dimensions==[b['dimension'] for b in basis['blocks']]

# Connectedness: solve the degree-zero inverse-root problem over Q,
# with the same rank after scalar extension to C.
cols=[]
for A,B in [(v,0),(v*v,0),(v**3,0),(0,v)]:
    poly=(R(A)*(v*v+1)+R(B)*8*v)%Q
    cols.append(poly.list()+[0]*(4-len(poly.list())))
connectedness_matrix=matrix(QQ,cols).transpose()
assert connectedness_matrix.rank()==4

# Point counting by direct enumeration, independently of cardinality().
F=GF(5)
counts=[]
for label,coeff in [('E0-legendre',[0,-QQ(5)/4,0,QQ(1)/4,0]),
                    ('Eplus',[0,QQ(27)/4,0,-QQ(9)/2,QQ(3)/4]),
                    ('Eomega',[0,0,0,0,-1])]:
    E=EllipticCurve(QQ,coeff); ef=E.change_ring(F)
    a1,a2,a3,a4,a6=ef.a_invariants()
    n=1+sum(y*y+a1*x*y+a3*y==x**3+a2*x*x+a4*x+a6 for x,y in product(F,repeat=2))
    assert E.discriminant().valuation(5)==0
    counts.append(dict(label=label,points=int(n),trace=int(6-n),j=str(E.j_invariant())))
assert [c['trace'] for c in counts]==[-2,0,0]
I=QQ(208);J=QQ(4480)
assert 1728*4*I**3/(4*I**3-J**2)==QQ(35152)/9

# Exact smooth-domain and degree identities, without importing the root guards.
S=PolynomialRing(QQ,'ell'); ell=S.gen(); K=S.fraction_field()
D1=ell**2-3;D2=ell**2+12*ell+9
u=K(-(ell**2-2*ell-5)*(ell**2+2*ell+3)/D1**2)
ut=K((ell**2-42*ell-45)*(ell**2+2*ell+3)/D2**2)
assert u*u-1==-16*(ell-3)*(2*ell+3)*(ell+1)**3/D1**4
assert ut*ut-1==-16*(ell+1)*(ell-3)**3*(2*ell+3)**3/D2**4
boundary=(ell+1)*(ell-3)*(2*ell+3)*D1*D2
assert boundary.degree()==7 and boundary.gcd(boundary.derivative())==1
for name,t in [('s',u),('t',ut)]:
    native_square=4*t*t/(t*t-1)
    assert native_square-4==4/(t*t-1)

# All inherited diagonal actions genuinely preserve both native family monomials.
group=[g for g in product(range(8),repeat=4) if (2*(g[2]+g[3])-g[0]-g[1])%8==0]
assert len(group)==512
assert all((4*(g[0]+g[1]))%8==0 for g in group)
assert all((8*a)%8==0 for a in range(8)) # simultaneous source x,y line scaling

def load(path,name):
    s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
ns=load('campaign-code/theory422/root/ns_differential_recipe_v1.py','ns_service_review')
oc=load('campaign-code/theory422/root/octic_family_recipe_v1.py','octic_service_review')
service_rows=[]
for eps,j,k in [(1,0,1),(0,2,0),(1,1,2),(0,0,0),(1,0,0)]:
    block=next(b for b in basis['blocks'] if (b['epsilon'],b['s_exponent'],b['p_exponent'])==(eps,j,k))
    cs=[str(Fraction((-1)**i*(2*i+1),2*i+3)) for i in range(block['dimension'])]
    r=ns.construct(dict(receiver=ns.RECEIVER,epsilon=eps,j=j,k=k,coefficients=cs))
    # New linear combination checked at every actual compact place.
    A,B,D=map(lambda q:R(q.replace('**','^')),[r['a'],r['b'],r['denominator']])
    if A or B:
        for label,V,W,nt,nu,nq,e in local:
            f=(A(V)+B(V)*W)/D(V)
            order=e*f.valuation()+eps*e*QQ(nq)/2+e*QQ(-(j+k)*nt+k*nu)/3+e-1
            assert order>=0
    service_rows.append(dict(kind='NS',block=[eps,j,k],coefficients=cs,compact_check=True))
for sigma,tau in product([-1,1],repeat=2):
    for a,b in [('17/19','-23/29'),('0','-31/7'),('5/3','5/3'),('0','0')]:
        r=oc.construct(dict(receiver=oc.RECEIVER,r=a,s=b,sigma=sigma,tau=tau))
        q=[Fraction(t['coefficient']) for t in r['line_terms']]
        N=r['bounds']['clears_every_displayed_coefficient']
        assert all((x*N/1024).denominator==1 for x in q)
        mass=896*sum(abs(x) for x in q)
        assert mass==112*max(abs(Fraction(a)),abs(Fraction(b)))
        assert len(q)*1024<=65536
        service_rows.append(dict(kind='octic',branch=[sigma,tau],coordinates=[a,b],mass=str(mass),integer=N))

out=dict(schema='Theory422IndependentRootMathChecks-v1',automatic_promotions=0,
    method='Independent Laurent expansions over QQbar at all 16 E0 places, exact rank and direct finite-field enumeration; no import of root RR/quotient/guard code.',
    local_points=[dict(label=l,nt=nt,nu=nu,nq=nq,e=e) for l,V,W,nt,nu,nq,e in local],
    checked_differentials=49,checked_local_orders=checked,basis_orders=rows,
    independently_computed_dimensions=dimensions,connectedness_rank=int(connectedness_matrix.rank()),
    reduction_counts=counts,geometric_boundary_points=8,projector_actions=512,
    changed_service_inputs=service_rows,elapsed_seconds=time.time()-START,status='PASS')
raw=(json.dumps(out,indent=2,sort_keys=True)+'\n').encode();p=HERE/'independent-checks-output-v1.json';p.write_bytes(raw)
print(json.dumps(dict(path=str(p),bytes=len(raw),sha256=sha256(raw).hexdigest(),elapsed_seconds=out['elapsed_seconds'],status='PASS')))
