"""Append a final seal supplement; preserve the earlier filename snapshot."""
from audit_support_v1 import *
import json

reviews=[]
for lane,advisory in [('review-integral','advisory-v1.json'),('review-analytic','final-advisory-v1.json'),('review-geometry','advisory-v1.json')]:
    seal_path=PREFIX+lane+'/seal-v1.json'
    seal=read(seal_path)
    walk_pins(seal)
    candidates=[p for p in seal['files'] if p['path'].endswith('/'+advisory)]
    if not candidates and lane=='review-geometry':
        candidates=[p for p in seal['files'] if 'advisory' in Path(p['path']).name]
    assert len(candidates)==1,(lane,'unique-sealed-advisory',candidates)
    ap=candidates[0];value=read(ap['path']);walk_pins(value)
    assert value.get('blocking_issues',[])==[]
    assert seal['automatic_promotions']==0 and value['automatic_promotions']==0
    reviews.append(dict(lane=lane,seal=pin(seal_path),advisory=ap,blocking_issues=[]))

proposal=read(PREFIX+'review-publication/coverage-proposal-v1.json')
for lane in ('analytic','geometry','integral-history'):
    rows=[r for r in proposal['rows'] if r['lane']==lane]
    for r in rows:
        check_pin(r['pass_ref']['manifest']);check_pin(r['individually_authored_facet_ref']['manifest'])
        if lane=='analytic':
            assert '/review-analytic/actual-' in r['pass_ref']['manifest']['path']
            assert '/review-analytic/actual-' in r['individually_authored_facet_ref']['manifest']['path']
            assert r['source_proposed_test_executed_as_written'] is False
    assert rows
summary=read(PREFIX+'review-analytic/actual-coverage-summary-v1.json')
assert summary['reviewer_actual_bounded_guard_probes']==258
assert summary['grouped_mathematical_probe_families']==44
receipt=save('final-review-seal-supplement-v1.json',dict(schema='Theory377FinalReviewerSealSupplement-v1',
    status='PASS-ENGINEERING-ONLY',proposal=pin(PREFIX+'review-publication/coverage-proposal-v1.json'),reviews=reviews,
    clarification='The earlier proposal reviewer_state reports literal advisory-v1 filename presence at build time. Analytic uses final-advisory-v1; this supplement verifies the actual final sealed advisories without rewriting that historical snapshot.',
    analytic_actual_coverage=pin(PREFIX+'review-analytic/actual-coverage-summary-v1.json'),
    required_root_binding='Root receiver coverage must bind the actual analytic supplement. Original258 prospective-only author rows do not establish substantive execution.',
    all_proposal_actual_pass_pins_unchanged=True,verified_pins=list(FILE_CHECKS.values()),root_adjudicated=False,
    automatic_promotions=0,authoritative_mutations=0),compact=True)
print(json.dumps(dict(status='PASS-ENGINEERING-ONLY',receipt=receipt)))
