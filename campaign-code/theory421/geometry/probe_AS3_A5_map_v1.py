from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;counts=[];ps=[]
for n in range(1,7):
 k=GF(3**n,'a');N=1+3*sum((y**4-y*y).trace()==0 for y in k);counts.append(int(N));ps.append(3**n+1-N)
E=[QQ(1)]
for k in range(1,7):E.append(sum((-1)**(i-1)*E[k-i]*ps[i-1]for i in range(1,k+1))/k)
R=PolynomialRing(QQ,'u');u=R.gen();P=sum((-1)**i*E[i]*u**(6-i)for i in range(7));Q=u**4+9;g,A,B=P.xgcd(Q);assert A*P+B*Q==g
out=dict(schema='Theory421ActualAS3TargetFrobeniusComparison-v1',status='PASS',source='ActualC:v³−v=y⁴−y² overF3',pointcounts=counts,source_Weil=str(P),A5_Weil=str(Q),gcd=str(g),Bezout=[str(A),str(B)],result='AnyFcommutingrationalcrystallinemap iszero'if g==1 else'CommonFrobeniusfactorrequiresnextmatrixmap',remaining='Ifgcd1,originaltargetmaprequireschangedresiduefield/FrobeniuspowerorcomparisonnotcommutingF;Oactionalone isnotamap.',automatic_promotions=0)
(D/'AS3-A5-map-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
