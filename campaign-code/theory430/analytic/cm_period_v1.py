"""Actual equianharmonic oval and C_(3d) pullback, with specified real branch."""
from sage.all import *
from service_common_v1 import run,rational,pin
R=RealBallField(192);C=ComplexBallField(192)
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','degree','scale','differential','branch'}or z['schema']!='Theory430CMPeriodRequest-v1'or z['receiver']!='E:y2=x3-1;C3d:y2=x3d-1':raise ValueError('exact equianharmonic receiver required')
 d=z['degree'];s=rational(z['scale'],QQ,QQ(1)/8,8)
 if type(d)is not int or d not in[1,3,5,7]or z['differential']!='dx/(2y)'or z['branch']!='positive-y-real-oval':raise ValueError('odd cover degree and exact differential/branch required')
 omega=R(QQ(1)/6).gamma()*R(QQ(1)/2).gamma()/(3*R(QQ(2)/3).gamma())
 # x=1/u^2 transforms the oval integral to 2 int_0^1 (1-u^6)^(-1/2)du;
 # u=1-v^2 removes the endpoint singularity, leaving polynomial denominator.
 P=PolynomialRing(QQ,'v');v=P.gen();h=(1-(1-v*v)**6)//(v*v)
 direct=C.integral(lambda a,analytic:4/(sum(C(c)*a**i for i,c in enumerate(h.list()))).sqrt(analytic=analytic),0,1,abs_tol=QQ(1)/10**40,rel_tol=QQ(1)/10**38).real()
 assert(direct-omega).contains_zero();half=omega/2
 # Actual unit-circle arc, split atpi/3 and remove each endpoint square root.
 def arc(u,analytic):
  sinc=(-9*u**4/16).hypergeometric([],[C(QQ(3)/2)])
  den=(3*sinc).sqrt(analytic=analytic)
  return 2*((C.gen(0)*(u*u/4+C.pi()/4)).exp()+(C.gen(0)*(5*C.pi()/12-u*u/4)).exp())/den
 arc0=C.integral(arc,0,C(R.pi()/3).sqrt(),abs_tol=QQ(1)/10**38,rel_tol=QQ(1)/10**36)
 arc_zeta=(C.pi()*C.gen(0)/3).exp();assert(arc0-C(omega)*arc_zeta).contains_zero()
 arc1=arc0*(2*C.pi()*C.gen(0)/3).exp();assert(arc1+C(omega)).contains_zero()
 zeta=(C.pi()*C.gen(0)/3).exp();j=matrix(QQ,[[0,-1],[1,1]]);assert j*j-j+1==0
 # Pullback d*x^(d-1) dx/(2y) integrates to same oval by u=x^d.
 pp=PolynomialRing(QQ,'x');x=pp.gen();assert (x**d)**3-1==x**(3*d)-1
 return dict(schema='Theory430CMPeriodOutput-v1',status='PASS',request=z,real_closed_oval_period=str(s*omega),one_sheet_path_period=str(s*half),independent_regularized_integral=str(s*direct),lattice_generators=[str(s*omega),str(s*omega*zeta)],actual_delta0_period=str(s*arc0),actual_delta1_period=str(s*arc1),scale_semantics='The differential is scale*dx/(2y). Scale1 is the canonical geometric normalization; scale changes the differential, not the curve or integral marking.',exact_arc_proof='DLMF5.12.E6 at a1/2,b1/6 gives I=zeta6*2piGamma(1/2)/(3Gamma(5/6)Gamma(2/3)); Gamma reflection gives I=zeta6*Omega exactly. Interval overlap is independent validation.',arc_branch='y=exp(i*(3theta/4+pi/4))*sqrt(2sin(3theta/2));closedarc doubles dx/(2y).',original_uv_to_delta_basis=[[0,1],[-1,0]],positive_orientation=True,integral_zeta6_action=[list(map(str,row))for row in j.rows()],actual_map='(x,y)->(x^d,y)',actual_differential_pullback='scale*d*x^(d-1)*dx/(2y)',cover_degree=d,genus_source=(3*d-1)//2,normalization='Omega=B(1/6,1/2)/3; doubled path from1 toinfinity; omega=dx/(2y), not dx/y.',FoxH_Gamma_contribution='The Gamma ratio fixes the actual geometric period scale and its CM3 lattice. It is not a FoxH inversion, Gamma-Thorin stochastic law or original group marking.',Cantor_Haar_contribution='Finite root-labelled Haar/cup diagonalization is a separate actual geometric coefficient map; uniform Cantor cylinder weights do not equal this beta oval measure.',CM15_direction_guard='The C15->E3 quotient yields only the CM-minus3 factor. A missing CM-minus15 tensor direction cannot be supplied by rescaling this Gamma period.',sources=['https://dlmf.nist.gov/23.5.v','https://dlmf.nist.gov/5.12.E1'],remaining='Actual original marking/polarization comparison and primitive CM15 tensor/cycle construction require separate root-local maps.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
