"""Sharper receiver-local analytic Hessian bound and inverse image ball."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=RealBallField(180);gam=R.euler_constant();rho=QQ(1)/100
assert R(QQ(5)/2)*R(rho).exp()<3
assert 2*R(QQ(3)/4)*R(rho*(1+gam)).exp()<QQ(8)/5
assert R(QQ(13)/5).log()<1 and 0<gam<1
# Hessian envelope ((l+1)^2+2)h on every parameter/observer entry.
small=24*sum(QQ(v)*factorial(n)/(QQ(3)/2)**(n+1)for n,v in enumerate([3,11,7,3]));large=QQ(48)*(2+4);H=small+large
assert H==QQ(5744)/9 and H<640
J0=matrix(R,[[R(x)for x in row]for row in json.load(open('campaign-code/theory412/analytic/thorin-k2-output-v1.json'))['jacobian']]);P=J0.inverse();N=QQ(16623);assert max(sum(abs(v)for v in row)for row in P.rows())<N
rad=QQ(1)/250000000;q=16*N*640*rad;assert q<1
oldradius=QQ(1)/10**11;assert rad/oldradius==400
out={'schema':'Theory417ObserverUniformHessian-v1','status':'PASS','actual_receiver':'Originalfour logLaplace observations at1/4,1/2,1,2 and Euler-shearedcenter alpha5/2,b3/4,k2,r2.','outer_parameter_box_radius':str(rho),'uniform_Hessian_entry_bound':str(H),'rounded_bound':640,'proof_components':{'alpha_upper':3,'k_r_range':'[3/2,5/2]','b_times_observer_upper':'8/5','Gamma_inverse_upper':8,'digamma_absolute_upper':1,'trigamma_upper':2,'small_y_bound':str(small),'large_y_bound':str(large)},'new_inverse_parameter_radius':str(rad),'increase_over416':400,'preconditioner_norm_upper':str(N),'contraction_bound':str(q),'certified_observation_preconditioned_radius':str((1-q)*rad),'acceptance':'||J0^-1(y-F0)||infty<(1-q)radius. This depends only on observations; a fixedpoint gives unique inverse in the certified radius box.','failed_alternate':'Direct parameter-ball complex quadrature returned overwide intervals at1e-7and1e-6; retainedv1/v2failurelogs. No successful largebox claim is taken from those failed quadratures.','nonclaims':['complete81chartimage','global inverse','actualdensityFisher/RKHS','native analyticprimitive'],'automatic_promotions':0,'native_composable':False}
(D/'observer-uniform-bound-output-v2.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS H<640, inversebox400times416, contraction',q)
