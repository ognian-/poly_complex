"""Freeze this bounded advisory against final primary inputs; no promotions."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json
R=Path(__file__).resolve().parents[4]
O=Path(__file__).resolve().parent
P=R/'campaign-code/theory371/integral-history'
def read(p):return json.loads(Path(p).read_text())
def pin(p):
    p=Path(p);b=p.read_bytes()
    try:name=str(p.relative_to(R))
    except ValueError:name=str(p)
    return dict(path=name,bytes=len(b),sha256=sha256(b).hexdigest())
def write(p,x):Path(p).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def check_pin(a):
    p=R/a['path'];b=p.read_bytes()
    assert a==dict(path=a['path'],bytes=len(b),sha256=sha256(b).hexdigest()),a

baseline=read(R/'theory371-baseline.json')
for name in ['atlas','grammar']:check_pin(baseline[name])
primary=read(P/'finaladvisory-v1.json')
assert primary['baseline']==baseline['repository_commit']
for a in primary['artifacts']:check_pin(a)
assert len(primary['artifacts'])==295
assert primary['current_candidate_packet']['path'].endswith('/candidates-qualified-v2.json')
check_pin(primary['current_candidate_packet'])
sourcepins=[r['source_pin']for r in read(P/'source-readings-v1.json')['readings']]
for a in sourcepins:check_pin(a)
assert len(sourcepins)==8
ast=read(P/'budgeted-signed-AST-receipt-v2.json')
assert len(ast['hostiles'])==17 and len(read(P/'budgeted-signed-AST-receipt-v1.json')['hostiles'])==14
assert ast['training_ESS']==0 and ast['prototype_family_ESS']==1 and ast['RL_readiness']is False
assert ast['Source_native_port']is False
refs=read(O/'prior-reference-integrity-v1.json')
assert refs['verified_distinct_prior_pointers']==536 and refs['existing_canonical_hashes_verified']==472
exact=read(O/'exact-review-v1.json')
assert exact['status']=='PASS' and exact['coverage']['bindings']==536

# Exact unchanged conditioned hard clients. No arbitrary building/prismatic promotion.
blind=read(R/'campaign-code/theory371/blind/client-gates-v1.json')
ASTs={(c['client_id'],r['obligation_id']):r['ast']for c in blind['clients']for r in c['normalized_residuals']}
halo=read(P/'conditioned-halo-v1.json')
for r in halo['rows']:
    assert r['hard_AST']==ASTs[r['client'],r['obligation_id']] and r['status']=='open' and r['deep_trigger']is False
assert len(halo['rows'])==8 and halo['native_gate_discharges']==0

reasons={
't371-complete-zero-star-native-Work2-global-radius':(
    'Independent signed native incidence yields S rank80, D rank240, period rank84 and [D|K] rank244; complete real zero-star decomposition and matching 27-cell dual lower bound/nearest-integer upper bound are valid.',
    'Admissible g has integer periods, not integer coefficients; all nonzero80star phases and original polynomial/forcing/higher adapters remain pending.'),
't371-native-Work2-retained-nearest-integer-ties':(
    'Borel right-tie nearest-integer section is Z-equivariant; connectedness excludes a continuous equivariant section, and the half-tie equation excludes simultaneous oddness and equivariance.',
    'Choice affects the selected integer producer while leaving radius unchanged; no universal splitting theorem is inferred.'),
't371-global-real-cubic-inverse-actual-EML-DAG':(
    'Actual S+1 arithmetic macros retain positive/nonzero guards; z>0 globally and exact reciprocal-cubic algebra gives h+h^3=x. Independent topology/cost walk confirms3411nodes/3409reachableS.',
    'Real global domain only; no fullDAG formal interpreter, ordinary-precision numerical stability, native operation port, or metric/state/heat identification.'),
't371-global-real-cubic-inverse-limited-Lean-kernel':(
    'Primary new real formula kernel compiled, and fresh reviewer monotonicity/uniqueness/positive-denominator kernel compiled; both axioms audits exclude sorryAx.',
    'Formal authority is confined to displayed kernels; wholeDAG semantics/resources, derivative/isotopy/localization and native adapter remain outside it.'),
't371-native-free-graph-UT5-depth-four-observer':(
    'Independent connected80edge tree and four wrap loops bind to free rank244; all22word/prefix matrices reconstruct I+E15, with actual torus relator mapping to I+E13.',
    'Representation is of the one-skeleton free group and fails torus2cell descent; not a faithful original-history decoder, higherπ3/PBW/normaltrace/building map.'),
't371-persistent-recorder-whole-partial-domain-inverse':(
    'Literal pinned OAI376 table and independent inverse paragraph match all174 independently enumerated local rules; target displacement and full written symbol recover arbitrary admitted tape preimages.',
    'Every literal pointer/control/fullsymbol guard is retained; unsafe left pointer scan gives a two-preimage collision. Initialized geometry, force and detector remain separate.'),
't371-global-EML-volume-compensated-cubic-map-and-Hamiltonian-flow':(
    'Independent4250node/4246S endpoint count, Jacobian determinant1, Hamiltonian partial derivatives with denominator1+3t y^2, global inverse family, whole-box cutoff/ODE argument and genuineCcinf heat mismatch−3/32 are valid.',
    'Finite analytic endpoint is distinct from smooth isotopy and compact cutoff; no globalanalytic compact word, effective derivative program, native chain/force/observer/Floer adapter or normalizedprior identification.'),
't371-budgeted-signed-M7-typed-AST-environment':(
    'Actual operators0/37/101 are independently orthogonal; exact output agrees, dense costs2303multiplications/1911additions agree, and all17current hostiles plus a fresh257bit ingress hostile reject before operator evaluation.',
    'v1 retains14historical AST hostiles; v2 adds3matrix hostiles. Executable input is a7x7real rational subclass, with bitcomplexity/I-O/parsing/memory outside the dense budget. Standalone/noport; ESSprototype1/training0; readinessfalse; holdouts and equal-budget ranking gains unscored.'),
't371-new-integral-source-guard-controls':(
    'Independent determinantal divisors give Smith1,1,14, signsyzygy0/wrongorder28; valuation/minor controls give(4,6)/(3,8); exactnative threshold reproduces42bad star periods; integer-valued(1,0)has no integral preimage in2Zx7Z.',
    'Finite exact controls do not supply a general integral resolution, actual A_inf/Witt filtered tower, source rounding theorem for additive periods, or lifting-volume bound.'),
}
verdicts=[];candidates=read(P/'candidates-qualified-v2.json')['records']
for c in candidates:
    pending=c['status']=='proposed-pending-question'
    if pending:
        reason='PASS as a preserved pending commitment: the named actual producer/comparison is not supplied and the original broader completion test remains open.'
        qualification=c['result']
    else:reason,qualification=reasons[c['id']]
    verdicts.append(dict(candidate_id=c['id'],verdict='PASS',disposition='KEEP-PENDING'if pending else 'SCOPED-MATHEMATICS-CONSISTENT',
        reason=reason,qualification=qualification,guards=c['receiver_guards'],remaining_operand=c['next_actual_test'],
        parents=c['parents'],full_parent_closed=False,root_adjudication_required=True,automatic_promotions=0))
assert len(verdicts)==15 and len(reasons)==9

lean=dict(schema='Theory371FreshIntegralHistorySelectiveLeanReview-v1',status='PASS',
    primary_command='./lean-env.sh lake env lean ../campaign-code/theory371/integral-history/CubicInverseKernelV1.lean',
    primary_exit_code=0,primary_code=pin(P/'CubicInverseKernelV1.lean'),
    primary_output=pin(O/'primary-cubic-lean-review-output-v1.txt'),
    fresh_command='./lean-env.sh lake env lean ../campaign-code/theory371/review/integral-history/CubicUniquenessKernelV1.lean',
    fresh_exit_code=0,fresh_code=pin(O/'CubicUniquenessKernelV1.lean'),
    fresh_output=pin(O/'cubic-uniqueness-lean-output-v1.txt'),
    fresh_theorems=['dividedDifference_pos','cubic_strictMono','cubic_unique','isotopy_denominator_pos'],
    axioms=['propext','Classical.choice','Quot.sound'],sorryAx=False,
    full_DAG_interpreter=False,isotopy_or_localization_formalized=False,automatic_promotions=0)
write(O/'selective-Lean-review-v1.json',lean)

inputs=[pin(R/p)for p in ['AGENTS.md','research-continuity-protocol.md','benchmark-halo-protocol.md',
    'corpus-observatory.md','atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
    'theory371-baseline.json','campaign-code/theory371/root/operative-inventory-v1.json',
    'campaign-code/theory371/root/assignment-integral-history-v1.json',
    'campaign-code/theory371/root/source-actions-integral-history-v1.json',
    'campaign-code/theory371/root/scoped-qualification-v1.md',
    'campaign-code/theory371/blind/client-gates-v1.json',
    'campaign-code/theory371/integral-history/finaladvisory-v1.json']]
inputs+=primary['artifacts']+sourcepins+[baseline['atlas'],baseline['grammar']]
inputs={a['path']:a for a in inputs}
for a in inputs.values():check_pin(a)
extra=dict(candidate_id='t371-weighted-chain-product-versus-geometric-mean-hostile',verdict='PASS',
    disposition='SEPARATE-ROOT-SELECTED-WRITTEN-SOURCE-GUARD-CONTROL',
    reason='Literal geometric-mean source checked; boundary masses divided by μ(i)=e^i give unbounded e^(i−1)(1−e²) for ordinary products and constant e^(−1/2)−e^(1/2) for geometric means.',
    guards=['Real weighted chains and boundary[i+1]−[i] orientation.','Sourceboundedgeometry/localratios and geometric-mean tuple weights retained.',
        'No native integral cochain, canonical prior, original Jacobian metric law or normal-state adapter supplied.'],
    full_parent_closed=False,root_adjudication_required=True,automatic_promotions=0)
review=dict(schema='Theory371FreshBoundedIntegralHistorySkepticalReview-v1',status='PASS-ADVISORY-ROOT-ADJUDICATION-REQUIRED',
    role='fresh bounded skeptical integral/history/EML/Work2/source-guard/ATS reviewer',
    baseline_commit=baseline['repository_commit'],atlas=baseline['atlas'],grammar=baseline['grammar'],
    primary_final_advisory=pin(P/'finaladvisory-v1.json'),primary_artifact_pins_verified=295,source_pins_verified=8,
    current_candidate_packet=primary['current_candidate_packet'],candidate_verdicts=verdicts,additional_root_selected_verdicts=[extra],
    blocking_failures=[],required_fixes=[],automatic_promotions=0,
    exact_receipt=pin(O/'exact-review-v1.json'),proof_receipt=pin(O/'proof-review-v1.md'),
    prior_reference_receipt=pin(O/'prior-reference-integrity-v1.json'),selective_Lean_receipt=pin(O/'selective-Lean-review-v1.json'),
    complete_literal_coverage=dict(bindings=536,facets=189,parents=30,source_actions=22,
        guards_remaining_operand_prior_receiver_conserved=True,prior_pointers_verified=536,
        existing_pointer_hashes_verified=472,new_current_scope_pointer_hashes=64,
        original_target_probes_executed=0,source_actions_original_target_executed=0,
        independent_construction_per_binding=False,local_example_closes_parent=False),
    authority='Advisory independent written reconstruction plus exact new computations; limited selective new Lean kernels explicit; no native target/atlas promotion.',
    freshness=dict(old_mathematical_campaign_replays=0,author_whole_checker_reexecutions=0,
        newly_changed_AST_callable_exercised=True,primary_new_Lean_kernel_compiled=True,new_Lean_kernel_added=True,
        prior_reference_audit='Current required literal reference binding, not old mathematical replay.'),
    original_parents_closed=0,Source_services=0,native_ports=0,Git_operations=0,source_mirror_mutations=0,
    unchanged_hard_clients=dict(discrete_lie=4,condensed_perfectoid=4,native_gate_discharges=0,ASTs_unchanged=True),
    all_four_standing_clients_remain_unchanged=True,unaffected_clients_not_replayed=True,
    ATS=dict(training_ESS=0,prototype_family_ESS=1,learned_ranking=False,return_conditioning=False,RL_readiness=False,
        temporal_holdout='unscored',whole_lineage_holdout='unscored',equal_budget_gain='not claimed',automatic_promotions=0),
    input_pins=list(inputs.values()),observed_utc=datetime.now(timezone.utc).isoformat())
write(O/'advisory-v1.json',review)
artifacts=[pin(O/n)for n in ['independent_checks_v1.py','exact-review-v1.json','check_prior_refs_v1.py',
    'prior-reference-integrity-v1.json','proof-review-v1.md','CubicUniquenessKernelV1.lean',
    'cubic-uniqueness-lean-output-v1.txt','primary-cubic-lean-review-output-v1.txt','selective-Lean-review-v1.json',
    'advisory-v1.json','seal_review_v1.py']]
write(O/'seal-v1.json',dict(schema='Theory371FreshIntegralHistoryReviewSeal-v1',status='SEALED-PASS-ADVISORY',
    artifacts=artifacts,input_pins=list(inputs.values()),automatic_promotions=0,
    root_is_only_authoritative_integrator=True,observed_utc=datetime.now(timezone.utc).isoformat()))
print(json.dumps(dict(status=review['status'],scoped_candidates=9,pending_candidates=6,additional_written_controls=1,
    bindings=536,source_actions=22,seal=pin(O/'seal-v1.json'))))
