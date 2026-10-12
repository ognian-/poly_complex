"""Root's conservative estimated effort accounting; no time or artifact-count equivalence."""
from pathlib import Path
from fractions import Fraction
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory385/';O=D+'root/'
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
rows=[]
for lane,total,protected,p in [
 ('geometry',18,7.5,'geometry/effort-v1.json'),
 ('integral-history',16,10,'integral-history/coverage-receipt-v1.json'),
 ('analytic',15,6.5,'analytic/effort-and-lanes-v1.json'),
 ('root-prismatic',8,3,'root/prismatic/effort-v1.json'),
 ('independent-integral-reconstruction',10,4,'review-integral/review-v1.json'),
 ('independent-prismatic-reconstruction',8,3,'review-prismatic/review-v1.json'),
 ('independent-geometry-reconstruction',12,3.5,'review-geometry/paper-execution-effort-v1.json'),
 ('independent-analytic-reconstruction',8,3,'review-analytic/effort-and-lanes-v1.json'),
 ('runtime-source-CLI-and-trajectory-review',4,0,'review-runtime/review-v1.json'),
 ('successor-mathematical-design',3.5,0,'successor-prep/effort-v1.json'),
 ('blind-four-client-sentinels',.5,0,'blind/advisory-v1.json'),
 ('root-mathematical-adjudication',5,0,'root/mathematical-adjudication-v1.md'),
 ('integration-and-final-publication-audit',3,0,'review-publication/source-association-correction-review-v1.json'),
 ('literal-published-manual-review',.5,0,'root/manual-input-v1.md')]:
 rows.append(dict(lane=lane,substantive_units=total,protected_paper_implementation_units=protected,evidence=pin(D+p)))
total=sum(Fraction(str(r['substantive_units']))for r in rows);protected=sum(Fraction(str(r['protected_paper_implementation_units']))for r in rows)
assert protected/total>=Fraction(1,4)
x=dict(schema='PaperExecutionEffortReconciliation-v1',status='PASS',rows=rows,total_substantive_units=float(total),protected_implementation_units=float(protected),protected_fraction=str(protected/total),minimum_fraction='1/4',automatic_promotions=0,
 accounting='Estimated substantive research, source-compatible implementation, independent reconstruction, mathematical adjudication and successor design; not elapsed time, tokens or artifact counts. Shared companion checks count once. Final publication/manual review effort is conservatively reserved prospectively and must separately pass; changed scope requires append-only reconciliation.',
 excluded_credit=['retrieval alone','source reading without implementation','written theorem alone','inventory and receipt assembly','source-index repair','publication engineering','pin checking','unchanged replay'],
 protected_implementations=['Actual CM11 product matrices and integer splittings, X3 bilinear construction and source curve markings',
 'Source Clifford component, finite Hermitian cycle lattice, Laurent pairing and positive-characteristic recursion',
 'Full integral weight10 allowed boundaries, signed Fox/local-system powers, nonunimodular exterior and sevenary adapters',
 'Initialized recorder laws, mixed jets, physical local prisms, literal log/power DAG and affine/Tietze/circuit source tests',
 'Rational Gamma, above-one Thorin, growing Stein local composition, joint CIR clocks and refining relative Dirac/CP',
 'Actual original-channel BKM/corner, positive Thorin quadrature, contact curvature and weighted divergence source probes',
 'Finite actual CM normalizer/tensor arithmetic and reduced Roos prefix, including distinct independent source-compatible reconstruction'],
 root_effort_qualification='Protected geometry-review credit is3.5 instead of5: exclude1.5 public transport testing. Analytic-primary credit is6.5 instead of7: exclude the two0.25 written operator/entropy portions conservatively. Root and prismatic reviewer each have3 units of source-compatible implemented probes; their written solid/descent proofs receive no protected credit. No administration, source reading, unchanged replay, future implementation budget, parser-only work or new Lean claim receives protected credit.')

p=R/O/'paper-execution-effort-reconciliation-v1.json';b=(json.dumps(x,sort_keys=True,indent=2)+'\n').encode()
if p.exists():assert p.read_bytes()==b
else:p.write_bytes(b)
print(json.dumps(dict(status='PASS',total=float(total),protected=float(protected),fraction=str(protected/total))))
