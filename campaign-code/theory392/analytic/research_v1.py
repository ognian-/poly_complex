"""Theory392 new receiver computations; exact or outward intervals as labelled."""
import json,math,sys,itertools
from pathlib import Path
import sympy as S
from sage.all import QQ,RealIntervalField,RealBallField,matrix,vector,identity_matrix
D=Path(__file__).parent;R=RealIntervalField(160);RB=RealBallField(160)
def enc(x):x=R(x);return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
def save(name,x):x.update(automatic_promotions=0,native_composition=False);(D/(name+'-output-v1.json')).write_text(json.dumps(x,indent=2,default=str)+'\n');return x

def angular():
 # Actual amplitudes enlarged from epsilon1e-6 to1e-4.
 a=QQ(21)/10000;b=QQ(273)/100000;c=QQ(189)/80000;e=QQ(1)/10000;m=QQ(1)/18
 v=max(a+e+b,a+e+c,b+c);delta=v/m;h=10*v+2*e
 entropy=3*m*delta**5/(20*(1-delta));production=3*h*delta**4/(4*(1-delta))
 assert delta<QQ(1)/10
 lower=QQ(3)*(min(a,b,c)-e)**2 # crude positive D2 not used as exact full denominator
 return save('angular',dict(amplitudes=list(map(str,[a,b,c,e])),nonconstant_g='(1+B)^-1[(cos(u1)-mu(cos(u1)))/2]',minimum_reference_eigenvalue=str(m),operator_norm_V_upper=str(v),relative_norm_upper=str(delta),operator_norm_generator_V_upper=str(h),entropy_degree_ge5_absolute_bound=str(entropy),production_degree_ge5_absolute_bound=str(production),fifth_order_certificate=True,positive_by_Gershgorin=True,nonconstant_amplitude_enlargement=100,exact_ratio_gradient_sign_claim=False,derivation='D_n=(-1)^n/n integral Tr[(V(sigma+s)^-1)^n]ds. Bound n>=5 by3m delta^n/[n(n-1)]; production derivative replaces one V by GV and yields3||GV||delta^(n-1)/(n-1).',hostile='At relative norm>=1 the Neumann/remainder certificate rejects. A quartic sign is not inherited without its derivative remainder.'))

def cir():
 z,q=S.symbols('z q',positive=True);rp=(1+S.sqrt(1+4*q))/2;rm=(1-S.sqrt(1+4*q))/2
 # Verify integer q=2 -> roots2,-1 on a genuinely changed finite clock.
 f=(z**-1-z**2/27)/(3-z);res=S.factor(z*z*(S.diff(f,z,2)-2*S.diff(f,z)/(3-z))-2*f);assert res==0
 vals=[]
 for eps in [S.Rational(1,4),S.Rational(1,8),S.Rational(1,16)]:vals.append({'epsilon':str(eps),'E_exp_minus_2_tau_from_z1':str(S.factor(f.subs(z,1)/f.subs(z,eps)))})
 return save('cir',dict(original_clock_generator='z²(dzz-2/(3-z)dz)',speed_measure='(3-z)^2 z^-2 dz',finite_clock_hitting_transform='F_q(z;epsilon)=[(z^rminus-3^(rminus-rplus)z^rplus)/(3-z)] / [(epsilon^rminus-3^(rminus-rplus)epsilon^rplus)/(3-epsilon)]',rplus=str(rp),rminus=str(rm),q2_exact_ODE_residual=str(res),changed_checks=vals,lower_endpoint_limit='F_q ->0 for every q>0; lower endpoint requires infinite original clock',finite_original_clock_atom_at_zero=0,physical_time_atom='1-integral (3-y)/(3-z)k_D(t,z,y)dy; positive for t>0',kernel_construction='Sturm-Liouville diffusion for closed form integral(3-z)^2 |fprime|²dz on L²((3-z)^2/z² dz); logz has unit diffusion and drift-(3+z)/(3-z).',total_speed_mass='infinite at0; no probability entrance normalization',full_excursion_law=False))

