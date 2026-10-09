from sage.all import QQ, PolynomialRing
from pathlib import Path
import json,hashlib
out=Path(__file__).resolve().parent
p=out/'line-elliptic-exact-v1.json';assert not p.exists()
R=PolynomialRing(QQ,names=('y','w','A','B','C')); y,w,A,B,C=R.gens()
checks=[]
def check(n,b):
 assert b,n
 checks.append({'name':n,'pass':True})
check('actual_E_polynomial_identity',(3+y)**3+(3-y)**3-(-6*w)**3==18*(y**2+3+12*w**3))
K=R.fraction_field()
yinv=3*(A-B)/(A+B);winv=-C/(A+B)
check('inverse_curve_equation',yinv**2+3+12*winv**3==12*(A**3+B**3-C**3)/(A+B)**3)
check('inverse_after_forward_y',3*((3+y)-(3-y))/((3+y)+(3-y))==y)
check('inverse_after_forward_w',-(-6*w)/((3+y)+(3-y))==w)
check('forward_after_inverse_A',3+yinv==6*A/(A+B))
check('forward_after_inverse_B',3-yinv==6*B/(A+B))
check('forward_after_inverse_C',-6*winv==6*C/(A+B))
rec={'schema':'Theory361LineEllipticExact-v1','authority':'exact rational maps on dense open; projective extension uses standard smooth complete curve premise','automatic_promotions':0,'checks':checks,'all_pass':True,'program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
p.write_text(json.dumps(rec,sort_keys=True,indent=2)+'\n');print(json.dumps({'checks':len(checks),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}))
