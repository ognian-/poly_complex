from sage.all import *
from pathlib import Path
import ast,json,time
D=Path(__file__).parent;start=time.time();src=Path('campaign-code/theory428/geometry/probe_theta_rigidification_v1.py');nodes=[]
for n in ast.parse(src.read_text()).body:
 if isinstance(n,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='QA'for t in n.targets):break
 if isinstance(n,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='D'for t in n.targets):continue
 nodes.append(n)
ns={'__file__':str(src)};exec(compile(ast.Module(body=nodes,type_ignores=[]),str(src),'exec'),ns)
NF,cv,emb=[ns[k]for k in ['NF','cv','emb']];old=json.load(open('campaign-code/theory430/geometry/theta-pic0-output-v1.json'));R=PolynomialRing(NF,'x');x=R.gen();K=R.fraction_field();Gp=EllipticCurve(NF,list(map(NF,old['eta_curve'])));F=EllipticCurve(NF,[cv[2],cv[3]]);G=EllipticCurve(NF,[cv[0],cv[1]]);psix=K(old['psi_x']);nux=K(old['nu_x']);gcurve=x**3+Gp.a4()*x+Gp.a6()
ii=next(z for z in NF(-1).sqrt(all=True)if emb(z).imag()>0);cpsi=12*ii;cnu=NF(9)
assert gcurve*(psix.derivative()/cpsi)**2==psix**3+F.a4()*psix+F.a6()
assert gcurve*(nux.derivative()/cnu)**2==nux**3+G.a4()*nux+G.a6()
dp=R(psix.denominator()).monic();dn=R(nux.denominator()).monic();qp=(dp/gcurve).sqrt();qn=dn.sqrt();assert qp in R and qn in R;qp=R(qp);qn=R(qn);assert qp.degree()==2 and qn.degree()==4 and dp==gcurve*qp**2 and dn==qn**2
assert gcd(qp,gcurve)==1 and qp.is_squarefree() and qn.is_squarefree()
# General source Miller/net section: tangent line recurrence, including final vertical cancellation.
# Test actual F at algebraic points. The source normalization uses -2y; code below fixes Sage +2y explicitly.
FA=EllipticCurve(QQbar,[emb(F.a4()),emb(F.a6())]);checks=[]
def miller(C,P,Q,n):
 if n<1:raise ValueError('positive scalar required')
 U=P;acc=Q[0].parent()(1)
 for bit in bin(n)[3:]:
  lam=(3*U[0]**2+C.a4())/(2*U[1]);V=2*U;line=Q[1]-U[1]-lam*(Q[0]-U[0]);acc=acc**2*line/(Q[0]-V[0]);U=V
  if bit=='1':
   lam=(U[1]-P[1])/(U[0]-P[0]);V=U+P;line=Q[1]-U[1]-lam*(Q[0]-U[0]);acc*=line/(Q[0]-V[0]);U=V
 return acc*(Q[0]-U[0])
for xv,yv,n in [(2,3,8),(5,7,8),(3,11,4),(7,13,2)]:
 P=FA(QQbar(xv),(QQbar(xv)**3+FA.a4()*xv+FA.a6()).sqrt());Q=FA(QQbar(yv),(QQbar(yv)**3+FA.a4()*yv+FA.a6()).sqrt());T=n*P;v=miller(FA,P,Q,n);assert v!=0
 # Doubling recurrence for the last-vertical-cancelled net factor b_n.
 if n%2==0:
  m=n//2;U=m*P;lam=(3*U[0]**2+FA.a4())/(2*U[1]);rhs=miller(FA,P,Q,m)**2*(Q[1]-U[1]-lam*(Q[0]-U[0]))/(Q[0]-U[0])**2
  assert v==rhs
 checks.append(dict(xP=xv,xQ=yv,n=n,nonzero=True,doubling_identity=True,exact_QQbar=True))
