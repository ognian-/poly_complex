"""Freeze final producer/selection/runtime integrity and source-effort reconciliation."""
from audit_support_v1 import *
import subprocess
initial=read(OUT+'initial-evidence-review-v1.json')
for ref in refs(initial):check(ref)
selected=read(OUT+'current-selection-review-v1.json')
for ref in refs(selected):check(ref)
runtime=D+'review-runtime/seal-runtime-v1.json';rr=list(refs(read(runtime)))
for ref in rr:check(ref)
source=read(D+'analytic/new-source-followups-v1.json')['sources'];assert len(source)==1
assert source[0]['id']=='bms2-1802.03261v2-actual-root-PD' and source[0]['consumer_test_ordinals']==[26,27]
check(source[0]['source']);assert source[0]['exact_source_windows']==[2120,2265]
core=[]
for path,tk,pk in [('integral-history/effort-ledger-v1.json','substantive_total','protected_total'),('analytic/effort-v1.json','denominator','paper_to_execution_numerator'),('geometry/effort-ledger-v1.json','total_substantive_units','paper_to_execution_units'),('root/marking/effort-v1.json','substantive_total','protected_total')]:
 j=read(D+path);total=j[tk];protected=j[pk];assert 0<=protected<=total
 allocations=j.get('rows',j.get('allocation'))
 if allocations:
  def amount(r,keys):return next(r[k]for k in keys if k in r)
  assert sum(amount(r,['substantive_units'])for r in allocations)==total
  assert sum(amount(r,['protected_paper_implementation_units','paper_execution_units','paper_to_execution_units'])for r in allocations)==protected
 core.append(dict(effort=pin(D+path),substantive_total=total,protected_total=protected))
assert sum(r['substantive_total']for r in core)==291 and sum(r['protected_total']for r in core)==159
# Root's final all-lane denominator may include further independent review/runtime effort.
previous=read(read(D+'publication-engineering/opening-capture-advisory-v1.json')['current_search'])['reviewed_frontier']['current_receiver_qualifications'];q=read(previous)
assert len(q['qualifications'])==18
qualpath=H+'reviewed-record-receiver-qualifications-v1.json'
qualification_check='Inherited18 exact source pinned; output comparison performed at actual publication.'
if (ROOT/qualpath).exists():
 actual=read(qualpath);assert actual['qualifications']==q['qualifications'];qualification_check='All18 current output qualifications exactly equal inherited operative prefix; no new historical erratum.'
files=[p for p in (ROOT/D).rglob('*')if p.is_file()]
sizes=sorted([dict(path=str(p.relative_to(ROOT)),bytes=p.stat().st_size)for p in files],key=lambda x:x['bytes'],reverse=True)
assert all(r['bytes']<100_000_000 for r in sizes)
changes=subprocess.check_output(['git','diff','--name-status','63a2d7ab8d138dfe52b487d876d1a559edf28431','--','campaign-code/theory406/','atlas-deltas/theory406/','theory406-*'],cwd=ROOT,text=True).splitlines();assert not changes
result=dict(schema='Theory407IndependentEvidenceIntegrityReview-v1',status='PASS-ADVISORY',independent_of_primary=True,automatic_promotions=0,initial_evidence_review=pin(OUT+'initial-evidence-review-v1.json'),current_selection_review=pin(OUT+'current-selection-review-v1.json'),selected_records=selected['selected_records'],root_mathematics=selected['root_mathematics'],runtime_seal=pin(runtime),runtime_pin_occurrences=len(rr),unique_pins_checked=len(checked),source_addition=pin(D+'analytic/new-source-followups-v1.json'),new_source_count=1,new_source_pairs=2,source_guard='Chosen regular perfect presentation, PD completion/Hodge/Nygaard distinctions and original Galois/K_n/solid residuals retained; source read is not native execution.',core_research_effort=core,core_substantive_total=291,core_protected_total=159,effort_qualification='Retrospective estimates; each agent/family counted once, administration/reading/unchanged replay excluded. Final root all-lane arithmetic remains separately audited.',inherited_qualifications=previous,historical_qualification_count=18,historical_qualification_review=qualification_check,integral_pre_repair_snapshot_unavailable=True,integral_final_v2_review_target=pin(D+'integral-history/advisory-packet-v2.json'),original406_evidence_changes=changes,artifact_sizes=dict(all_under_decimal100MB=True,largest=sizes[:5],campaign_file_count=len(files)),pending=['Fresh actual postactivation public tests','Complete final successor/closure and live remote equality'],mathematical_promotion=False)
freeze('evidence-review-v1.json',result)
print(json.dumps(dict(status='PASS-ADVISORY',pins=len(checked),core_effort=291,protected_core=159)))
