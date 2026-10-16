from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;P=PowerSeriesRing(QQ,'z',default_prec=14);z=P.gen();rows=[]
for alpha in [QQ(1),QQ(3)/2,QQ(2)]:
 b=QQ(3)/4;N=10;F=sum(alpha*(-1)**n*factorial(2*n)/(n*b**n)*z**n for n in range(1,N+2));A=F.exp();shift=z/(1+z);As=(1+z)**(-alpha)*F(shift).exp();H=(A-As).shift(-1)/alpha;assert H[0]==1
 log=-H.log();mom=[alpha+1]+[(-1)**(n+1)*n*log[n]for n in range(1,N+1)]
 hs=[]
 for k in range(1,6):
  Hk=matrix(QQ,k,lambda i,j:mom[i+j]);hs.append(str(Hk.det()))
 rows.append(dict(alpha=str(alpha),moments=list(map(str,mom)),Hankel_determinants=hs))
(D/'selected-moments-probe-v1.json').write_text(json.dumps(dict(rows=rows,automatic_promotions=0),indent=2)+'\n');print([(r['alpha'],r['Hankel_determinants'][:3])for r in rows])
