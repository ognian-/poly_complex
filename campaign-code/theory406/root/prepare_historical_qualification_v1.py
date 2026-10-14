"""Append-only root correction of the invalid exact-curve Eomega enclosure."""
import hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parents[3];D='campaign-code/theory406/'
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
p='atlas-deltas/theory405/reviewed-records-v1.json'
row=next(r for r in json.loads((R/p).read_text())['records'] if r['test_ordinals']==[83])
canonical=json.dumps(row,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
q=dict(record_id=row['id'],historical_record_manifest=pin(p),historical_record_sha256=hashlib.sha256(canonical).hexdigest(),historical_statement=row['statement'],historical_guards=row['guards'],current_statement='The actual primitive elliptic cycle constructions and exact determinant-one basis changes remain valid. The old405 integral-history Eomega numerical enclosure is invalid for the exact curve because Python float coercion rounded its algebraic roots. Use the corrected exact-coefficient768-bit period matrix and the reviewed406 C basis-composition square; the original root405 C4x16 certificate is unaffected.',current_guards=row['guards']+['The405 integral-history Eomega intervals must not certify exact-curve periods; all four are disjoint from the corrected exact-input intervals.','Ball overlap verifies consistency, not geometric integral existence. Primitive Betti cycles and the independently proved comparison supply existence.','Corrected source curve and declared branch/orientation must be retained.'],retained_residual=row['remaining_operand'],evidence=[pin(D+'review-marking/inherited-elliptic-erratum-v1.json'),pin(D+'review-integral/elliptic-periods-corrected-v1.json'),pin(D+'review-integral/advisory-packet-v1.json'),pin(D+'review-marking/advisory-packet-v1.json')],root_decision='Root adopts the independently reconstructed float-coercion diagnosis and exact-input correction. Historical files stay immutable; current search explicitly qualifies the affected405 written record.',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,native_execution=False,local_completion_not_asserted=True)
j=dict(schema='Theory406AdditionalHistoricalQualifications-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,qualifications=[q])
out=R/D/'root/historical-qualification-admission-v1.json';b=(json.dumps(j,indent=2,sort_keys=True)+'\n').encode()
if out.exists():assert out.read_bytes()==b
else:out.write_bytes(b)
print(row['id'])
