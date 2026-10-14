"""Retain the certified order-eight jet and freeze the overprecision falsifier."""
from sage.all import *
from pathlib import Path
import hashlib, json

P=Path(__file__).resolve().parent
source=P.parent/'geometry/octic-moving-output-v2.json'
raw=source.read_bytes(); original=json.loads(raw)
Q=PolynomialRing(QQ,'om');K=NumberField(Q.gen()**2+2,'om')
R=PowerSeriesRing(K,'u',default_prec=18);u=R.gen()
def series(value):return R(value.split(' + O(')[0])
v=series(original['selected_v_jet8'])
f=lambda v:3*v**4+32*v**3+48*(1+u)*v*v-64*(1+u)**2
failure=f(v)
assert failure.valuation()==14 and failure[14]!=0
corrected=dict(original)
jet_keys=['selected_v_jet8','three_image_x_jet8','normalized_final_a4_jet8','normalized_final_a6_jet8','j_jet8']
for key in jet_keys:corrected[key]=str(series(original[key]).add_bigoh(9))
vv=series(corrected['selected_v_jet8']).add_bigoh(9)
ww=series(corrected['three_image_x_jet8']).add_bigoh(9)
A4=series(corrected['normalized_final_a4_jet8']).add_bigoh(9)
A6=series(corrected['normalized_final_a6_jet8']).add_bigoh(9)
a2=R(-16);b2=32*(1-u)
assert f(vv).valuation()>=9
assert (ww-(vv+8+8*(1+u)/vv)).valuation()>=9
assert (3*ww**4+4*a2*ww**3+6*b2*ww*ww-b2*b2).valuation()>=9
t=6*ww*ww+4*a2*ww+2*b2;q=10*ww**3+8*a2*ww*ww+6*b2*ww
assert (A4-(b2-5*t)).valuation()>=9 and (A6-(-4*a2*t-7*q)).valuation()>=9
b_2=4*a2;b_4=2*A4;b_6=4*A6;b_8=4*a2*A6-A4*A4
disc=-b_2*b_2*b_8-8*b_4**3-27*b_6**2+9*b_2*b_4*b_6
j=(b_2*b_2-24*b_4)**3/disc
assert (j-series(corrected['j_jet8']).add_bigoh(9)).valuation()>=9
assert j[0]==8000 and j[1]==K('44800/3*om - 22400/3')
corrected['schema']='Theory404MovingOcticNormalizedQuotientReviewed-v1'
corrected['certified_precision']='Through u^8, remainder O(u^9); no claim about discarded coefficients.'
corrected['source_output']={'path':str(source.relative_to(P.parents[2])),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
corrected['correction']='Frozen producer named jet8 but displayed O(u^16); its selected root residual first fails at u^14. Truncate every jet to the verified requested order8.'
(P/'octic-moving-reviewed-output-v1.json').write_text(json.dumps(corrected,indent=2)+'\n')
receipt={'schema':'Theory404OcticPrecisionReview-v1','status':'PASS_WITH_CORRECTED_OUTPUT','automatic_promotions':0,
         'source_output':corrected['source_output'],'original_claimed_big_O':'O(u^16)',
         'original_root_residual_valuation':int(failure.valuation()),'original_root_residual_coefficient14':str(failure[14]),
         'corrected_big_O':'O(u^9)','all_five_jet_fields_truncated':jet_keys,
         'root_division_isogeny_and_j_residuals_verified_to_order9':True,
         'valid_order8_result_preserved':True,'wrong_coefficients_not_retroactively_rewritten':True}
(P/'octic-precision-review-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('PASS honest order8 jets and exact u^14 overprecision falsifier')
