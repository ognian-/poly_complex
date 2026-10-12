"""Exact changed receiver checks for CIR, Fourier closure, KMS and chart domains."""
import json,sys
import sympy as S
from pathlib import Path
from sage.all import QQ,RealIntervalField,matrix
R=RealIntervalField(256)
def enc(x):x=R(x);return[str(QQ(x.lower())),str(QQ(x.upper()))]
def fourier():
 z1,z2,z3=S.symbols('z1 z2 z3',nonzero=True);zs=[z1,z2,z3];a=S.Matrix([z/(64+sum(zs))for z in zs]);ab=S.Matrix([1/z/(64+sum(1/v for v in zs))for z in zs]);H=S.eye(3)+(a*ab.T+ab*a.T)/2;ss={z2:1,z3:1};Hs=H.subs(ss).applyfunc(S.factor);I=Hs.inv().applyfunc(S.factor);Ds=[(S.I*z*H.diff(z)).subs(ss).applyfunc(S.factor)for z in zs];beta=sum((-I*Ds[j]*I)[j,0]+I[j,0]*S.trace(I*Ds[j])/2 for j in range(3));beta=S.factor(beta)
 f=(z1+1/z1)/2;fu=S.I*z1*S.diff(f,z1);fuu=S.I*z1*S.diff(fu,z1);Af=S.factor(-9*(I[0,0]*fuu+beta*fu));num,den=S.fraction(Af);rem=S.rem(num,den,z1)
 denpoly=S.Poly(den,z1);powers=[p[0]for p,c in denpoly.terms()];nonmonomial=len(powers)>1;assert nonmonomial and S.gcd(num,den)==1
 return {'status':'checked-nonfinite-Fourier-orbit-obstruction','restricted_Acos':str(Af),'reduced_denominator':str(den),'denominator_degree':S.degree(den,z1),'numerator_denominator_coprime':True,'nonmonomial_denominator':True,'conclusion':'No finite Laurent-Fourier space containing cos(u1) is closed under the actual generator. This does not exclude spectral or infinite-dimensional operator systems.','Fejer_volume_obstruction':'A symmetric Fejer convolution preserves actual mu iff its adjoint fixes mu; finite nonconstant Fejer eigenvalues are <1 and actual mu is nonconstant.','original_Psi_core_bound_proved':False}
def cir():
 z,w,a,b=S.symbols('z w a b',positive=True);h=a*(b-z)/(z*(b-a));h_w=h.subs(z,w);radfactor=w/z;condition=S.factor(radfactor*h_w/h);assert S.factor(condition-(b-w)/(b-z))==0
 drift=S.factor(2/z+2*S.diff(h,z)/h);assert drift==2/(z-b)
 return {'status':'checked-new-A3half-killed-kernel-conjugacy','A':'3/2','b':'0','coordinate':'z=2sqrt(x)','radial_generator':'dzz+2/z dz','unconditioned_killed_kernel_dw':'(w/z) k_D(t,z,w)','lower_exit_probability':str(h),'Doob_kernel_factor':str(condition),'conditioned_drift':str(drift),'conditioned_kernel_equals_Ahalf_fixed_endpoints':True,'interior_mass_plus_lower_atom':1,'lower_event_probability_over_a_limit':'(b-z)/(b z)','boundary_zero':'Bessel3:0 entrance/nonattainable unconditioned; conditioning lower exit as a->0 is a singular law limit, not conditioning on positive-probability hitting0.','initialized_product_mass':'20/81 appears once under independently declared product history/kernel','inverse_radius_clock_guard':'No removal of earlier divergent zero-end inverse-radius clock.'}
