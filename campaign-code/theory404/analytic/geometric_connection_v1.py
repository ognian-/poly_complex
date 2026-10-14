"""Two genuine adjacent-interval periods and validated Gauss--Manin transport."""
from sage.all import QQ,RealIntervalField,PolynomialRing,matrix
from pathlib import Path
import json
D=Path(__file__).parent; R=RealIntervalField(180)
def enc(x):x=R(x);return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
def hyp(a,b,c,z,N=180,der=0):
 z=QQ(z);q=QQ(1);terms=[]
 for n in range(N+der+1):
  if n>=der:
   fac=QQ(1)
   for k in range(der):fac*=n-k
   terms.append(q*fac*z**(n-der))
  q*=QQ(n+a)*QQ(n+b)/(QQ(n+c)*(n+1))
 partial=sum(terms[:-1]);tail=terms[-1]
 # For these a,b<c and a,b<=1, coefficient ratios <=1.
 ratio=z*QQ(N+der+1)/(N+1)
 assert ratio<1
 return R(partial,partial+tail/(1-ratio))
B1=R(QQ(1)/3).gamma()*R(QQ(2)/3).gamma();B2=R(QQ(2)/3).gamma()**2/R(QQ(4)/3).gamma()
def periods(z):
 z=QQ(z);w=1-z;F=B1*hyp(QQ(1)/3,QQ(1)/3,1,z);Fp=B1*hyp(QQ(1)/3,QQ(1)/3,1,z,der=1)
 H=hyp(QQ(2)/3,QQ(2)/3,QQ(4)/3,w);Hp=hyp(QQ(2)/3,QQ(2)/3,QQ(4)/3,w,der=1)
 G=B2*R(w)**(QQ(1)/3)*H;Gp=-B2*(R(w)**(-QQ(2)/3)*H/3+R(w)**(QQ(1)/3)*Hp)
 return matrix(R,[[F,G],[Fp,Gp]])
rows=[]
for z in [QQ(1)/4,QQ(1)/3,QQ(1)/2,QQ(3)/4]:
 Y=periods(z);W=Y.det();want=-B1/R(z)/R(1-z)**(QQ(2)/3)
 assert W.upper()<0 and not(W.intersection(want).is_NaN())
 rows.append(dict(z=str(z),matrix=[[enc(x) for x in row]for row in Y],determinant=enc(W),wronskian_formula=enc(want)))
P=PolynomialRing(QQ,'h');h=P.gen()
def transfer(z0,z1,N):
 z0,z1=QQ(z0),QQ(z1);d=z1-z0;assert 0<z0<z1<1
 p20=z0*(1-z0);p21=1-2*z0;p10=1-QQ(5)*z0/3
 cols=[];errs=[]
 for init in [(1,0),(0,1)]:
  cs=list(map(QQ,init))
  for n in range(N-1):cs.append(-((n+1)*(p21*n+p10)*cs[n+1]+(-n*(n-1)-QQ(5)*n/3-QQ(1)/9)*cs[n])/(p20*(n+2)*(n+1)))
  y=sum(c*h**j for j,c in enumerate(cs));res=((z0+h)*(1-z0-h)*y.derivative(2)+(1-QQ(5)*(z0+h)/3)*y.derivative()-y/9)
  bound=sum(abs(c)*d**j for j,c in enumerate(res.list()))/(z0*(1-z1))
  M=max(QQ(1),(QQ(1)/9+max(abs(p10),abs(1-QQ(5)*z1/3)))/(z0*(1-z1)))
  error=R(bound*d)*(R(M*d)).exp();errs.append(error)
  cols.append([R(y(d))+R(-error.upper(),error.upper()),R(y.derivative()(d))+R(-error.upper(),error.upper())])
 T=matrix(R,2,2,lambda i,j:cols[j][i]);pred=T*periods(z0);target=periods(z1)
 assert all(not pred[i,j].intersection(target[i,j]).is_NaN() for i in range(2)for j in range(2))
 return dict(z0=str(z0),z1=str(z1),degree=N,transfer=[[enc(x)for x in row]for row in T],column_error_bounds=[enc(e)for e in errs],actual_period_transport_verified=True)
tr=[transfer(QQ(1)/4,QQ(1)/3,18),transfer(QQ(1)/2,QQ(3)/5,18)]
# Fully regularized adjacent-period integrands under x=u^3/(u^3+(1-u)^3).
def integrand(box,z,kind):
 u=R(*box);S=u**3+(1-u)**3;Q=S-R(z)*u**3
 # S=3(u-1/2)^2+1/4 gives a nonzero interval even on a wide box.
 S=3*(u-R(1)/2)**2+R(1)/4;Q=(1-u)**3+(1-R(z))*u**3
 if Q.lower()<=0:raise ValueError('split cell before branch evaluation')
 if kind==1:return 3*(1-u)/S**(QQ(2)/3)/Q**(QQ(1)/3)
 if kind==2:return 3*u*(1-u)/S**(QQ(2)/3)/Q**(QQ(2)/3)
 raise ValueError('unknown period column')
def enclosure(z,kind,cells,adaptive):
 xs=[(QQ(i)/4,QQ(i+1)/4)for i in range(4)]
 def term(b):return integrand(b,z,kind)*(b[1]-b[0])
 while len(xs)<cells:
  scores=[float(term(b).absolute_diameter())if adaptive else float(b[1]-b[0])for b in xs];k=max(range(len(xs)),key=lambda i:scores[i]);a,b=xs.pop(k);m=(a+b)/2;xs[k:k]=[(a,m),(m,b)]
 val=sum(map(term,xs));return dict(cells=cells,adaptive=adaptive,enclosure=enc(val),width=str(val.absolute_diameter()),endpoints=[[str(a),str(b)]for a,b in xs])
haar=[]
for z in [QQ(1)/4,QQ(3)/4]:
 for kind in [1,2]:
  u=enclosure(z,kind,64,False);a=enclosure(z,kind,64,True)
  target=periods(z)[0,0] if kind==1 else periods(1-z)[0,1]/R(z)**(QQ(1)/3)
  for result in [u,a]:assert not R(*map(QQ,result['enclosure'])).intersection(target).is_NaN()
  haar.append(dict(hypergeometric_argument=str(z),actual_period_parameter=str(z if kind==1 else 1-z),kind=kind,uniform=u,adaptive=a,adaptive_narrower=R(a['width'])<R(u['width']),actual_period_column_overlap_verified=True))
out=dict(schema='Theory404TwoPeriodConnection-v1',automatic_promotions=0,periods=rows,transports=tr,regularized_equal_cell_budget_comparison=haar,closed_cycle_guard='First and adjacent intervals have distinct deck-closing factors and the adjacent interval phase exp(-i*pi/3); the displayed real columns strip these explicitly retained factors. No original Pham identification is assumed.',claim='Actual rank-two differential module and two geometric adjacent-interval periods, with rational-series interval transport. Full Betti comparison and octic matrix remain pending.')
(D/'geometric-connection-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS two genuine period columns, two validated transports, four equal-cost adaptive comparisons')
