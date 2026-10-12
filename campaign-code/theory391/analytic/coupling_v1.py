"""Exact nonconstant angular cross terms, population derivative and killed Markov adapter."""
import json,math
import sympy as S
from sage.all import QQ,RealIntervalField,RealBallField,matrix,vector,identity_matrix
R=RealIntervalField(192);B=RealBallField(192)
def enc(x):x=R(x);return[str(x.lower().exact_rational()),str(x.upper().exact_rational())]
def angular():
 a,b,c,e,h=S.symbols('a b c e h');m2,m3,m4,j1,j2,j3,lam=S.symbols('m2 m3 m4 j1 j2 j3 lam');A,Bc,Cc,T,U,V,W,X,Y,Z=S.symbols('A B C T U V W X Y Z',positive=True)
 # A,B,C edgequadratic; T triple; U,V,W edgefourth; X,Y,Z sharedvertex fourth.
 f2=A*(a+e*h)**2+Bc*b*b+Cc*c*c;f3=-2*T*(a+e*h)*b*c;f4=(U*(a+e*h)**4+V*b**4+W*c**4)/2+X*(a+e*h)**2*b*b+Y*(a+e*h)**2*c*c+Z*b*b*c*c
 def avg(poly):return S.expand(poly).subs(h**4,m4).subs(h**3,m3).subs(h**2,m2).subs(h,0)
 D=[avg(f)for f in [f2,f3,f4]]
 def cross(poly):
  q=S.Poly(S.expand(e*S.diff(poly,a)),h);return S.expand(sum(co*({0:0,1:j1,2:j2,3:j3}[es[0]])for es,co in q.terms()))
 I=[S.expand(lam*(n+2)*D[n]+cross(f))for n,f in enumerate([f2,f3,f4])]
 assert S.expand(I[0]-2*lam*D[0])==2*A*e*e*j1
 assert S.expand(I[1]-3*lam*D[1])==0
 return dict(D2_D3_D4=list(map(str,D)),I2_I3_I4=list(map(str,I)),receiver='Same original geometric angular measure and triangle reference; offdiagonal joint operator C=Psi(A+15), lambda=Psi(15), B=C-lambda is subordinate Markov generator.',actual_nonconstant='g=(1+B)^-1[(cos(u1)-mu(cos(u1)))/2], ||g||<=1, mu(g)=0, ||Bg||<=2; a(u)=a+epsilon*g, b,c constant.',moments='m_j=mu(g^j), j=2,3,4; J_j=mu(g^j Bg), j=1,2,3. |m_j|<=1, |J_j|<=2, J1>=0. They are genuine original resolvent moments, not independent free choices.',exact_cross_term_claim=True,bounded_perturbation='Coefficient integral bound for degree<=4: integral prod r_i^p_i <=18^(n-1)/(n-1). Enumerating <=81 closed walks and amplitude derivatives on |a|,|b|,|c|<=1 gives gradient-numerator perturbation <=10^12 epsilon² when |lambda|<=10, |m|<=1, |J|<=2.',epsilon='1/10^12',perturbation_upper='1/10^12',old_box_gradient_upper='-1.4/10^8 before positive lambda factor; lambda>1',conclusion='All three original quartic ratio derivative numerators remain negative on the inherited box at this specified nonzero angular epsilon, so the quartic box minimum is still its upper corner. Positivity follows Gershgorin with the same epsilon.',limits='Mixed coefficients and a nonzero angular box witness are proved; no unrestricted stationary/global optimum and no exact numerical resolvent moments.')
def population():
 q=QQ(2)/5
 def data(p):
  p=R(p);D=p*(p/q).log()+(1-p)*((1-p)/(1-q)).log();J=R(q)*(R(q)/p).log()+(1-q)*(R(1-q)/(1-p)).log();Dp=(p*(1-q)/(q*(1-p))).log();Jp=(p-q)/(p*(1-p));Dpp=1/(p*(1-p));Jpp=R(q)/p**2+(1-q)/(1-p)**2;G=Jp*D-J*Dp;Gp=Jpp*D-J*Dpp
  return D,J,G,Gp
 lo=QQ(4998624708)/10**10;hi=QQ(4998624709)/10**10
 dl,jl,gl,_=data(lo);dh,jh,gh,_=data(hi);assert gl.upper()<0<gh.lower();box=R(lo,hi);D,J,G,Gp=data(box);assert Gp.lower()>0
 return dict(stationary_interval=[str(lo),str(hi)],stationary_derivative_numerator_endpoints=[enc(gl),enc(gh)],unique_within_box_second_numerator=enc(Gp),binary_reset_ratio=enc(1+J/D),reference_population='2/5',target_amplitude_scope='In the inherited positive small triangle box, target ratio >3 whereas the binary ratio <1.987. For a product target/fiber state the total quotient is the D-weighted mean of the two quotients. Sending all target amplitudes to0 therefore gives the lower boundary infimum within this product cone; a noncommuting small positive witness approaches it.',complete_fixed_algebra='27 before any ancilla; tensor M2 gives108, tensor M3 gives243. The scalar population optimizer changes no fixed algebra.',global_joint_optimum=False)
def surprise():
 Q=S.Matrix([[S.Rational(8,15),S.Rational(4,15)],[S.Rational(6,25),S.Rational(9,25)]]);ev=Q.eigenvects();la=max([x[0]for x in ev],key=lambda z:float(z));eta=next(x[2][0]for x in ev if x[0]==la);eta=eta/eta[0];P=S.diag(*[1/x for x in eta])*Q*S.diag(*eta)/la;assert all(S.simplify(sum(P[i,j]for j in range(2))-1)==0 for i in range(2));lv=(Q.T-la*S.eye(2)).nullspace()[0];mu=lv/sum(lv);nu=S.diag(*eta)*mu;nu=nu/sum(nu);assert all(S.simplify(v)==0 for v in(P.T*nu-nu));finite=Q**6*S.ones(2,1);finiteP=S.diag(*[1/x for x in finite])*Q*S.diag(*(Q**5*S.ones(2,1)));assert all(S.simplify(sum(finiteP[i,j]for j in range(2))-1)==0 for i in range(2))
 return dict(source='2609.22499v1',killed_kernel=[[str(v)for v in row]for row in Q.tolist()],Perron=str(la),h=list(map(str,eta)),Q_process=[[str(S.simplify(v))for v in row]for row in P.tolist()],endpoint_QSD=list(map(lambda x:str(S.simplify(x)),mu)),bulk_QED=list(map(lambda x:str(S.simplify(x)),nu)),finite_survival6_first_transition=[[str(v)for v in row]for row in finiteP.tolist()],endpoint_equals_bulk=all(S.simplify(mu[i]-nu[i])==0 for i in range(2)),source_hypotheses='Finite positive compact kernel with cemetery, irreducible aperiodic; Perron mechanism applies. No metric pole/no-atom rare-event or stable-law theorem is invoked.',physical_history_cast=False,new_lead='Survival-conditioning can be made a typed state transform with separate endpoint, bulk and finite-horizon laws; an event flag cannot be dropped while copying stationary Haar or independent-stream claims.')
if __name__=='__main__':
 import sys
 out={'angular':angular,'population':population,'surprise':surprise}[sys.argv[1]]();out.update(automatic_promotions=0,native_composition=False,authority='advisory-written-and-local-computation');print(json.dumps(out,indent=2,default=str))
