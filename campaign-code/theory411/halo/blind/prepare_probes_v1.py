from pathlib import Path
from fractions import Fraction
import json,hashlib
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
raw=(ROOT/'campaign-code/theory410/root/marking/catalog-Chow-data-v2.json').read_bytes();data=json.loads(raw)
relations=data['divisor_relations'];delta=[0]*352
# A fresh signed combination across both fixed product factors; relation indices are zero based.
recipe=[(2,0,13),(19,0,-7),(97,1,11),(131,1,-5)]
for row,factor,coefficient in recipe:
 for i,a in enumerate(relations[row]):delta[2*i+factor]+=coefficient*a
assert any(delta) and max(map(abs,delta))<=100000
left=[max(x,0) for x in delta];right=[max(-x,0) for x in delta]
request=dict(schema='Theory410CatalogChowEqualityRequest-v1',receiver='Theory409-fixed-K3-abelian-catalog352-v1',left=left,right=right)
inputs=OUT/'inputs';inputs.mkdir(exist_ok=True)
positive=dict(request);unequal={**request,'left':left.copy()};unequal['left'][350]+=1
hostile={**request,'receiver':'arbitrary-CH2-on-changed-K3-product'}
rows=[]
for ident,name,req,want_exit,want_status in [('p01','fresh-two-factor-relation',positive,0,'CHECKED'),('p02','raw-W-perturbation',unequal,0,'CHECKED-UNEQUAL'),('p03','changed-receiver',hostile,2,'GUARD-REJECTED')]:
 path=inputs/f'{name}.json';b=(json.dumps(req,indent=2)+'\n').encode();path.write_bytes(b)
 rows.append(dict(id=ident,kind='checked-service-execution',client='classical-hodge',service='t410-fixed-catalog-Chow-equality',input={'path':str(path.relative_to(ROOT)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()},expected_exit=want_exit,expected_nested_status=want_status,argv=['python3','-B','apoly/checked_source_service_qualified.py','--config','theory410-search-current-v3.json','execute','t410-fixed-catalog-Chow-equality','--input',str(path.relative_to(ROOT))]))
r40=[sum(a*row[k] for a,row in zip(delta,data['generator_Hodge40'])) for k in range(40)]
assert not any(r40)
w40=data['generator_Hodge40'][350];assert any(w40)
w134=[str(sum(Fraction(w40[i])*Fraction(data['Hodge40_basis_integral134'][i][k]) for i in range(40))) for k in range(134)]
(OUT/'probe-plan-v1.json').write_text(json.dumps(rows,indent=2)+'\n')
(OUT/'probe-independent-expectation-v1.json').write_text(json.dumps(dict(schema='Theory411BlindReceiverProbeExpectation-v1',automatic_promotions=0,justification='Fresh two-factor signed relation followed by a raw graph perturbation and a changed-receiver hostile; finite checker boundary exercised for the prospective Hodge sentinel, not a replay of the old campaign.',data_sha256=hashlib.sha256(raw).hexdigest(),recipe=[dict(zero_based_divisor_relation=i,product_factor=f+1,multiplier=c)for i,f,c in recipe],nonzero_relation_coefficients=sum(bool(x)for x in delta),relation_max_absolute=max(map(abs,delta)),equal_expected_residual40=r40,perturbed_expected_residual40=w40,perturbed_expected_residual134=w134,changed_receiver_rejection_required=True,authority='Independent exact coordinate reconstruction using pinned catalog; Chow implication remains separately reviewed written theorem, no global cycle or filtered period conclusion.'),indent=2)+'\n')
print(json.dumps({'relation_support':sum(bool(x)for x in delta),'max_absolute':max(map(abs,delta)),'probe_count':len(rows)}))