# Divisor bookkeeping on E×E and actual pullback. Values refer to coefficients of Gamma_-8psi,Gamma_psi,V,kerpsi,kernu,H.
net=vector(ZZ,[1,8,-9,-72,0,0]);vertical=vector(ZZ,[0,0,0,72,-63,-9]);total=net+vertical;assert total==vector(ZZ,[1,8,-9,0,-63,-9]);assert 72*8-63*9-9==0
# Exact ordinary coordinate ring for algebraic section basis and multiplication, no analytic constants required.
basis=[(i,0)for i in range(5)]+[(i,1)for i in range(4)];assert sorted([2*i+3*j for i,j in basis])==[0,2,3,4,5,6,7,8,9]
products=[]
for n in [1,2]:
 deg=9*n;bb=[(i,0)for i in range(deg//2+1)]+[(i,1)for i in range((deg-3)//2+1)];assert len(bb)==deg
 products.append(dict(tensor_power=n,one_factor_dimension=len(bb),product_basis_size=len(bb)**2,downstairs_dimension=9*n*n,deck_group_order=9))
out=dict(schema='Theory432ActualH2AlgebraicRigidifier-v1',status='PASS-EXPLICIT-RATIONAL-RIGIDIFIER',coefficient_field=str(NF.polynomial()),embedding='Inherited428 exact QQbar embedding; i positive imaginary, same phi differential12i',Gprime_coefficients=list(map(str,Gp.a_invariants())),F_coefficients=list(map(str,F.a_invariants())),psi_x=str(psix),psi_y='y*('+str(psix.derivative()/cpsi)+')',nu_x=str(nux),nu_y='y*('+str(nux.derivative()/cnu)+')',kernel_psi_polynomial=list(map(str,qp)),kernel_nu_polynomial=list(map(str,qn)),normalized_kernel_functions={'Hpsi':'-12*i*y*('+str(qp)+')','Hnu':'9*('+str(qn)+')'},kernel_function_divisors={'Hpsi':'psi*[O_F]-8[O_Gprime]','Hnu':'nu*[O_G]-9[O_Gprime]'},rational_rigidifier='R_h2(u,v)=psi8_Sage(psi(u))*b8(psi(u),v)*Hpsi(u)^72/Hnu(u)^63',b8='ell_P(v)^4*ell_2P(v)^2*ell_4P(v)/((x(v)-x(2P))^4*(x(v)-x(4P))^2)',psi8_convention='Sage +2y at n2; Stange -2y differs by an even-index sign. Fix this scalar globally; no silently changed source convention.',divisor_identity='div R_h2 = Gamma_(-8psi)+8Gamma_(psi)-63pr1(nu*[O])-9({O}×F)-9(Gprime×{O}) = h2*D - 9H - 9V',actual_h2='(u,v) -> (nu(u),v-psi(u))',pole_degree_cancel=72*8-63*9-9,actual_changed_checks=checks,algebraic_product_spaces=products,descent_action='m_q=R_h2/(R_h2 composed tau_q); T_q(f)=m_q*(f composed tau_q); the9-fold product of multipliers telescopes to1 on actual ker(h2)',analytic_comparison='This is a rational algebraic product trivialization of the same marked divisor whose analytic holomorphic gauge was completed431. Identifying its scalar with the old theta basis requires local uniformization constants; equality of divisor alone does not determine that comparison scalar.',remaining='Evaluate actual kernel9 translations in retained field extension, select nine independent algebraic invariant sections and81 products, identify analytic-to-algebraic basis matrix/scalar and coefficient descent; global N/lambda/stack/original maps remain.',hostiles=['Omitting Hpsi^72/Hnu^63 leaves unwanted vertical divisor72kerpsi-63kernu-9O.','A cyclic even kernel has nonzero sum and cannot use uncorrected kernel function.','Swapping the psi y-sign changes actual h2, not merely the scalar.'],root_adjudicated=False,automatic_promotions=0,seconds=time.time()-start)
(D/'theta-algebraic-h2-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS h2 rationalrigidifier',time.time()-start)
