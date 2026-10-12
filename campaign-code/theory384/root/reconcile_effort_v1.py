"""Root's conservative estimated effort accounting; no time or artifact-count equivalence."""
from pathlib import Path
from fractions import Fraction
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory384/';O=D+'root/'
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
rows=[]
for lane,total,protected,p in [
 ('geometry',12,5.5,'geometry/paper-execution-effort-v1.json'),
 ('integral-history',12,5,'integral-history/coverage-receipt-v1.json'),
 ('analytic',11,6,'analytic/effort-and-lanes-v1.json'),
 ('root-prismatic',6,2,'root/prismatic/effort-v1.json'),
 ('independent-integral-reconstruction',4.5,1.5,'review-integral/review-v1.json'),
 ('independent-prismatic-reconstruction',4.5,1.5,'review-prismatic/review-v1.json'),
 ('independent-geometry-reconstruction',5,1.5,'review-geometry/paper-execution-effort-v1.json'),
 ('independent-analytic-reconstruction',4.5,.5,'review-analytic/effort-and-lanes-v1.json'),
 ('runtime-source-CLI-and-trajectory-review',3.5,0,'review-runtime/review-v1.json'),
 ('successor-mathematical-design',2.5,0,'successor-prep/effort-v1.json'),
 ('blind-four-client-sentinels',.5,0,'blind/advisory-v1.json'),
 ('root-mathematical-adjudication',3,0,'root/mathematical-adjudication-v1.md'),
 ('integration-and-final-publication-audit',2,0,'integration-audit/review-v1.json'),
 ('literal-published-manual-review',.5,0,'root/manual-input-v1.md')]:
 rows.append(dict(lane=lane,substantive_units=total,protected_paper_implementation_units=protected,evidence=pin(D+p)))
total=sum(Fraction(str(r['substantive_units']))for r in rows);protected=sum(Fraction(str(r['protected_paper_implementation_units']))for r in rows)
assert protected/total>=Fraction(1,4)
x=dict(schema='PaperExecutionEffortReconciliation-v1',status='PASS',rows=rows,total_substantive_units=float(total),protected_implementation_units=float(protected),protected_fraction=str(protected/total),minimum_fraction='1/4',automatic_promotions=0,
 accounting='Estimated substantive research, source-compatible implementation, independent reconstruction, mathematical adjudication and successor design; not elapsed time, tokens or artifact counts. Shared companion checks count once. Final publication/manual review effort is conservatively reserved prospectively and must separately pass; changed scope requires append-only reconciliation.',
 excluded_credit=['retrieval alone','source reading without implementation','written theorem alone','inventory and receipt assembly','source-index repair','publication engineering','pin checking','unchanged replay'],
 protected_implementations=['Actual CM11 integral blocks and actual X3 power homotopy','Source376 seven-rule and length/register/control adapters; nonlinear projective jets','Third integral exterior kernel, signed transpose and sixary source adapters','Half-integer Gamma unconditional producer, original Thorin and CIR adapters, finite Dirac/CP and source-feature implementations','Actual elliptic LT formal-series, CM11 point-count and finite CM Roos implementation','Fresh independent source-compatible arithmetic/reconstruction implementations, with reading and repeated unchanged computations excluded'],
 root_effort_qualification='Root prismatic protected credit is limited to2units for implemented finite Roos, actual endomorphism/formal series and actual CM11 counts; ordinary-derived proof and new W-module/nonvanishing deductions receive no protected implementation credit. Analytic review receives0.5 only for new source-energy hostile and source-feature implementation; parser fixes have no protected credit. No new Lean claim.')
p=R/O/'paper-execution-effort-reconciliation-v1.json';b=(json.dumps(x,sort_keys=True,indent=2)+'\n').encode()
if p.exists():assert p.read_bytes()==b
else:p.write_bytes(b)
print(json.dumps(dict(status='PASS',total=float(total),protected=float(protected),fraction=str(protected/total))))
