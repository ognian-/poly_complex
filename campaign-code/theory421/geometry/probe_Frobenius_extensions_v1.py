from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=PolynomialRing(QQ,'u');u=R.gen();o=json.load(open(D/'AS3-A5-map-output-v1.json'));P=R(o['source_Weil']);Q=u**4+9;C=companion_matrix(P,format='bottom');A=companion_matrix(Q,format='bottom');rows=[]
for n in range(1,25):
 p=(C**n).charpoly();q=(A**n).charpoly();gg=p.gcd(q);rows.append(dict(extension_degree=n,source_power_charpoly=str(p),target_power_charpoly=str(q),common_degree=int(gg.degree()),gcd=str(gg)))
out=dict(schema='Theory421AS3A5ResidueExtensions-v1',status='PASS',source_factorization=str(P.factor()),rows=rows,first_common_degree=min(r['extension_degree']for r in rows if r['common_degree']>0),scope='ExactFrobeniuspolynomialcomparisonoverF3^n,n1..24; commonfactornecessarynotactualmaporintegralOequivariance',automatic_promotions=0)
(D/'Frobenius-extension-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(out['source_factorization'],out['first_common_degree']);print([(r['extension_degree'],r['common_degree'])for r in rows if r['common_degree']])
