"""Seal a bounded advisory review; no authoritative promotion."""
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import json

OUT = Path('campaign-code/theory371/review/analytic')
AN = Path('campaign-code/theory371/analytic')
def read(path): return json.loads(Path(path).read_text())
def pin(path):
    b=Path(path).read_bytes()
    return {'path':str(path),'bytes':len(b),'sha256':sha256(b).hexdigest()}
def write(path,obj): Path(path).write_text(json.dumps(obj,indent=2,sort_keys=True)+'\n')
baseline=read('theory371-baseline.json')
for name in ('atlas','grammar'):
    p=baseline[name]; actual=pin(p['path'])
    assert p==actual,(name,p,actual)
packet=read(AN/'advisory-v1.json')
for p in packet['artifacts']+[packet['assignment'],packet['blind_packet']]:
    assert p==pin(p['path'])
candidates=read(AN/'candidates-v1.json')['candidates']
comments=[
 'PASS: actual subordination supplies early-time PSD; strict reset is diagonally dominant. Extended Araki contraction has correct variance and fixed common reference for every declared finite-tracial normal ancilla.',
 'PASS: shifted Gram equality makes the shift well-defined in the singular case; equal complements admit a unitary extension. At most seven spectral atoms; completion choice retained.',
 'PASS: the inverse-angle density adjoint has the same six real moments, and L1 continuity extends the actual S-band identity. No global reset or source-native map is inferred.',
 'PASS: actual Psi lower bound at the literal energies gives q_d(4)<=1/(9d^4), with exact sum1393/5832. Coarse sufficient checkpoint only.',
 'PASS: all rational floors, cutoffs, derivative and rectangle bounds reconstruct exactly. Two separate tails and physical strip retained; selector terminates; huge finite words remain unmaterialized.',
 'PASS: all64 rational time/scale nodes and exact exp-expression weights are positive; floor7/4>1>1/2. No useful small-error or actual shared-DAG evaluation is inferred.',
 'PASS: sixth-order agreement and seventh-order disagreement of Haar and seventh roots is an exact completion-choice hostile at reset. Every strict-reset completion is not asserted nonunique.',
 'PASS: cyclic vectors agree through N, root return moments through2N+1, and first return loss is at2N+2. Full-vector loss atN+1 is not confused with visible-coordinate loss.',
 'PASS: tree edge count gives uniform second moment(d-1)/(8d), cyclic1/4, and defect(d+1)/(8d)>1/8. Nontracial/nonfaithful cyclic state retained.',
 'PASS: cancellation count gives intersection3^N-1 and roundtrip factor(3^N-1)/(2*3^N-1). Operator/L2 error>1/2 is confined to the specified uniform trace-adjoint pair.',
 'PASS as pending: practical outward shared-DAG evaluator and meaningful primitive cost/error remain required. The conservative count is not a practical implementation.',
 'PASS as pending: a combined observer still requires actual normal state/reference/core and initialized history maps. Enlarging matrices does not supply them.',
 'PASS as pending: finite-index pinching order is a promising input, but the normal dominated-state entropy lemma/conventions/support are not adjudicated here. No log7 ceiling admitted.',
 'PASS as pending: reset-limit hostile is already proved; two actual strict-reset unitary completions and a native degree7/history witness remain to be constructed.'
]
assert len(candidates)==len(comments)==14
verdicts=[]
for c,comment in zip(candidates,comments):
    verdicts.append({'candidate_id':c['candidate_id'],'verdict':'PASS',
      'disposition':'KEEP-PENDING' if c['pending'] else 'SCOPED-MATHEMATICS-CONSISTENT',
      'reason':comment,'proof_section':c['proof_section'],'guards_preserved':c['guards'],
      'remaining_operand':c['remaining_operand'],'parent_closed':False,
      'root_adjudication_required':True,'formally_verified':False,'automatic_promotions':0})
source_pins=[]
sources=read(AN/'source-readings-v1.json')
for f in sources['primary_foundations']:
    source_pins.append(f['pdf'])
    if 'root_foundation' in f:source_pins.append(f['root_foundation'])
source_pins += [pin('campaign-code/theory370/analytic/receiver-proofs-v1.md'),
  pin('campaign-code/theory370/analytic/sources/petz1985-page4-literal.png'),
  pin('campaign-code/theory370/analytic/sources/petz1985-page5-literal.png')]
