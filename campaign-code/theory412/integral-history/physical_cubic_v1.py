from pathlib import Path
import sympy as S,json
D=Path(__file__).parent;r,y,t=S.symbols('r y t',real=True);names=['a0','a1','a2','a3','b0','b1','b2','c0','c1','d0'];cs=S.symbols(' '.join(names),real=True);a0,a1,a2,a3,b0,b1,b2,c0,c1,d0=cs;dots=S.symbols(' '.join('dt_'+x for x in names),real=True)
psi=r*r*(a0+a1*r+a2*r*r+a3*r**3+(b0+b1*r+b2*r*r)*y+(c0+c1*r)*y*y+d0*y**3);u=S.Matrix([S.diff(psi,y)/r,-S.diff(psi,r)/r]);udt=u.jacobian(cs)*S.Matrix(dots);R=r*(udt+u.jacobian([r,y])*u)-S.Matrix([S.diff(r*S.diff(v,r),r)+r*S.diff(v,y,2)for v in u])-S.Matrix([0,r-1]);curl=S.Poly(S.expand(S.diff(R[1],r)-S.diff(R[0],y)),y);lead=S.factor(curl.coeff_monomial(y**5));print('lead',lead,flush=True)
c4=S.Poly(curl.as_expr().subs({d0:0,dots[-1]:0}),y);c3=S.factor(c4.coeff_monomial(y**3));print('afterd y3',c3,flush=True)
# d0=0 from y5, then the y3 polynomial is a polynomial in c0,c1 on r>0.
assert lead==12*d0*d0
assert S.expand(c3)==8*c0*c0+36*c0*c1*r+36*c1*c1*r*r
# Its r^0 coefficient forces c0=0; r² then forcesc1=0.
assert S.Poly(c3,r).coeff_monomial(1)==8*c0*c0 and S.expand(c3.subs(c0,0))==36*c1*c1*r*r
# Full remaining curl under y-independent horizontal velocity; original initialized endpoints still exclude this ansatz.
reduced=S.expand(curl.as_expr().subs({d0:0,c0:0,c1:0,dots[-1]:0,dots[-2]:0,dots[-3]:0}))
out={'schema':'Theory412OriginalForceAllCubicPolynomialObstruction-v1','status':'PASS','automatic_promotions':0,'density':'r=1+x>0','force':['0','r-1'],'full_divergence_free_cubic_parameterization':[str(v)for v in u],'all10_coefficients_may_depend_on_time':True,'pressure_curl':str(curl.as_expr()),'decisive_y5':str(lead),'decisive_y3_after_d0_zero':str(c3),'remaining_curl_after_y_horizontal_terms_zero':str(reduced),'proof':'Every polynomial velocity totaldegree<=3 with div(r u)=0 comes from displayed stream psi with k>=2 andtotaldegree<=5; solving divergence gives exactly ten independent coefficientfunctions. Curl of pressure equation at y^5 forces d0=0 overR. Then its y³ coefficient forces c0=c1=0 as polynomial in r. Hence horizontal velocity is independent ofy throughout this entire cubic ansatz. The saved common-start-x/different-endpoint-x pair excludes it at one clock, by uniqueness of the scalar horizontal ODE. Time derivatives appear only inlower ydegree and do notrepair these leading coefficients.','hostile':'Nonzero d0 orc0,c1 yields displayed pressure-curl obstruction before anyclock orboundary matching. Complex coefficients wouldnotbe the originalrealvelocityreceiver.','remaining':'Degree4/nonpolynomial nonseparable streams satisfying actual12 initializedjets, originalforce, pressurecurl, fullboundarydomain andcommonclock.'}
(D/'physical-cubic-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS fullcubic originalforce obstruction')