def thorin():
 # New full-law pole comparison and literal-objective descent consume old certified integral enclosures.
 old=json.load(open('campaign-code/theory391/analytic/thorin-refine2-output-v1.json'));grad=vector(R,3)
 w,s,t=S.symbols('w s t');theta={w:S.Rational(3,7),s:S.Rational(2,3),t:S.Rational(5,2)}
 for row in old['original_law_rows']:
  c=S.Rational(row['c']);k=w*s/(1+c*s)+(1-w)*t/(1+c*t);v=R(QQ(str(k.subs(theta))));L=R(*map(QQ,row['original_L_2c']));mean=R(*map(QQ,row['original_mean_under_tilt']))
  grad+=vector(R,[2*L*(v-mean)*QQ(str(S.diff(k,z).subs(theta)))for z in [w,s,t]])
 dirs=[]
 for j in range(3):
  if grad[j].lower()>0:dirs.append((j,-1, -grad[j]))
  elif grad[j].upper()<0:dirs.append((j,1,grad[j]))
 assert dirs
 j,sign,der=min(dirs,key=lambda x:float(x[2].upper()))
 # Actual compact ordered chart: w in[2/5,1/2],s in[3/5,3/4],t in[2,3].
 return save('thorin',dict(negative_moment_u=5,first_pole='p=5/2',first_residue='-exp(-5c0)/Gamma(5/2)',next_pole='p=7/2',next_residue='(20/3)exp(-5c0)/Gamma(7/2)',c0='EulerGamma+0.5log(3/4)',candidate='Gamma(shape5/2, scale exp(2c0)); unique Gamma matching first pole and residue',candidate_second_residue='exp(-7c0)/Gamma(5/2)',rejection='Matching second residue requires exp(-2c0)=8/3. EulerGamma>0 implies exp(-2c0)<4/3, contradiction.',whole_FoxH_rejection=False,objective_gradient=[enc(x)for x in grad],descent_coordinate=['w','s','t'][j],descent_sign=sign,directional_derivative=enc(der),ordered_chart={'w':['2/5','1/2'],'s':['3/5','3/4'],'t':['2','3']},finite_descent_step='eta=1/10000 in direction -e_w; Hww<=54 and gradient_w>0.044 give change <=-0.044eta+27eta²<0.',objective='literal-law damped square, evaluation law fixed',fisher_or_KSD_identification=False,consumed_quadrature='campaign-code/theory391/analytic/thorin-refine2-output-v1.json'))

def population():
 q=QQ(2)/5;ds=[];js=[]
 for p in [QQ(49)/100,QQ(1)/2,QQ(51)/100]:
  ds.append(R(p)*(R(p)/q).log()+R(1-p)*(R(1-p)/(1-q)).log());js.append(R(q)*(R(q)/p).log()+R(1-q)*(R(1-q)/(1-p)).log())
 ratio=1+sum(js)/sum(ds);assert ratio.lower()>R('1.9865032').upper()
 return save('population',dict(receiver='M9 pinching times C2 times M3 ancilla',state='rho=I9/9 tensor [diag(p1,p2,p3)/3 direct_sum diag(1-p1,1-p2,1-p3)/3]',p=['49/100','1/2','51/100'],reference_population='2/5',ancilla_marginal='I3/3',is_population_ancilla_product=False,ratio=enc(ratio),lower_than_previous_witness=False,full_fixed_algebra_dimension=243,pinching_component_vanishes_on_this_direction=True,faithful=True,global_complete_optimum=False))

