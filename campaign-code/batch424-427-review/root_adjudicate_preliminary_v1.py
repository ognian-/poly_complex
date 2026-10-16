"""Root's append-only preliminary audit disposition; no atlas promotion."""
import json
from pathlib import Path
from hashlib import sha256

ROOT = Path(__file__).resolve().parents[2]
D = Path(__file__).resolve().parent


def pin(path):
    path = ROOT / path
    data = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(data), sha256=sha256(data).hexdigest())


def write(path, data):
    path = ROOT / path
    assert not path.exists(), path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + '\n')


audit = 'campaign-code/batch424-427-review/source-reconstruction-v1/'
decision = dict(
    schema='Batch424427RootPreliminaryAdjudication-v1',
    root_adjudicated=True, adjudicated_by='root', automatic_promotions=0,
    status='ACCEPT-BOUNDED-MATHEMATICS-AND-MANDATORY-SUCCESSOR-QUESTION',
    preliminary=pin('campaign-code/batch424-427-review/seal-preliminary-v1.json'),
    changed_source_audit=pin(audit+'seal-v1.json'),
    root_review='Read exact source proof, actual pairing derivation, inverse-Gram implementation, observer matrices and integral basis change; checked alternating signs, rank-two invariant argument and actual-domain restrictions. Independent source review retained. No unchanged runtime replay required.',
    accepted=[
        'For j=0,1, Wj=3phi(Bj)+3Bj-2sumBi is nonzero integral and spans the joint observer kernel on the actual seven-dimensional rational span. Its real span is also seven-dimensional: rational integral-coordinate independence persists over R.',
        'The new target phi(Bj) has plane pairings (1,0), and projects to Bj on the actual unimodular plane (h-A0,Bj). The residual is nonzero, orthogonal to that plane and outside the old six-span.',
        'The source supplies rational Gram inversion only after the actual geometric pairings are proved; its Hermitian cycle-spanning theorem is not transported.'
    ],
    guards=[
        'Observer kernel is not intersection-pairing radical.',
        'Primitive only in the two displayed generated integral modules; ambient saturation and full phi98 coordinates remain unknown.',
        'Do not infer independence of W0 and W1, full49 periods, original markings, algebraic cycle construction or an arbitrary inverse.',
        'Existing restricted services remain valid; no extension of their domain is admitted.'
    ],
    search_disposition='Admitted written bounded result for integration in427; no service, native constructor or automatic current-atlas mutation in this audit.',
    root_additional_effort=dict(substantive=2, protected=0, attribution=425, unit='estimated active agent-minutes'),
    final_batch_audit_pending=True, goal_complete=False
)
write('campaign-code/batch424-427-review/root-preliminary-adjudication-v1.json', decision)

question = dict(
    id='batch425-source-gram-expanded-observer-kernel',
    question='Construct an additional certified holomorphic observable or actual geometric pairing/coordinate map separating Wj, and a guarded reconstruction on a declared enlarged integral lattice. Retain full98 and original Work2/poly/object/18/84/134 chain, cup and de Rham comparisons.',
    completion_test='An actual new observable is proved nonzero on Wj; exact rank/kernel and retained map on the stated enlarged receiver are checked, with generated-lattice versus ambient saturation explicitly separated.',
    tests=[83,87,89], question_closed=False,
    producer=pin(audit+'source-and-proof-v1.json'),
    evidence=pin(audit+'output-v1.json'),
    root_admission=pin('campaign-code/batch424-427-review/root-preliminary-adjudication-v1.json'),
    source_identity='arxiv:2610.01731',
    watched_producers=['actual C49 holomorphic periods','integral phi98 action','geometric intersection pairings','original marking comparisons'],
    automatic_promotions=0
)
write('planning/after-theory426/mandatory-observer-addendum-v1.json', dict(
    schema='Theory427MandatoryOpeningAddendum-v1', questions=[question],
    inherited_complete_scope=pin('planning/after-theory426/scope-v1.json'),
    rule='Merge before427 opening; conserve every inherited obligation. All three consumer joins remain pending until a precise answer is root-adjudicated. Carry unfinished facets into428.',
    additional_discovery_count=1, additional_consumer_count=3,
    mathematical_execution_credit_created_by_registration=0, automatic_promotions=0
))

rows=[]
for campaign, oldpath, oldtotal, oldprotected, review, extra, protected in [
    (424,'campaign-code/theory424/root/research-effort-final-v1.json',268.25,101.9,6,0,0),
    (425,'campaign-code/theory425/root/paper-execution-effort-v2.json',377.4,96.2,8,20,6),
    (426,'campaign-code/theory426/root/effort-final-v1.json',328.5,95,10,0,0),
]:
    total=oldtotal+review+extra
    p=oldprotected+protected
    rows.append(dict(campaign=campaign, prior=pin(oldpath), prior_substantive=oldtotal,
                     prior_protected=oldprotected, preliminary_review=review,
                     changed_source_audit_and_root_review=extra,
                     new_protected_implementation=protected, total_substantive=total,
                     total_protected=p, fraction=p/total, quarter_satisfied=p>=total/4))
assert all(r['quarter_satisfied'] for r in rows)
write('campaign-code/batch424-427-review/root-effort-reconciliation-v1.json', dict(
    schema='Batch424427AppendOnlyEffortReconciliation-v1', rows=rows,
    status='PASS-AT-PRELIMINARY-CHECKPOINT', final_aggregate_review_still_pending=True,
    estimate_not_instrumented=True, unit='estimated active substantive agent-minutes',
    attribution='New source reconstruction is a425 postclosure changed-dependency audit. Count its18 units plus2 root review once; no426 or427 duplicate credit.',
    protected_basis='Accept6 units for actual new geometric pairing derivation and source Gram projection implementation. The new period-kernel computation, reading and all review receive0 protected credit.',
    historical_accounting_unchanged=True, automatic_promotions=0
))

p=ROOT/'research-frontier-current.json'
current=json.loads(p.read_text())
current['mandatory_successor_addenda'].append(pin('planning/after-theory426/mandatory-observer-addendum-v1.json'))
current['next_scope_refresh_required']=True
current['postclosure_batch_audit']=pin('campaign-code/batch424-427-review/root-preliminary-adjudication-v1.json')
current['postclosure_effort_reconciliation']=pin('campaign-code/batch424-427-review/root-effort-reconciliation-v1.json')
p.write_text(json.dumps(current,sort_keys=True,separators=(',',':'))+'\n')
