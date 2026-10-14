"""Fresh current evidence integrity review. No mathematics is promoted or republished."""
from audit_support_v1 import *
import subprocess
seals=[]
for name in ['integral-history/seal-v2.json','analytic/seal-v1.json','geometry/seal-v1.json','root/marking/seal-v1.json','review-integral/seal-v1.json','review-analytic/seal-v1.json','review-geometry/seal-v1.json','publication-engineering/seal-v1.json']:
 path=D+name;j=read(path);occ=list(refs(j))
 for r in occ:check(r)
 nested=[]
 for key in ['manifest','evidence_manifest']:
  if key in j:
   m=read(j[key]);rr=list(refs(m))
   for r in rr:check(r)
   nested.append(dict(manifest=j[key],pin_occurrences_checked=len(rr)))
 seals.append(dict(seal=pin(path),pin_occurrences_checked=len(occ),nested_manifests=nested))
extra=D+'review-geometry/NS-index720-addendum-v1.json';ns=read(extra)
assert ns['status']=='PASS' and ns['index_geometric_NS18_basis_in_full_integral_NS']==720
assert ns['compact_NS_discriminant_absolute']==2304
assert abs(ns['geometric_NS18_Gram_determinant'])==2304*720**2
history=read(D+'integral-history/publication-history-v1.json')
assert 'not retained' in history['earlier_seal_history_qualification']
qualification=read(D+'publication-engineering/engineering-qualification-v1.json')
assert qualification['regressions_passed']==20 and qualification['source_roles']==24
for r in refs(qualification):check(r)
manifest=read(qualification['effective_predecessor_manifest'])
for r in refs(manifest):check(r)
base='63a2d7ab8d138dfe52b487d876d1a559edf28431'
changes=subprocess.check_output(['git','diff','--name-status',base,'--','campaign-code/theory406/','atlas-deltas/theory406/','theory406-*'],cwd=ROOT,text=True).splitlines()
assert not changes,changes
files=[p for p in (ROOT/D).rglob('*')if p.is_file()]
sizes=sorted([dict(path=str(p.relative_to(ROOT)),bytes=p.stat().st_size)for p in files],key=lambda x:x['bytes'],reverse=True)
assert all(r['bytes']<100_000_000 for r in sizes)
previous=read(read(D+'publication-engineering/opening-capture-advisory-v1.json')['current_search'])['reviewed_frontier']['current_receiver_qualifications']
q=read(previous);assert len(q['qualifications'])==18
out=dict(schema='Theory407IndependentOpeningEvidenceReview-v1',status='PASS-ADVISORY',independent_of_primary=True,automatic_promotions=0,stage='sealed-producer-review-and-engineering-before-current-selection',seals=seals,unique_pins_checked=len(checked),index720_addendum=pin(extra),index720_discriminant_arithmetic=True,engineering_qualification=pin(D+'publication-engineering/engineering-qualification-v1.json'),engineering_regression_credit='Inspected sealed20 passing tests and exact pins. No duplicate historical mathematical replay or new execution claim.',inherited_qualification_source=previous,inherited_qualification_count=18,integral_history_qualification=pin(D+'integral-history/publication-history-v1.json'),initial_integral_pre_repair_snapshot_unavailable=True,original406_evidence_changes=changes,artifact_sizes=dict(largest=sizes[:5],campaign_file_count=len(files),all_under_decimal100MB=True),pending=['Exact root mathematical selection and current runtime artifacts','Complete successor and exact-binding review','Fresh public activation tests'],mathematical_promotion=False)
freeze('initial-evidence-review-v1.json',out)
print(json.dumps(dict(status=out['status'],unique_pins=len(checked),seals=len(seals),historical_qualifications=18)))
