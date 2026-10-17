"""Numerical independent Bromwich reconstruction; not interval authority."""
import mpmath as m,json
from pathlib import Path
m.mp.dps=45;rows=[]
for alpha,x in[(m.mpf('1.5'),m.mpf('0.5')),(m.mpf('2'),m.mpf('0.125'))]:
 def L(s):
  a=m.sqrt(3*s/4);phi=2*m.log(a)+2*m.euler+m.exp(1j*a)*m.e1(1j*a)+m.exp(-1j*a)*m.e1(-1j*a)
  return m.exp(-alpha*phi)
 f=lambda y:m.invertlaplace(L,y,method='dehoog')
 val=f(x);h=m.mpf('1e-7');score=(f(x+h)-f(x-h))/(2*h*val)
 rows.append(dict(alpha=str(alpha),x=str(x),Bromwich_density=str(val),centered_difference_score=str(score),step=str(h),authority='independent highprecision numerical reconstruction; interval certificate is separateHankelservice'))
D=Path(__file__).parent;(D/'gamma-independent-output-v1.json').write_text(json.dumps(dict(rows=rows,automatic_promotions=0),indent=2)+'\n');print(json.dumps(rows,indent=2))
