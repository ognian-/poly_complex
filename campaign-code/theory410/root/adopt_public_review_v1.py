"""Root adoption of actual postactivation public checks; no new mathematics."""
import json,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[3];H='campaign-code/theory410/root/';P=H+'public-validation/'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
p=P+'review-advisory-v1.json';j=read(p)
assert j['status']=='PASS' and j['automatic_promotions']==0 and j['root_adjudicated'] is False
assert j['checked_services_discovered']==244 and j['all_selected_records_equal_exact_root_selection'] is True
assert j['current_selected_role']==pin(H+'selected-records-input-v1.json')
assert j['reviewed_library']==dict(total=2664,scoped_results=2419,pending_questions=245)
assert j['current_required_qualification_count']==38 and j['literal_fenced_commands']==13
assert len(j['checked_invocations'])==9 and len(j['native_invocations'])==4
assert {'positive','changed','partial','hostile'}<={x['case_class'] for x in j['native_invocations']}
assert all(x['passed'] for x in j['checked_invocations']+j['manual_commands']+j['native_invocations'])
assert j['current_configuration']==pin('theory410-search-current-v3.json')
assert j['current_manual']==pin('theory410-search-manual-v3.md')
assert (R/'search-current.json').read_bytes()==(R/j['current_configuration']['path']).read_bytes()
assert (R/'search-manual.md').read_bytes()==(R/j['current_manual']['path']).read_bytes()
j.update(root_adjudicated=True,root_adoption_required=False,adjudicated_by='root',root_adoption=dict(source_advisory=pin(p),publication_review=pin('campaign-code/theory410/review-publication/after-publication-review-v3.json'),actual_service_review=pin('campaign-code/theory410/review-publication/public-runtime-v3/review-v1.json'),snapshot_admission=pin(H+'current-documentation-snapshot-adoption-v2.json'),native_reader_compatibility=pin(H+'inherited-native-reader-compatibility-review-v1.json'),reason='Root accepts actual public service/manual/native and exact qualified-view checks under the repaired final configuration. Historical failed activations remain evidence; no mathematical promotion or native constructor change.',arithmetic_or_execution_changed=False,automatic_promotions=0))
out=R/P/'review-v1.json';b=(json.dumps(j,indent=2,sort_keys=True)+'\n').encode()
if out.exists():assert out.read_bytes()==b
else:out.write_bytes(b)
print('Root adopted9 checked calls,13 literal manual recipes and4 native routing cases')
