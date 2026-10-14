"""Root adoption of actual postactivation execution, with original receipt retained."""
import json,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[3];H='campaign-code/theory409/root/';P=H+'public-validation/'
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
p=P+'review-advisory-v1.json';j=json.loads((R/p).read_text())
assert j['status']=='PASS' and j['automatic_promotions']==0 and j['root_adjudicated']is False
assert j['checked_services_discovered']==241 and j['all_selected_records_equal_exact_root_selection']is True
assert j['current_selected_role']==pin(H+'selected-records-input-v2.json')
assert j['reviewed_library']=={'total':2575,'scoped_results':2330,'pending_questions':245}
assert j['current_required_qualification_count']==26
assert {'positive','changed','partial','hostile'}<={x['case_class']for x in j['native_invocations']}
assert all(x['passed']for x in j['checked_invocations']+j['manual_commands']+j['native_invocations'])
j.update(root_adjudicated=True,root_adoption_required=False,adjudicated_by='root',root_adoption=dict(source_advisory=pin(p),publication_review=pin('campaign-code/theory409/review-publication/after-publication-review-v1.json'),runtime_authority_comparison=pin('campaign-code/theory409/review-runtime/public-authority-comparison-review-v1.json'),reason='Root inspected actual service/manual/native receipts and exact current qualified owner comparison. Accept execution validation without broader mathematical or native promotion.',arithmetic_or_execution_changed=False,automatic_promotions=0))
out=R/P/'review-v1.json';b=(json.dumps(j,indent=2,sort_keys=True)+'\n').encode()
if out.exists():assert out.read_bytes()==b
else:out.write_bytes(b)
print('Root adopted actual public review:',len(j['checked_invocations']),'checked calls,',j['literal_fenced_commands'],'manual recipes')
