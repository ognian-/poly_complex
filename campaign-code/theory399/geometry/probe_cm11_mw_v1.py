from sage.all import *
from pathlib import Path
import json,time
P=Path(__file__).parent;t=time.time();R=PolynomialRing(QQ,'x');x=R.gen();C=HyperellipticCurve(x**11-1)
M=C.matrix_of_frobenius(3,prec=8)
rows=[]
for i in range(10):
 nz=[j for j in range(10)if M[j,i]]
 rows.append({'weight':i+1,'nonzero_rows':[j+1 for j in nz],'coefficients':[str(M[j,i])for j in nz],'valuations':[int(M[j,i].valuation())for j in nz]})
out={'schema':'Theory399CM11ActualMWFrobenius-v1','basis':['x^%d dx/y'%i for i in range(10)],'prime':3,'precision_requested':8,'matrix':[[str(c)for c in row]for row in M.rows()],'columns':rows,'charpoly':str(M.charpoly()),'automatic_promotions':0,'guard':'Finite precision rational rigid/MW basis; not certified integral Cech crystalline comparison.','seconds':time.time()-t}
(P/'cm11-actual-mw-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(rows)
