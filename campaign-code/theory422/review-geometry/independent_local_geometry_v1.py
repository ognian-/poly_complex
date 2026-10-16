from sage.all import *
from pathlib import Path
import json, time
D=Path(__file__).parent; started=time.time()
prior=json.load(open('campaign-code/theory421/geometry/cubic-coordinates-output-v1.json'))
A=PolynomialRing(QQ,8,'a');K=A.fraction_field();P=PolynomialRing(K,6,'x');S=PolynomialRing(QQ,6,'x')
equations=[P(f) for f in prior['equations']]
lifts=[P(f) for f in prior['actual_lift']]
fixed=sum((a*b for a,b in zip(equations,lifts)),P(0))
assert all(c in QQ for c in fixed.coefficients())
new_points=[[1,-2,3,-5,QQ(1)/2,0,4,-3],[-2,3,0,1,QQ(-1)/6,2,-3,5]]
rows=[]
for point in new_points:
    assert 1+3*point[4]!=0
    def specialize(f):
        return S({m:QQ(c.numerator()(point))/QQ(c.denominator()(point)) for m,c in f.dict().items()})
    e=list(map(specialize,equations));I=S.ideal(e[:3]);J=I+S.ideal(e[3])
    assert I.dimension()==4
    assert I.quotient(S.ideal(e[3]))==I
    assert J.dimension()==3 and str(J.hilbert_polynomial())=='3*t^2 + 2*t + 1'
    assert sum((specialize(a)*specialize(b) for a,b in zip(equations,lifts)),S(0))==specialize(fixed)
    rows.append({'parameters':list(map(str,point)),'minor_height':2,'quadric_regular':True,'surface_Hilbert_polynomial':str(J.hilbert_polynomial()),'fixed_cubic_identity':True})
# General second-order constant corrections cannot cancel the node obstruction.
Q=PolynomialRing(QQ,names=('x','y','e','a00','a01','a10','a11','b00','b01','b10','b11'))
x,y,e,*unknown=Q.gens()
A0=diagonal_matrix(Q,[x,y]);B0=diagonal_matrix(Q,[y,x]);N=matrix(Q,[[0,1],[1,0]])
A2=matrix(Q,2,2,unknown[:4]);B2=matrix(Q,2,2,unknown[4:])
obstruction=(A0+e*N+e**2*A2)*(B0-e*N+e**2*B2)-x*y*identity_matrix(Q,2)
residue=obstruction.apply_map(lambda f:f.reduce([x,y,e**3]))
assert residue==-e**2*identity_matrix(Q,2)
R=PolynomialRing(QQ,'z');z=R.gen();prym=[]
for lam in [6,8,12]:
    p=z**38+(2-4*lam)*z**19+1;q=p(z*z)
    assert p.gcd(p.derivative())==1 and q.gcd(q.derivative())==1 and p.gcd(q)==1
    prym.append({'lambda':lam,'coprime_simple_branch_polynomials':True,'degrees':[2,4]})
out={'status':'PASS','new_cubic_fibers':rows,'node_second_order_obstruction':'Even arbitrary second-order entries in both presentation matrices leave -e^2 I after reduction modulo (x,y,e^3); local matrix-factorization lift is obstructed. No global same-W identification follows.','CM19_new_receiver_checks':prym,'automatic_promotions':0,'seconds':time.time()-started}
(D/'independent-local-geometry-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
