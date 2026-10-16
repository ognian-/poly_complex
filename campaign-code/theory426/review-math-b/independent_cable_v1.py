from pathlib import Path
import json,time
import sympy as S
D=Path(__file__).resolve().parent;H=D.parent/'integral-history';x=S.symbols('x');start=time.time();rows=[]
data=json.loads((H/'cable-actual-potential-output-v1.json').read_text())
for row in data['edge_cases']:
 p=row['power'];ell=S.Rational(row['ell']);b=x**p*(1-x)**p;norm=S.integrate(b*b,(x,0,1));W=S.Rational(1,4)-1/(4*(1+ell*x)**2);hb=-S.diff(b,x,2)/ell**2+W*b
 # Integrate the full differential expression directly, independently of the
 # author's separately expanded I2/I4/J2 formulas.
 A=S.integrate(S.cancel(hb*b/norm),(x,0,1));M=S.integrate(S.cancel(hb*hb/norm),(x,0,1))
 claimedA=sum([S.Rational(row['mean_rational_log'][0]),S.Rational(row['mean_rational_log'][1])*S.log(1+ell)])
 claimedM=sum([S.Rational(row['second_rational_log'][0]),S.Rational(row['second_rational_log'][1])*S.log(1+ell)])
 assert S.simplify(S.expand_log(A-claimedA,force=True))==0
 assert S.simplify(S.expand_log(M-claimedM,force=True))==0
 assert (M-A*A).evalf(40)>0
 rows.append(dict(power=p,ell=str(ell),full_operator_first_second_moments_match=True,variance_40_digits=str((M-A*A).evalf(40))))
 print(p,ell,flush=True)
(D/'independent-cable-output-v1.json').write_text(json.dumps(dict(status='PASS',direct_rational_function_integrations=rows,seconds=time.time()-start,automatic_promotions=0),indent=2)+'\n')
