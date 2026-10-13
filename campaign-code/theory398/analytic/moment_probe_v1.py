from sage.all import QQ,matrix,PolynomialRing,RealIntervalField
from pathlib import Path
import json,math
D=Path(__file__).parent
b=[QQ(0)]+[(-1)**(k+1)*QQ(4)**k/3**k*math.factorial(2*k)/(2*k) for k in range(1,13)]
co=[QQ(1)]
for n in range(1,13):co.append(sum(-5*k*b[k]*co[n-k] for k in range(1,n+1))/n)
m=[QQ(1)]+[(-1)**k*co[k]*math.factorial(k)/(math.prod(QQ(3)+j for j in range(k))*math.prod(QQ(5)/2+j for j in range(k))) for k in range(1,13)]
rows=[]
for n in range(1,7):
 H=matrix(QQ,n,n,lambda i,j:m[i+j]);J=matrix(QQ,n,n,lambda i,j:m[i+j+1]);rows.append({'n':n,'Hdet':str(H.det()),'Jdet':str(J.det()),'positive':H.is_positive_definite() and J.is_positive_definite()})
print(json.dumps(rows,indent=2))
(D/'moment-probe-output-v1.json').write_text(json.dumps({'moments':list(map(str,m)),'rows':rows},indent=2)+'\n')
