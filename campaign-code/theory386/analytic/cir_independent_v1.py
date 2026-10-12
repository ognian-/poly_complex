"""Independent duration and inverse-radius killing on the actual CIR segment."""
from common_v1 import *
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','A','b','epsilon','x','R','duration','clock','localtime_convention'} or d['schema']!='Theory386CIRIndependent-v1':raise ValueError('schema')
 A,b,e,x,R0,lam,kap=[rational(d[k]) for k in ['A','b','epsilon','x','R','duration','clock']]
 if not (0<A<1 and 0<b<=8 and 0<e<x<R0<=32 and 0<=lam<=8 and 0<kap<=16):raise ValueError('actual positive interior segment')
 if d['localtime_convention']!='n(T_h<zeta)=1/scale(h)':raise ValueError('local time convention')
 r=(1-ri(A)+((1-ri(A))**2+4*ri(kap)).sqrt())/2
 aa=r+ri(lam/b);cc=ri(A)+2*r
 def fundamental(z):
  zz=C(B(ri(b*z)));fac=C(B(ri(z)))**C(B(r))
  return (fac*zz.hypergeometric([C(B(aa))],[C(B(cc))])).real(),(fac*zz.hypergeometric_U(C(B(aa)),C(B(cc)))).real()
 Me,Ue=fundamental(e);Mx,Ux=fundamental(x);MR,UR=fundamental(R0)
 det=Me*UR-Ue*MR
 if det.contains_zero():raise ValueError('boundary determinant unresolved')
 f=(Mx*UR-Ux*MR)/det
 if R(f).lower()<0 or R(f).upper()>1:raise ValueError('transform enclosure unresolved')
 # At R an omitted downcrossing contribution is at most P_x(T_R<T_e).
 # Scale density z^-A exp(bz); numerator <=(x-e)e^-A exp(bx).
 tail=ri((x-e)/((R0-x)/2))*ri(R0/e)**ri(A)*(-ri(b*(R0-x)/2)).exp()
 tail=R(0,min(R(1).upper(),tail.upper()))
 return dict(status='checked-independent-CIR-BVP',positive_root=enc(r),kummer_a=enc(aa),kummer_c=enc(cc),transform_exit_at_epsilon=enc(f),boundary_determinant=enc(det),duration_parameter=str(lam),clock_parameter=str(kap),independent_parameters=True,whole_downcrossing_transform_enclosure=[enc(f)[0],enc(R(f)+tail)[1]],upper_boundary_omission=enc(tail),ode_coefficients='r(r+A-1)-clock=0; z v\'\' +(A+2r-z)v\' -(r+duration/b)v=0',interior_excursion_interface='Markov segment from attained height x, stopped on {epsilon,R}, with the original scale/local-time convention',zero_endpoint_clock='infinite at both excursion endpoints',autonomous_fraction_semigroup=False)
if __name__=='__main__':cli(run)
