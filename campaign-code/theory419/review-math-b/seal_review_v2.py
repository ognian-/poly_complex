from pathlib import Path
import json,gzip,hashlib
D=Path(__file__).parent
def pin(p):
    p=Path(p);b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def check(p):
    actual=pin(p['path']);assert actual['sha256']==p['sha256'] and actual['bytes']==p['bytes']
base=json.load(open(D/'advisory-v1.json'))
for p in base['inputs']+base['evidence']:check(p)
qualpath='campaign-code/theory419/analytic/observer-noise-qualification-v3.json'
q=json.load(open(qualpath));affected=[8,13,14,35,41,49,64,65,70]
assert q['affected_test_ordinals']==affected
assert sorted(x['ordinal'] for x in q['per_test_qualifications'])==affected
counts=[]
for x in q['consumer_propagation']:
    check(x['manifest']);p=Path(x['manifest']['path']);raw=p.read_bytes()
    obj=json.loads(gzip.decompress(raw) if p.suffix=='.gz' else raw)
    expected=[]
    for i,row in enumerate(obj['rows']):
        s=json.dumps(row)
        if '/mechanisms/observer' in s or '/mechanisms/metric' in s or row.get('consumer_test_ordinal') in affected:expected.append(f'/rows/{i}')
    assert expected==x['full_original_consumer_json_pointers'] and len(expected)==x['qualified_consumer_rows']
    counts.append({'manifest':str(p),'qualified_rows':len(expected)})
assert [x['qualified_rows'] for x in counts]==[657,606,75,0]
for x in q['per_test_qualifications']:
    check(x['full_original_record_ref']['manifest']);check(x['full_original_test_ref']['manifest']);check(x['correction'])
advisory='campaign-code/theory419/analytic/advisory-packet-v3.json';packet=json.load(open(advisory));check(packet['correction_qualification']);check(packet['exact_correction_output']);check(packet['independent_correction_check'])
final=dict(base)
final['schema']='Theory419IndependentMathBReview-v2'
final['status']='PASS-WITH-EXPLICIT-AUTHORITY-AND-RECEIVER-GUARDS'
final['previous_review']=pin(D/'advisory-v1.json')
final['blocking_corrections']=[]
final['unresolved_mathematical_blockers']=[]
final['resolved_correction']={'old_claim':'Original raw-coordinate noise boxes imply the certified local inverse image condition','status':'REJECTED-AND-SUPERSEDED','operative_qualification':pin(qualpath),'operative_analytic_advisory':pin(advisory),'operative_analytic_seal':pin('campaign-code/theory419/analytic/seal-v3.json'),'independent_correction_check':pin(D/'observer-correction-check-output-v1.json'),'bounded_inherited_check':pin(D/'inherited-observer-check-v1.json'),'exact_affected_ordinals':affected,'propagation_counts':counts,'peer_overlay':'Required on any importing peer/root observer or metric consumer; no original question or completion predicate removed.'}
for row in final['families']:
    if row['family']=='observer-Fisher-noise':
        row['authority']='INDEPENDENT-COVARIANCE-AND-INVERSE-EVENT-VERIFICATION'
        row['boundary']='Original raw boxes rejected; same covariance admits a different preconditioned Gaussian event at truth theta0; changed smaller-noise receiver explicit; no global inverse or density/geometric Fisher identity.'
final['evidence']+=list(map(pin,[D/'review-addendum-v2.md',D/'observer-correction-check-output-v1.json',D/'inherited-observer-check-v1.json']))
final['effort']={'unit':'Retrospective estimated substantive agent-minutes, not elapsed telemetry','point_estimate':29,'uncertainty_range':[22,39],'protected_source_to_execution':0,'reading_only_credit':0,'duplicate_adapter_credit':0,'administration_and_waits_excluded':True}
final['root_remaining_adoption_requirements']=['Use the operative observer v3 overlay in every affected publication and successor consumer.','Retain every family-specific authority boundary in the review and its base packet.','Current search may clarify inherited418 observer wording as preconditioned image; no418 theorem is retracted.']
(D/'advisory-v2.json').write_text(json.dumps(final,indent=2)+'\n')
files=[pin(p) for p in sorted(D.iterdir()) if p.is_file() and p.name not in ('seal-v1.json','seal-review-run-v2.log')]
(D/'seal-v1.json').write_text(json.dumps({'schema':'Theory419IndependentMathBSeal-v1','advisory':pin(D/'advisory-v2.json'),'files':files,'automatic_promotions':0},indent=2)+'\n')
print(json.dumps({'status':final['status'],'advisory':pin(D/'advisory-v2.json'),'seal':pin(D/'seal-v1.json'),'files':len(files),'effort':final['effort']}))
