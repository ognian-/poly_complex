"""Independent polynomial checks for the literal section trace and scroll ideal."""
from sage.all import PolynomialRing, QQ
from theory257_adjudication import ROOT,install,json_data
import json

def check():
    r=PolynomialRing(QQ,names=('x1','x3','x4','x5','t'));x1,x3,x4,x5,t=r.gens()
    f=(-x1)**3+x1**3+(-x3-t*x4)**3+x3**3+x4**3+x5**3
    g=-3*t*x3*x3*x4-3*t*t*x3*x4*x4+(1-t**3)*x4**3+x5**3
    assert f==g
    base=g.derivative(x4).subs({x3:-t*x4/2,x5:0})
    assert base==3*x4**2*(1-t**3/4)
    z=PolynomialRing(QQ,names=tuple('x'+str(i) for i in range(6)));x=z.gens()
    q1=x[0]*x[2]-x[1]**2;q2=x[0]*x[4]-x[1]*x[3];q3=x[1]*x[4]-x[2]*x[3]
    assert x[3]*q1-x[1]*q2+x[0]*q3==0
    assert x[4]*q1-x[2]*q2+x[1]*q3==0
    d=json.loads((ROOT/'theory329-scroll-receiver.json').read_text());F=z(d['integral_cubic'])
    assert F.subs({x[0]:0,x[2]:0})!=0
    out={'schema':'Theory329IndependentGeometricPolynomialChecks-v1',
        'proper_section_expansion':True,'critical_base_curve_condition':'t^3=4',
        'hilbert_burch_syzygies_checked':2,'h2_linear_section_proper':True,
        'full_geometric_proof_replaced_by_CAS':False,'automatic_promotions':0}
    install('theory329-native-geometry-independent.json',json_data(out));print('PASS actual polynomial sections and syzygies')
if __name__=='__main__':check()
