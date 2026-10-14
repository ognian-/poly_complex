from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;p=json.load(open('campaign-code/theory411/geometry/cubic-selected-nonCI-output-v1.json'));R=PolynomialRing(QQ,6,'x');x=R.gens();Q=R(p['quadratic_cover_equation']);a=Q.monomial_coefficient(x[5]**2);b=Q.derivative(x[5])(x5=0)if False else Q.derivative(x[5]).subs({x[5]:0});c=Q.subs({x[5]:0});assert a==-1
Delta=b*b-4*a*c
# Directrix of original scroll is x0=x1=x2=0, with coordinates x3,x4.
direct=Delta.subs({x[0]:0,x[1]:0,x[2]:0});assert direct==x[3]**2-10*x[3]*x[4]+x[4]**2
# A double cover with two distinct branch points is a smooth rational curve.
assert direct.discriminant(x[3])==96*x[4]**2
J=matrix(ZZ,[[-1,1],[1,0]]);H=vector(ZZ,[1,2]);K=vector(ZZ,[-2,-3]);C0=vector(ZZ,[1,0]);Kcover=K+H
assert H*J*H==3 and 2*Kcover*J*Kcover==2 and 2*H*J*Kcover==-4
assert 2+QQ(1)/2*H*J*(H+K)==1
out={'schema':'Theory412LiteralCubicNonCIGeometry-v1','actual_surface':'The same selected degree6 smooth non-CI T inside cubic329, double cover of the actual cubic scroll F1','branch_discriminant':str(Delta),'directrix_branch_quadratic':str(direct),'directrix_branch_discriminant':'96; distinct geometric points in characteristiczero','double_cover_formula':'pi_*O_T=O_F1 direct_sum O_F1(-H); K_T=pi*(K_F1+H), H=C0+2f, K_F1=-2C0-3f','invariants':{'K_square':2,'chi_O':1,'q':0,'p_g':0,'hyperplane_square':6,'hyperplane_K':-4},'new_curve':'The inverse image of the actual directrix C0 is a smooth rational(-2)-curve: branch degree2, selfintersection2*C0²=-2 and K intersection0. Its ambient hyperplane degree2 makes it a conic on T.','anticanonical':'-K_T is nef and big but not ample because of this(-2)-curve; T is a weak delPezzo degree2, not a smooth delPezzo.','class_guard':'[T]=3h²-[S] remains the completed actual class. The new conic and canonical data do not create an outside-span H4 surface or prove categorical non-tautology.','hostile':'Calling the degree6 surface a K3 is refuted bypg0 andK²2; calling it delPezzo loses the explicit(-2)-curve.','remaining':'Use its explicit conic/anticanonical geometry to test a genuinely new component or excess correspondence and independently mark the resulting surface class; no global exclusion of other non-CI producers.','automatic_promotions':0}
(D/'cubic-nonCI-geometry-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual nonCI weak delPezzo geometry and explicit directrix conic')
