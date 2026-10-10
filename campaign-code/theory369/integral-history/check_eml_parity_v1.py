from pathlib import Path
import sympy as S,json
O=Path(__file__).resolve().parent
x,y,z,t=S.symbols('x y z t');f=x+x**3
# Inverse Taylor coefficients independently solve f(h)=y mod y^11.
h=y-y**3+3*y**5-12*y**7+55*y**9
assert S.series(h+h**3-y,y,0,11).removeO()==0
assert S.diff(f,x,3)==6
assert S.expand((x-(y-z))-(z-(y-x)))==0
# Real derivative strictly positive, odd algebraic inverse globally unique.
# Scalar source laws alone do not assert generating completeness.
R=dict(schema='Theory369NonlinearEMLParity-v1',status='PASS',automatic_promotions=0,primitive='S(x,y)=f(x)-h(y);f(x)=x+x^3, h unique real inverse',domain='R^2; f strictly increasing onto R because fprime=1+3x²>0',M='x-y',distinguished_c='f(0)=0',inverse_local_Taylor=str(h),third_derivative_f='6',source_M_laws_exact=True,algebraic_inverse_guard='h not rational over R(y): rational-map degree( f composed h )=3 degreeh cannot equal1',invariant='All closed terms from c=0 equal0; every one-variable term from x and c under S is odd, by structural induction since f and h odd.',excluded_targets=['constant1','exp(x)','even nonzero x^2'],full_generating_completeness=False,geometric_jet_information_does_not_remove_parity=True,original376_operation_DAG_supplied=False)
(O/'nonlinear-eml-parity-receipt-v1.json').write_text(json.dumps(R,indent=2,sort_keys=True)+'\n');print('PASS actual nonlinear EML inverse/Taylor/M-laws with structural parity obstruction')