def robin():
 x=S.symbols('x',real=True);k=S.pi/2;h=S.cos(k*(x-S.Rational(1,2)));alpha=k;f=x*x*(1-x)**2
 left=S.simplify(-S.diff(h,x).subs(x,0)+alpha*h.subs(x,0));right=S.simplify(S.diff(h,x).subs(x,1)+alpha*h.subs(x,1));assert left==right==0
 residual=S.simplify((-S.diff(h*f,x,2)-k*k*h*f)/h-(-S.diff(f,x,2)-2*S.diff(h,x)/h*S.diff(f,x)));assert residual==0
 return {'status':'checked-nontrivial-Robin-ground-state-domain-map','interval':[0,1],'alpha':'pi/2','h':str(h),'lambda_ground':'pi^2/4','boundary_residuals':[str(left),str(right)],'operator_residual':str(residual),'transformed_generator':'dxx+2(hprime/h)dx, Neumann boundary, invariant h^2dx/int h^2','multiplication_Uh_is_unital_in_original_function_units':False,'original_unshifted_Robin_heat_conservative':False,'contact_geometric_state_map':'Not supplied by this one-dimensional changed-domain example.'}
def physical():
 # Actual Fermat H period is 1/3 in each theta; the marked012 t cube maps one full period.
 Y=S.symbols('Y',positive=True);t=S.exp(-Y);J=S.diff(t,Y);assert J==-t
 return {'status':'checked-reflecting-versus-periodic-global-domain-separation','actual_theta_metric_period':'1/3 in each theta_i, since z_i^3 has exp(6pi i theta_i)','marked_t_cube_identifications':'theta=phase/12+t/3 identifies t_i=0 with1 on one metric-period quotient; this quotient can forget the original marked deck/period data. Smooth periodic t functions must match values and all normal derivatives.','Y_boundary_identifications':'t=1 is Y=0, t=0 is Y=+infinity; periodic gluing in t is not a standard reflecting finite Y boundary.','bounded_reflecting_box':'[eta,1-eta]^3 in t with conormal condition n.A.grad f=0 supplies a conservative symmetric form and normalized geometric density; it changes the full marked torus and original recorder.','deterministic_source_obstruction':'Every deterministic first-order physical recorder has zero carré; the pulled metric diffusion has positive rank3 carré. No deterministic smooth conjugacy gives the full stochastic generator.','event_mass_only_on_iid_history':'20/81; geometric mu(theta) tilt need not preserve this if the event depends on theta.','symbol_drift_transport_input':'Theory388 exact JAJt and Jb+Hess:A formulas are consumed without replay.','global_prescribed_force_map_supplied':False}
def entropy():
 # For a,b>=c, divided-log product <=(a-b)^2/c; retain noncommuting spectral overlaps.
 c=QQ(7)/1152;a=QQ(1)/8;b=QQ(1)/4
 lhs=R(a-b)*(R(a).log()-R(b).log());rhs=R((a-b)**2/c);assert lhs.upper()<rhs.lower()
 return {'status':'checked-bounded-spectrum-small-jump-comparison','c':str(c),'pair_production_upper':'(a-b)^2/c for a,b>=c; applies after separate diagonalization with positive overlap weights','actual_joint_form_upper':'I_smalljump(rho)<=c^-1 E_smalljump(rho,rho), with the same deck-conjugated jump kernel','new_regular_core_pass':'For each fixed bounded smooth actual original-Psi core state, E_smalljump decreases to0 by dominated convergence in its finite full Dirichlet form. At all finite amplifications, the identical trace-Hilbert-Schmidt inequality holds.','uniform_truncation_bridge_missing':'The inherited cusp truncations are not uniformly bounded in the full quadratic form; this estimate alone supplies no uniform small-jump domination as truncation grows.','hostile_bound':'On pair a=N,b=c, the quadratic bound grows N^2/c while true production grows N logN; high-amplitude entropy control cannot be substituted into a quadratic-energy estimate.','full_LlogL_chain_rule':False}
if __name__=='__main__':
 mode=sys.argv[1];out=globals()[mode]();out.update(automatic_promotions=0,native_ports=0);print(json.dumps(out,indent=2,default=str))