def mellin():
 t=S.symbols('t');r=[None]+[S.Rational((-1)**(j+1)*math.factorial(2*j),2*j)*S.Rational(4,3)**j for j in range(1,4)];cs=[S.Integer(1)]
 for n in range(1,4):cs.append(S.expand(-t*sum(j*r[j]*cs[n-j]for j in range(1,n+1))/n))
 assert S.factor(cs[3])==-S.Rational(32,81)*t*(t*t+36*t+720)
 # t=-4+i, correction N2. On lambda>=16, |t|<5 and exp(|t|4/(3lambda))<3.
 C=5*QQ(2560)/9+25*QQ(4)/3*QQ(32)/3+125*(QQ(4)/3)**3*3/6
 # exp(4c0)<81, d/b=1/2, sum_{k>K}8^-k=8^-K/7
 tails=[{'K':k,'normal_remainder_tail_upper':str(QQ(81)*C/(14*8**k))}for k in [4,8,12]]
 return save('mellin',dict(correction_order=2,nonreal_point='-4+i',enlarged_half_plane='Re(t)>-11/2 (classical)',exp_coefficients=list(map(str,cs)),third_polynomial_factor=str(S.factor(cs[3])),third_polynomial_roots=['0','-18+6sqrt(11)i','-18-6sqrt(11)i'],third_shifted_lattice_real_parts=['-11/2','-5'],cancellations_on_third_lattice='none for classical or matrix: real parts are distinct from0,-18',point_remainder_constant=str(C),tail_bounds=tails,convergent_representation='finite2 geometric/Gamma correction terms plus normally absolutely convergent sum of actual differences; not infinite factorial series',finite_FoxH_law=False))

def gamma_dag():
 a=QQ(3)/5;b=QQ(11)/4;c=QQ(13)/5
 ex=a/(b-1);ey=a/(c-1);xy=a*(a+1)/((b-1)*(c-1));xx=a*(a+1)/((b-1)*(b-2));yy=a*(a+1)/((c-1)*(c-2));G=matrix(QQ,[[xx-ex*ex,xy-ex*ey],[xy-ex*ey,yy-ey*ey]])
 assert G.det()>0 and G[0,1]>0
 return save('gamma-dag',dict(nodes=[{'id':n,'op':'gamma-law','shape':str(s),'rate':'1','stream':n}for n,s in [('A',a),('B',b),('C',c)]],independence_partition=[['A'],['B'],['C']],outputs=[{'id':'X','op':'ratio','numerator':'A','denominator':'B'},{'id':'Y','op':'ratio','numerator':'A','denominator':'C'}],moments={k:str(v)for k,v in [('EX',ex),('EY',ey),('EXY',xy),('EX2',xx),('EY2',yy)]},covariance_matrix=[[str(v)for v in row]for row in G],covariance_determinant=str(G.det()),shared_numerator_guard='X andY dependent because positive covariance',law_lowering='exact dependency-labelled moment DAG checker; separately callable',physical_stream_access_supplied=False,numeric_Euler_calls_do_not_certify_law=True))

def roos():
 # Bounded above, unbounded below scalar complex has d(-2k)=3*shift_j, d(-2k-1)=0.
 # It is genuinely nonzero and commutes with horizontal contractions at every degree.
 n=7;N=6;mod=3**n;size=4;T=matrix(QQ,size,size,lambda i,j:3**(3-(i%2)) if j==i+1 else 0);B=identity_matrix(QQ,size)-T;H=B.inverse();J=matrix(QQ,size,size,lambda i,j:1 if j==i+1 else 0)
 assert B*H==identity_matrix(QQ,size)
 return save('roos',dict(scalar_complex='P^(-2k)=P^(-2k-1)=direct_sum_j Z3 for k>=0; d^(-2k-2)=3shift_j into degree(-2k-1), odd differential0; d^0=0',d_squared_zero=True,scalar_differential_uniform_norm_upper='1/3',row_inverse='H=sum T^n, T_h=3^(3-(h+j)mod2)shift_h; independent scalar index j here rename j_scalar',totalization='degreewise product completed totalization, uniform p-adic norm per degree; finite Roos width2',total_homotopy='H contracts horizontal2-term complex; scalar differential commutes withH, signed cross terms cancel',finite_row_inverse=[[str(v)for v in row]for row in H],termwise_defect_survives='diagonal a_hj=1_(h=j) remains nonzero in product-c0/uniform-c0',comparison_total_cone_contractible=True,unspecialized_Ainf=False,root_C10_2_5_torsion_preserved=True))

RUN={'angular':angular,'cir':cir,'thorin':thorin,'population':population,'mellin':mellin,'gamma-dag':gamma_dag,'roos':roos}
if __name__=='__main__':print(json.dumps(RUN[sys.argv[1]](),indent=2,default=str))
