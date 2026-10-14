"""Freeze fresh producer/selection/runtime integrity and effort reconciliation."""
from audit_support_v1 import *
import subprocess
for p in ('initial-evidence-review-v1.json','current-selection-review-v1.json','qualification-extension-review-v1.json'):
    for ref in refs(read(OUT+p)):check(ref)
runtime=D+'review-runtime/seal-runtime-v4.json';rr=list(refs(read(runtime)))
for ref in rr:check(ref)
review=read(D+'review-runtime/review-v2.json')
assert review['status']=='PASS' and review['inherited_service_count']==233 and review['proposed_service_count']==237
old=read(D+'review-runtime/candidate-service-contract-proposals-v1.json')
new=read(D+'review-runtime/candidate-service-contract-proposals-v2.json')
assert new['services']==old['services'] and new['mathematics_changed'] is False
assert review['reviewed_contracts']==pin(D+'review-runtime/candidate-service-contract-proposals-v2.json')
for ref in refs(review):check(ref)
core=[]
for path,tk,pk in [('integral-history/effort-ledger-v1.json','substantive_total','protected_total'),('analytic/effort-v1.json','denominator','paper_to_execution_numerator'),('geometry/effort-ledger-v1.json','total_substantive_units','paper_to_execution_units'),('root/marking/effort-v1.json','substantive_units','protected_paper_to_execution_units')]:
    j=read(D+path);total=j[tk];protected=j[pk];assert 0<=protected<=total
    allocations=j.get('rows',j.get('allocation'))
    if allocations:
        assert sum(r['substantive_units']for r in allocations)==total
        assert sum(next(r[k]for k in ['protected_paper_implementation_units','paper_execution_units','paper_to_execution_units']if k in r)for r in allocations)==protected
    else:
        assert sum(j['detail'].values())==total and sum(j['source_implementation_units'].values())==protected
    core.append(dict(effort=pin(D+path),substantive_total=total,protected_total=protected))
assert sum(r['substantive_total']for r in core)==371 and sum(r['protected_total']for r in core)==176
files=[p for p in (ROOT/D).rglob('*')if p.is_file()]
sizes=sorted([dict(path=str(p.relative_to(ROOT)),bytes=p.stat().st_size)for p in files],key=lambda x:x['bytes'],reverse=True)
assert all(r['bytes']<100_000_000 for r in sizes)
changes=subprocess.check_output(['git','diff','--name-status','54d3e2ab364a830c81d9dcc673ee02500e8f710e','--','campaign-code/theory407/','atlas-deltas/theory407/','theory407-*'],cwd=ROOT,text=True).splitlines();assert not changes
result=dict(schema='Theory408IndependentEvidenceIntegrityReview-v1',status='PASS-ADVISORY',independent_of_primary=True,automatic_promotions=0,initial_evidence_review=pin(OUT+'initial-evidence-review-v1.json'),current_selection_review=pin(OUT+'current-selection-review-v1.json'),qualification_extension_review=pin(OUT+'qualification-extension-review-v1.json'),selected_records=pin(H+'selected-records-input-v1.json'),root_mathematics=pin(H+'mathematical-adjudication-v1.md'),runtime_seal=pin(runtime),runtime_review=pin(D+'review-runtime/review-v2.json'),runtime_pin_occurrences=len(rr),unique_pins_checked=len(checked),runtime_metadata_repair=dict(old=pin(D+'review-runtime/candidate-service-contract-proposals-v1.json'),current=pin(D+'review-runtime/candidate-service-contract-proposals-v2.json'),four_service_rows_identical=True,meaning='Explicit mathematics_changed:false records that runtime admission did not change the pinned mathematical producers. It does not claim that the408 campaign made no mathematical advances.'),core_research_effort=core,core_substantive_total=371,core_protected_total=176,effort_qualification='Retrospective substantive estimates; each family counted once. Reading, administrative serialization, recovered365/402 inputs, unchanged replay and duplicate consumer propagation earn no new implementation credit. Final root all-lane denominator remains separately checked.',effective_unique_historical_qualification_count=26,original407_evidence_changes=changes,artifact_sizes=dict(all_under_decimal100MB=True,largest=sizes[:5],campaign_file_count=len(files)),service_wrapper_portability='The two geometry wrappers pin transitive dependencies before import but name absolute implementation locations in this repository. Relocation portability is not claimed.',pending=['Actual postactivation public recipes and services','Official continuity/closure validation and live remote equality'],mathematical_promotion=False)
freeze('evidence-review-v1.json',result)
print(json.dumps(dict(status='PASS-ADVISORY',pins=len(checked),core_effort=371,protected_core=176)))
