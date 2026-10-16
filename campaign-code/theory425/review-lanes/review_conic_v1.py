from sage.all import *
from pathlib import Path
import json,re,os
os.chdir(Path(__file__).resolve().parents[3]);D=Path(__file__).resolve().parent;B=RealBallField(512);C=ComplexBallField(512);ii=C.gen(0);P=PolynomialRing(C,'t');t=P.gen()
def component(s):
 center,radius=s.strip('[]').split(' +/- ') if ' +/- 'in s else ('0',s.strip('[]').split('+/- ')[1])
 return B(center).add_error(B(radius))
def parse(s):
 parts=re.findall(r'\[[^\]]+\]',s);return C(component(parts[0]),component(parts[1])if len(parts)>1 else B(0))
rows=[]
for a in json.load(open('campaign-code/theory425/geometry/conic-phase-interval-output-v2.json'))['rows']:
 q=P(list(map(parse,a['q_coefficients'])));r=P(list(map(parse,a['r_coefficients'])));candidate=-ii*C(2).sqrt();bad=-candidate
 assert q(candidate).contains_zero()and r(candidate).contains_zero()and not q(bad).contains_zero()and not r.derivative()(candidate).contains_zero()
 assert not q.leading_coefficient().contains_zero()or not r.leading_coefficient().contains_zero()
 rows.append({'pair':a['pair'],'minus_candidate_compatible':True,'plus_candidate_rejected':True,'r_derivative_nonzero':True,'infinity_excluded':True,'exact_intersection_proved':False,'local_length_proved':False})
(D/'independent-conic-output-v1.json').write_text(json.dumps({'schema':'Theory425IndependentConicIntervalReview-v1','rows':rows,'method':'Parse sealed directed error balls; independently evaluate q,r and derivative. This only reconstructs the certified interval implication, not catalog field identities.','remaining':'Selected-component exact uncubed identities, then local length/full pencil. Generic576 algebra gcd failure cannot establish an obstruction on the selected component.','automatic_promotions':0},indent=2)+'\n');print('PASS conic interval implications, exact identities still absent')