source_pins += [r['file'] for r in sources['rows'] if '2609.30014' in r['file']['path']][:1]
inputs=[pin(p) for p in ['AGENTS.md','research-continuity-protocol.md','benchmark-halo-protocol.md',
 'corpus-observatory.md','mechanism-discovery-protocol.md','atlas-trajectory-synthesis-protocol.md',
 'theory371-baseline.json','campaign-code/theory371/root/operative-inventory-v1.json',
 'campaign-code/theory371/root/assignment-analytic-v1.json','campaign-code/theory371/root/source-actions-analytic-v1.json',
 'campaign-code/theory371/analytic/advisory-v1.json']]
inputs += packet['artifacts']+[packet['blind_packet']]+source_pins
inputs={p['path']:p for p in inputs}
for p in inputs.values():assert p==pin(p['path'])
review={'schema':'Theory371FreshBoundedAnalyticSkepticalReview-v1',
 'status':'PASS-ADVISORY-ROOT-ADJUDICATION-REQUIRED','review_role':'fresh skeptical independent reconstruction',
 'baseline_commit':baseline['repository_commit'],'atlas':baseline['atlas'],'grammar':baseline['grammar'],
 'input_pins':list(inputs.values()),'candidate_verdicts':verdicts,'blocking_failures':[],
 'required_fixes':[],'automatic_promotions':0,'Source_services':0,'native_target_executions':0,
 'Git_operations':0,'author_checker_reexecutions':0,'historical_campaign_replays':0,
 'primary_web_reads':[{'source':'Araki1977','url':'https://ems.press/content/serial-article-files/41913?nt=1',
   'read_scope':'printed180-181, normal positive-functionals joint convexity and lower semicontinuity; restricted-subalgebra limitation retained'},
  {'source':'Petz1985','url':'https://math.bme.hu/~petz/pdf/26quasi.pdf',
   'read_scope':'literal local image pages790-791 and inherited pinned regularization foundation; unit-preserving2positive direction checked'}],
 'exact_receipt':pin(OUT/'exact-review-v1.json'),'proof_receipt':pin(OUT/'proof-review-v1.md'),
 'complete_literal_coverage':{'bindings':502,'facets':158,'parents':17,'source_actions':12,
   'guard_remaining_operand_prior_receiver_conserved':True,'local_example_closes_parent':False,
   'original_target_probes_executed':0,'record_consistency_is_not_native_mathematical_execution':True},
 'bounded_conclusions':['All ten scoped candidates independently reconstructed with stated guards.',
   'All four successor questions remain pending; root must register complete commitment handoff.',
   'No all-A finite-band reset; no scalar contraction on the free fixed fibre.',
   'No universal finite-observer obstruction; only the declared uniform word-ball pair fails recovery.',
   'No practical atom-DAG or normal log7 ceiling claimed.'],
 'independent_new_controls':['rational LDL rather than all principal minors',
   'singular rank2 seven-vector Toeplitz rotation Gram control',
   'direct step-tuple enumeration rather than merged-vector recurrence',
   'N4 free-word ball and first-generator intersection80'],
 'unchanged_clients':['classical-hodge','discrete-lie','categorical-kahler','condensed-perfectoid'],
 'benchmark_native_success':False,'unaffected_clients_not_replayed':True,
 'authority':'Advisory independent written reconstruction plus bounded exact computations; imported analytic foundations explicit; no Lean or native target authority.',
 'reopening_conditions':['changed metric/marks/clock or ancillary trace/state category',
   'actual normal state/E/core/chain/history producer',
   'different weighted or bimodule observer addressing trace/roundtrip defects',
   'source-verified dominated-normal-state entropy lemma for pendinglog7',
   'outward shared-DAG evaluation with a useful finite resource/error budget',
   'two strict-reset completion choices on declared degree7 input'],
 'observed_utc':datetime.now(timezone.utc).isoformat()}
write(OUT/'advisory-v1.json',review)
artifacts=[pin(OUT/name) for name in ['independent_checks_v1.py','exact-review-v1.json','proof-review-v1.md','advisory-v1.json','seal_review_v1.py']]
write(OUT/'seal-v1.json',{'schema':'Theory371FreshAnalyticReviewSeal-v1','status':'SEALED-PASS-ADVISORY',
 'artifacts':artifacts,'input_pins':list(inputs.values()),'automatic_promotions':0,
 'root_is_only_authoritative_integrator':True,'observed_utc':datetime.now(timezone.utc).isoformat()})
print(json.dumps({'status':review['status'],'candidate_count':len(verdicts),
 'mathematical_candidates':10,'pending_candidates':4,'seal':pin(OUT/'seal-v1.json')}))
