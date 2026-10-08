from sage.all import *
import json,time
from pathlib import Path
literal=json.load(open('theory329-scroll-receiver.json'))['integral_cubic']
R=PolynomialRing(GF(101),names=tuple('u'+str(i)for i in range(9)),order='degrevlex');u=R.gens()
S=PolynomialRing(R,names=('a','b','c'));a,b,c=S.gens()
T=PolynomialRing(GF(101),names=tuple('x'+str(i)for i in range(6)));F=T(literal)
forms=[a,b,c]+[sum((a,b,c)[i]*u[3*j+i]for i in range(3))for j in range(3)]
coeff=list(F(*forms).coefficients());I=R.ideal(coeff);start=time.time()
print('starting exact Gr chart, equations',len(coeff),flush=True)
G=I.groebner_basis();unit=G==[R(1)]
out={'schema':'Theory360Cubic329SingleGeometricChart-v1','prime':101,'pivots':[0,1,2],'chart_variables':9,'coefficient_equations':len(coeff),'groebner_basis':[str(g)for g in G],'unit_ideal':unit,'elapsed_seconds':time.time()-start,'all_charts_exhausted':False,'complex_plane_exhaustion':False,'automatic_promotions':0}
Path('campaign-code/theory360/period-hodge/cubic329-single-chart.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k!='groebner_basis'},indent=2))
