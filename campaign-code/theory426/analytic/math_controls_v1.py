from sage.all import *
import sympy as S,json
from pathlib import Path
D=Path(__file__).parent;R=RealBallField(224);C=ComplexBallField(224)
x,t,a,b,c=S.symbols('x t a b c');v=a*x*(1-x)/(1+t*x);ld=(b-1)/x-(c-b-1)/(1-x)-a*t/(1+t*x)
L=t*(1+t)*a*(a+1)*x*x/(1+t*x)**2-(c+(a+b+1)*t)*a*x/(1+t*x)+a*b
assert S.factor(L-S.diff(v,x)-v*ld)==0
def M(a,s):return C(QQ(1)/2).hypergeometric([C(a),C(1-s)],[C(a+1)])*C(2)**(-a)*C(a+s).gamma()/(C(a+1).gamma()*C(s).gamma())
rows=[]
for a in [QQ(1)/3,QQ(5)/3,QQ(7)/2]:
 for n in [0,1,3]:
  coeff=-prod(a+j for j in range(n+1))/factorial(n)*sum(binomial(n,j)/(a+j)for j in range(n+1));res=R(coeff)*(R.pi()*a).sin()/R.pi();eps=QQ(1)/10**16
  vals=[(eps*M(a,-a-n+eps)).real(),(-eps*M(a,-a-n-eps)).real()]
  assert all(abs(q-res).upper()<QQ(1)/10**12 for q in vals)
  rows.append(dict(a=str(a),n=n,exact_residue_coefficient=str(coeff),residue=str(res),positive_offset_scaled_M=str(vals[0]),negative_offset_scaled_M=str(vals[1]),numeric_check_only=True))
aa=QQ(1);s=QQ(2);source=(1-R(2)**(-s))*R(s).zeta();eta=(1-R(2)**(1-s))*R(s).zeta();assert(source-eta).lower()>0
out=dict(schema='Theory426AnalyticIndependentFormulaControls-v1',status='PASS',Euler_telescoper_exact=True,identity='L_t w = partial_x[a x(1-x)w/(1+tx)] for w=x^(b-1)(1-x)^(c-b-1)(1+tx)^(-a)',source_kernel_residue_checks=rows,source_eta_hostile=dict(s='2',source=str(source),eta=str(eta),difference=str(source-eta)),shifted_a1_exact='sum_n exp(-nx)*(1-exp(-nx))=1/(exp(x)-1)-1/(exp(2x)-1)~1/(2x); shifted a1 integral has convergence Re(s)>1, not Re(s)>-1',automatic_promotions=0)
(D/'math-controls-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS exact telescoper and source kernel guards')
