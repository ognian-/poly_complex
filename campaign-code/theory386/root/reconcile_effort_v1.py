"""Conservative retrospective effort reconciliation; no artifact-count credit."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
import json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory386/'
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
specs=[
 ('geometry primary',27,10.5,'geometry/effort-v1.json','Actual source-compatible matrix, signed, finite geometry, recursion and projector implementation.'),
 ('analytic primary',23,10.75,'analytic/effort-and-lanes-v1.json','Conservatively remove0.5 sector/entropy implementation credit; retain changed Gamma, angular, CIR, Thorin, Stein, history, refinement, graph and normalization implementations.'),
 ('integral primary',38,13,'review-integral/paper-execution-effort-v1.json','Use independent13/38 correction, not primary30/38. Work2 and weight11 original research receive no paper implementation credit.'),
 ('root prismatic primary',12,5,'root/prismatic/effort-v1.json','Actual CM curve/polarization, Witt carry/twist and special-divisor source implementations; written solid proof excluded.'),
 ('geometry independent review',12,2.5,'review-geometry/paper-execution-effort-v1.json','Only changed Hermitian1.5 and Kummer/nilpotent1 credited; remove all1.5 ghost transport/parser/reconstruction credit conservatively.'),
 ('analytic independent review',12,4,'review-analytic/effort-and-lanes-v1.json','Changed source-compatible numeric/algebraic implementation and literal rounding repair. Historical contact recovery and written review excluded.'),
 ('integral independent review',12,0,'review-integral/review-seal-v1.json','Root estimate for full independent mathematical/source reconstruction, literal chart repair and hostile analysis; no extra protected credit to avoid duplicate primary reconstruction credit.'),
 ('prismatic independent review and surprise',36,14,'review-prismatic/effort-v1.json','Changed Witt/CM service arithmetic7 and new source pairing/orbit/adaptive Bezout implementation7; reading9 and written reconstruction13 unprotected.'),
 ('runtime and trajectory',5,0,'review-runtime/review-v1.json','Public service verification, deterministic policy comparisons and parser/qualification controls; no paper implementation credit.'),
 ('successor design',4,0,'successor-prep/effort-v1.json','Complete54-test and46-source-action future design is substantive planning, not implementation.'),
 ('blind benchmark sentinels',0.5,0,'blind/root-adjudication-v1.json','Cheap frozen four-client blind pass, root conservative effort estimate.'),
 ('root mathematical integration',12,0,'root/mathematical-adjudication-v1.md','Personal receiver-local proof/admission, all-binding coverage and postchange cross-line comparisons; excludes formatting and waiting.'),
 ('new selective Lean kernel',2,0,'root/retraction-transport/formal-receipt-v1.json','Five ring transport implications; no protected paper credit for this abstract formal kernel.'),
 ('publication and continuity skeptical review',6,0,'review-publication/successor-review-v1.json','Reviewer supplied estimate includes local completion, source associations, closure exact sets, successor and installed publication audit. Reading and engineering receive zero protected credit.'),
 ('root public integration and manual verification',4,0,'root/manual-input-v1.md','Conservative inclusive allowance for publication/closure implementation and actual recipe verification; zero protected credit, with final completion checked separately.')
]
rows=[dict(lane=n,substantive_units=t,protected_implementation_units=p,evidence=pin(D+f),decision=d)for n,t,p,f,d in specs]
total=sum(Fraction(str(r['substantive_units']))for r in rows);protected=sum(Fraction(str(r['protected_implementation_units']))for r in rows)
assert protected/total>=Fraction(1,4)
receipt=dict(schema='Theory386PaperExecutionEffortReconciliation-v1',status='PASS',automatic_promotions=0,root_adjudicated=True,estimated=True,
 unit='Retrospective conservative relative active substantive research/implementation units, not time telemetry, token counts, artifact counts or independent-sample counts.',
 rows=rows,total_substantive_units=float(total),protected_implementation_units=float(protected),protected_fraction=str(protected/total),minimum_fraction='1/4',
 exclusions=['Reading-only work','Administration, formatting and waiting','Unchanged replay','Written mathematics without new implementation','Parser/qualification engineering','Future26/72 allocation','Duplicate companion receipts and unchanged reconstructed calculations'],
 native_composable_constructors=0,new_separately_callable_checked_services=21,new_scoped_written_records=48,
 final_review_allowance_has_no_protected_credit=True,final_runtime_publication_and_closure_PASS_required_separately=True,
 baseline_plan='22/64 planned substantive units; this receipt replaces the estimate for actual campaign accounting without rewriting the plan.')
p=R/D/'root/paper-execution-effort-reconciliation-v1.json';b=(json.dumps(receipt,sort_keys=True,indent=2)+'\n').encode()
if p.exists():assert p.read_bytes()==b
else:p.write_bytes(b)
print(json.dumps(dict(status='PASS',total=str(total),protected=str(protected),fraction=str(protected/total))))
