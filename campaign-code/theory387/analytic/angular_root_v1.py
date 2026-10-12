from common_v1 import *
import runpy
jet=runpy.run_path(str(ROOT/'campaign-code/theory381/analytic/original_damped_stein_v1.py'))['jet']
x=json.load(open(P/'angular-middle-output-v1.json'));numer=R(ri(rational(x['actual_original_clock_expectation'][0])).lower(),ri(rational(x['actual_original_clock_expectation'][1])).upper());threshold=R(ri(rational(x['Hessian_threshold'][0])).lower(),ri(rational(x['Hessian_threshold'][1])).upper());rows=[]
for q in [Q(9905,2000),Q(9915,2000),Q(99,20),Q(124,25)]:
 den=jet(3*q,Q(1),64,24)[0];kap=numer/den;rows.append(dict(q=str(q),kappa=enc(kap),sign='positive'if kap.lower()>threshold.upper()else'negative'if kap.upper()<threshold.lower()else'unresolved'))
(P/'angular-root-output-v1.json').write_text(json.dumps(dict(status='checked-actual-angular-root-bracket',rows=rows,unique_root_reason='angular mode is deck invariant so numerator is q-independent; Psi(3q) is strictly increasing; fixed positive threshold',quadrature_subdivisions=36,source_expectation_pin=hashlib.sha256((P/'angular-middle-output-v1.json').read_bytes()).hexdigest(),reference='actual angular same-reference branch and metric',automatic_promotions=0),indent=2))
print([(r['q'],r['sign'])for r in rows])
