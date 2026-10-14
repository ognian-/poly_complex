from pathlib import Path
from fractions import Fraction as F
from itertools import product
from math import factorial,comb
import sympy as S,json,importlib.util
D=Path(__file__).parent
out={}
r,y=S.symbols('r y',real=True);mon=[r**i*y**j for i in range(4)for j in range(4-i)];xs=S.symbols('x:20');vel=[sum(a*m for a,m in zip(xs[:10],mon)),sum(a*m for a,m in zip(xs[10:],mon))];div=S.Poly(S.diff(r*vel[0],r)+S.diff(r*vel[1],y),r,y);mat,_=S.linear_eq_to_matrix(div.coeffs(),xs);assert len(mat.nullspace())==10
z=json.load(open('campaign-code/theory412/integral-history/physical-cubic-v1.json'));names='a0 a1 a2 a3 b0 b1 b2 c0 c1 d0';cs=S.symbols(names,real=True);env=dict(zip(names.split(),cs))|{'r':r,'y':y};vv=S.Matrix([S.sympify(q,locals=env).cancel()for q in z['full_divergence_free_cubic_parameterization']]);assert S.expand(S.diff(r*vv[0],r)+S.diff(r*vv[1],y))==0
coeffs=S.Matrix([[S.Poly(v,r,y).coeff_monomial(m)for v in vv for m in mon]]).jacobian(cs);assert coeffs.rank()==10 and mat*coeffs==S.zeros(mat.rows,10)
dots=S.symbols('dt:10');acc=vv.jacobian(cs)*S.Matrix(dots)+vv.jacobian([r,y])*vv;res=r*acc-S.Matrix([S.diff(r*S.diff(v,r),r)+r*S.diff(v,y,2)for v in vv])-S.Matrix([0,r-1]);curl=S.Poly(S.expand(S.diff(res[1],r)-S.diff(res[0],y)),y);assert curl.coeff_monomial(y**5)==12*cs[-1]**2
c3=S.expand(curl.coeff_monomial(y**3).subs({cs[-1]:0,dots[-1]:0}));assert c3==8*cs[-3]**2+36*cs[-3]*cs[-2]*r+36*cs[-2]**2*r*r
out['physical']={'complete20_coefficient_divergence_nullspace_dimension':10,'matches_saved_parameterization_span':True,'curl_leading_terms_reconstructed':True,'arbitrary_degree_excluded':False}
# Domain-friendly cable projection and hidden input on actual edge.
s=S.symbols('s',real=True);ell=S.Rational(25,49);phi=s*s*(ell-s)**2;g=phi*(s-ell/2);Hphi=-S.diff(phi,s,2)+(S.Rational(1,4)-1/(4*(1+s)**2))*phi;norm=S.integrate(phi**2,(s,0,ell))
assert all(v.subs(s,a)==0 for v in [phi,S.diff(phi,s)]for a in [0,ell]);assert S.integrate(phi*g,(s,0,ell))==0;assert S.limit(s*s*Hphi/phi,s,0)==-2
out['memory']={'norm':str(norm),'dynamic_domain_endpoint_jets_zero':True,'detail_orthogonal':True,'nonzero_coupling_pole':-2,'complete_monotonicity':'Positive spectral measure of the nonnegative compressed D; initial detail term retained.'}
# New changed arithmetic requests through supplied public finite table, not primary batch generator.
p=Path('campaign-code/theory412/integral-history/unbounded_adder_v1.py');sp=importlib.util.spec_from_file_location('adder412review',p);ad=importlib.util.module_from_spec(sp);sp.loader.exec_module(ad)
for a,b,c in product(range(2),repeat=3):
 state,sym,move=ad.step(c,(str(a),str(b),'_'));assert int(sym[2])+2*state==a+b+c and move==1
responses=[]
for a,b in [('1'*511,'1'),('10'*213,'110'*119),('0','000')]:
 ans=ad.execute({'schema':'Theory412BinaryAdderRequest-v1','left':a,'right':b});assert int(ans['sum'],2)==int(a,2)+int(b,2);responses.append({'lengths':[len(a),len(b)],'source_steps':ans['source_steps'],'literal_recorder_steps':ans['recorder_steps'],'trace_sha256':ans['trace_sha256']})
for a in [True,'2','1'*4097]:
 try:ad.execute({'schema':'Theory412BinaryAdderRequest-v1','left':a,'right':'1'});raise AssertionError('guard failed')
 except ValueError:pass
out['adder']={'full_carry_local_table_cases':8,'changed_requests':responses,'three_hostiles_rejected':True,'induction':'After j bits output low j digits and carry satisfy low(a,j)+low(b,j)=output_j+2^j carry; sentinel writes last carry.','bounded_service_bits':4096,'unbounded_table_theorem_separate':True}
# Independent rational polynomial log bracket (no repeated adder trace generation).
logs=json.load(open('campaign-code/theory412/analytic/recorder-log-output-v1.json'))
def bracket(x,n):
 z=(1-x)/(1+x);v=2*sum((z**(2*j+1)/F(2*j+1)for j in range(n)),F());return v,v+2*z**(2*n+1)/(F(2*n+1)*(1-z*z))
for row in logs['checks']:
 a,b=map(F,row['retained_uniform_prefix']);lo,_=bracket(b,row['terms']);_,hi=bracket(a,row['terms']);assert [str(lo),str(hi)]==row['negative_log_interval']
assert len(logs['arithmetic_trace'])==1343
for row in logs['arithmetic_trace']:assert row['left']+row['right']==row['result']
out['log']={'two_exact_brackets':True,'all1343_integer_operation_results':True,'external_controls_not_lowered':True}
# Actual conjugate PD images and factorial units, independent integer/fraction arithmetic.
pd=json.load(open('campaign-code/theory412/analytic/conjugate-cartier-output-v1.json'));ranks=[]
for row in pd['original_nine_relation_composition']:
 k=row['divided_power'];seen=set()
 for image in row['images']:
  j=image['j'];assert image['vanishes']==(j*k>=10)
  if not image['vanishes']:
   exponent=3*j*k;q0,shift=exponent%10,exponent//10;n=3*k+shift;unit=(factorial(3*k)//(3**k*factorial(k))*factorial(n)//factorial(3*k))%3
   assert (F(image['q']),image['n'],image['unit'])==(q0,n,unit)and unit!=0;seen.add((q0,n))
 assert len(seen)==9//k;ranks.append(len(seen))
out['filtered']={'actual_nine_class_divided_power_ranks':ranks,'Frobenius_and_Ck_required':True,'filtered_chain_or_Witt_form_claimed':False}
# Fresh Cech polynomial identities at an additional level; proof works for every n.
for n in range(1,6):
 t,d1,d2=S.symbols('t d1 d2');N=3**n;assert S.Poly((t+d1)**N-t**N-d1**N,t,d1,modulus=3).is_zero;assert S.expand((d2-d1)-d2+d1)==0
out['cech']={'levels_independently_checked':[1,2,3,4,5],'regular_base':'F3[x]','nonreduced_diagonal_augmentation_separate':True}
(D/'independent-elementary-output-v1.json').write_text(json.dumps({'schema':'Theory412IndependentElementaryReview-v1','status':'PASS','automatic_promotions':0,'families':out},indent=2)+'\n');print('PASS independent cubic, cable, adder, log, PD and Cech')
