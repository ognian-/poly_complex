"""Pull the actual371 inverse-cubic scalar jet through the actual cubic chart overlap."""
from common_v1 import *
import sympy as S

def run(d):
 strict(d,'schema base_y coefficients field','Theory387Original371RuledJet-v1');y0=rational(d['base_y']);aa=list(map(rational,d['coefficients']))
 if not Q(0)<y0<Q(1,8)or len(aa)!=3 or not all(0<a<=8 for a in aa)or d['field']!='real-characteristic-zero':raise ValueError('actual local strip and scalar signature')
 path=ROOT/'campaign-code/theory371/geometry/inverse-cubic-third-jet-v1.json';old=json.load(open(path));y,a1,a2,a3,t=S.symbols('y a1 a2 a3 t');env={'y':y,'a1':a1,'a2':a2,'a3':a3};bs=[S.sympify(v,locals=env)for v in old['output_jet']];x0=y+y**3;xs=x0+a1*t+a2*t*t+a3*t**3;zs=y+sum(b*t**(i+1)for i,b in enumerate(bs));Ws=xs+zs**3
 coeff=[S.factor(S.expand(Ws).coeff(t,j))for j in range(1,4)];assert all(S.simplify(c-(2*a-b))==0 for c,a,b in zip(coeff,[a1,a2,a3],bs))
 J=S.Matrix([[1,0],[3*y*y,1]]);dual=J.inv().T;G=J.inv().T*J.inv();assert S.simplify(J.T*G*J)==S.eye(2)
 lower=S.factor(coeff[2]-(a3+3*y*y*bs[2]));assert S.simplify(lower-(6*y*bs[0]*bs[1]+bs[0]**3))==0
 sub={y:S.Rational(str(y0)),a1:S.Rational(str(aa[0])),a2:S.Rational(str(aa[1])),a3:S.Rational(str(aa[2]))};res=S.factor(lower.subs(sub));assert res!=0
 return dict(status='checked-original371-full-jet-pullback',original_371_pin={'path':str(path.relative_to(ROOT)),'sha256':hashlib.sha256(path.read_bytes()).hexdigest()},source_scalar_receiver='real h+h³=x, hprime>0; input x(t)=x0+a1t+a2t²+a3t³',actual_chart_curve='z=h(x), first-chart w=x; second-chart W=x+h³=2x-h',source_coefficients=list(map(str,bs)),second_chart_coefficients=list(map(str,coeff)),full_third_coefficient_lower_jet_correction=str(lower),same_correction_at_declared_original_input=str(res),covector_transition=str(dual),covariant_metric=str(G),metric_variance_check=True,top_only_jet_substitution_rejected=True,field='real characteristic0; factorial2,6 divisions retained',local_overlap_only=True,original371_native_law_adapter=False,automatic_promotions=0)
if __name__=='__main__':cli(run)
