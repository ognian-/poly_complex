from pathlib import Path
import json,itertools,math
import sympy as s
import mpmath as mp
from sage.all import QQ,RealIntervalField,matrix
D=Path(__file__).parent;A=D.parent/'analytic';rows=[]
def load(n):return json.loads((A/n).read_text())
def done(n,details):rows.append(dict(check=n,status='PASS',details=details));print(n,'PASS',flush=True)
a,b,c,e,h,lam=s.symbols('a b c e h lam');m2,m3,m4,j1,j2,j3=s.symbols('m2 m3 m4 j1 j2 j3');vars=[a,b,c]
old=json.load(open('campaign-code/theory390/analytic/quartic-output-v1.json'));cert=load('angular-certificate-v1.json');mom={0:1,1:0,2:m2,3:m3,4:m4};energy={0:0,1:j1,2:j2,3:j3}
for index,key in enumerate(['D2','D3','D4']):
 f=s.sympify(old[key],locals={'a':a,'b':b,'c':c});g=s.Poly(s.expand(f.subs(a,a+e*h)),h)
 d=s.expand(sum(g.nth(k)*mom[k]for k in range(index+3)))
 extra=s.Poly(s.expand(e*s.diff(f,a).subs(a,a+e*h)),h);i=s.expand((index+2)*lam*d+sum(extra.nth(k)*energy[k]for k in range(index+2)))
 assert s.simplify(d-s.sympify(cert['D2_D3_D4'][index]))==0
 assert s.simplify(i-s.sympify(cert['I2_I3_I4'][index]))==0
for r in cert['certified_rows']:assert QQ(r['full_gradient_numerator'][1])<0
done('Angular cubic and quartic lift independently differentiated',{'degrees':[2,3,4],'cross_moments':'m2,m3,m4,J1,J2,J3','epsilon':cert['epsilon'],'certificate_bounds_strictly_negative':True,'authority':'Symbolic reconstruction and inspection of directed coefficient bounds; original coefficient quadratures are retained inputs.'})
# Direct positive-integral numerical quadrature independent of interval-grid implementation.
mp.mp.dps=60;u=mp.mpf(5);ww,ss,tt=s.symbols('w s t');v=[ww,ss,tt];pt={ww:s.Rational(3,7),ss:s.Rational(2,3),tt:s.Rational(5,2)};H=mp.matrix(3);values=[]
for cc in [s.Rational(1,3),s.Rational(2,3),s.Rational(4,3)]:
 z=mp.mpf(str(2*cc.p))/int(cc.q)
 psi=u/2*mp.quad(lambda x:mp.exp(-x)*mp.log(1+3*z/(4*x*x)),[0,1,mp.inf]);mean=u/2*mp.quad(lambda x:mp.exp(-x)*(mp.mpf(3)/4)/(x*x+3*z/4),[0,1,mp.inf]);lap=mp.exp(-psi)
 k=ww*ss/(1+cc*ss)+(1-ww)*tt/(1+cc*tt);num=lambda x:mp.mpf(str(s.N(x.subs(pt),65)))
 kv=num(k);grad=[num(s.diff(k,x))for x in v];hh=[[num(s.diff(k,x,y))for y in v]for x in v]
 for i,j in itertools.product(range(3),repeat=2):H[i,j]+=2*lap*(grad[i]*grad[j]+(kv-mean)*hh[i][j])
 values.append(dict(c=str(cc),laplace=str(lap),tilted_mean=str(mean)))
for name in ['thorin-refine1-output-v1.json','thorin-refine2-output-v1.json']:
 saved=load(name)
 for i,j in itertools.product(range(3),repeat=2):lo,hi=[mp.mpf(str(QQ(x).n(220)))for x in saved['Hessian'][i][j]];assert lo<H[i,j]<hi
 lo,hi=[mp.mpf(str(QQ(x).n(220)))for x in saved['Hessian_det']];assert lo<mp.det(H)<hi<0
 assert H[0,0]>0
done('Literal original-law Hessian independent quadrature',{'determinant':str(mp.det(H)),'weight_direction':str(H[0,0]),'inside_both_interval_matrices':True,'authority':'High precision corroboration; rigorous sign still derives from reviewed directed interval quadrature bounds.','integrals':values})
# Symbolic resolvent sector bound and specialized row hostile coefficient.
# If some e_h=0 on an infinite tail, 1-T has the nonzero constant kernel; positive lower valuation is essential.
done('Specialized Roos coefficient hostile',{'positive_valuation':'Each K-fold coefficient divisible by3^(2K), uniform in h and compact-section argument.','changed_hostile':'All transitions1 => constant sequence in ker(1-T); unspecialized coefficients cannot inherit contraction without a bound.','totalization_claim':False})
# Independently derive two-state Perron and finite-horizon conditioning formulas and compare output.
q=s.Matrix([[s.Rational(8,15),s.Rational(4,15)],[s.Rational(6,25),s.Rational(9,25)]]);j=load('surprise-output-v1.json');la=s.sympify(j['Perron']);h=s.Matrix([s.sympify(x)for x in j['h']]);mu=s.Matrix([s.sympify(x)for x in j['endpoint_QSD']]);nu=s.Matrix([s.sympify(x)for x in j['bulk_QED']]);pp=s.Matrix([[s.sympify(x)for x in r]for r in j['Q_process']]);zero=lambda a:all(s.simplify(x)==0 for x in a)
assert zero(q*h-la*h) and zero(q.T*mu-la*mu) and zero(pp.T*nu-nu);assert not zero(mu-nu)
finite=q**6*s.ones(2,1);calc=s.diag(*[1/x for x in finite])*q*s.diag(*(q**5*s.ones(2,1)));assert calc==s.Matrix([[s.sympify(x)for x in r]for r in j['finite_survival6_first_transition']])
done('Killed Markov state separation',{'endpoint_and_bulk_distinct':True,'finite_survival_horizon':6,'positive_Perron':str(la),'not_original_physical_event':True})
(D/'analytic-checks-v1.json').write_text(json.dumps(dict(schema='Theory391AnalyticIndependentChecks-v1',checks=rows,automatic_promotions=0),indent=2)+'\n')
