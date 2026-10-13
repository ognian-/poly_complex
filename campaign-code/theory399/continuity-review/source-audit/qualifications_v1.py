"""Preserve raw primary claims with mandatory independent-review qualifications."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
def pin(p):
    b=(ROOT/p).read_bytes()
    return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
rows=[]
for f,key in [('analytic-review/review-packet-v1.json','decisions'),('geometry-review/advisory-review-v1.json','records')]:
    path='campaign-code/theory399/'+f
    d=json.loads((ROOT/path).read_text())
    for i,r in enumerate(d[key]):
        rows.append(dict(consumer_test_ordinal=r['ordinal'],qualification=r.get('scope_decision',r.get('review')),
                         verdict=r['verdict'],review_ref=dict(manifest=pin(path),json_pointer=f'/{key}/{i}'),
                         raw_primary_statement_is_not_automatically_adopted=True,
                         independent_execution_credit_added_by_overlay=0))
packet=dict(schema='Theory399SourceConsumerMandatoryReviewOverlay-v1',
            applies_to=[pin('campaign-code/theory399/continuity-review/source-audit/all-source-consumer-map-v1.json'),
                        pin('campaign-code/theory399/continuity-review/source-audit/missing-source-consumer-probes-v1.json')],
            rows=rows,additional_qualifications=[
                dict(consumer_test_ordinals=[23,24,29,32],
                     qualification='Multiplier12 correspondence is a polarized similitude, not a literal isometry without normalization. Top ch4/v4 numbers are integrated degrees; full top Chow and Chow idempotence are not established.'),
                dict(consumer_test_ordinals=[50,57,66,69],
                     qualification='F3-defined curves span the rational Frobenius-fixed numerical dual (rank5 or8); the full geometric detector spaces have dimensions25 or40. Pairing completeness is not integral Chow equality or arbitrary CH1 classification.'),
                dict(consumer_test_ordinals=[64,71],
                     qualification='The killed interval direct sum has zeta_interval(s)=zeta_Riemann(2s) zeta_AF(s), not exact AF isospectrality. Only the leading pole lattice is preserved.'),
                dict(consumer_test_ordinals=[9],
                     qualification='Negative fixed-real phase curvature holds uniformly in the amplitude cube; saddle applies only at an actual amplitude critical point. The remainder is bounded uniformly per epsilon squared, not per epsilon squared times M.'),
            ],
            automatic_promotions=0,authority='Read-only integration overlay; root sole promotion boundary.')
raw=(json.dumps(packet,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode()
target=OUT/'mandatory-review-qualifications-v1.json'
assert not target.exists() or target.read_bytes()==raw
target.write_bytes(raw)
print(json.dumps(pin(str(target.relative_to(ROOT))),sort_keys=True))
