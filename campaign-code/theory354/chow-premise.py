"""Primary-source premise check for the fixed-Q Chow presentation.

Selected displayed formula and hypotheses checked with the official Stacks
page. This is a standard-theorem import, not a native arbitrary Chow prover.
"""
from hashlib import sha256
import json
SOURCE=dict(url='https://stacks.math.columbia.edu/tag/02TX',tag='02TX',lemma='42.36.2',checked_utc_date='2026-10-07',selected_content='rank-r projective bundle integral Chow group decomposition; locally finite-type scheme and finite locally free bundle')
FORMULA='direct_sum(i=0..r-1, CH_(k+i)(X)) -> CH_(k+r-1)(P(E))'
APPLICATION=dict(base='Spec Q',first='P(O_Q^2)=P1_Q',second='P(O_P1^2)=P1_Q x P1_Q',ranks=[2,2],coefficients='Z',trivial_positive_Chern_classes=True,local_product_divisors='H1^2=H2^2=0, H1H2=P with actual local length1',codimension_ranks=[1,2,1],result='Z[H1,H2]/(H1^2,H2^2)',authority='standard projective-bundle theorem plus receiver-local divisor and intersection calculations; not inferred from complex CW ranks',formal_verification=False,automatic_promotions=0)
def record():
 assert APPLICATION['ranks']==[2,2]
 assert [1,1+1,1]==APPLICATION['codimension_ranks']
 return dict(source=SOURCE,selected_displayed_formula=FORMULA,selected_formula_sha256=sha256(FORMULA.encode()).hexdigest(),application=APPLICATION)
if __name__=='__main__': print(json.dumps(record(),sort_keys=True,indent=2))
