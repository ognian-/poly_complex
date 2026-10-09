"""Seal observed feedback without replaying any frozen interface request."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
import json
import subprocess

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
FREEZE_SHA='791d4f60ba105a0708f2df1349e0acdb0ee8ff5b0dcfbd63c7773f5a84c751d4'
def ref(path):
    path=Path(path)
    if not path.is_absolute():path=ROOT/path
    raw=path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)),sha256=sha256(raw).hexdigest(),bytes=len(raw))
def write(name,data):
    path=OUT/name
    assert not path.exists(), 'append-only packet already exists: '+name
    path.write_text(json.dumps(data,sort_keys=True,indent=2)+'\n')
    return ref(path)

assert ref(OUT/'query-freeze.json')['sha256']==FREEZE_SHA
freeze=json.loads((OUT/'query-freeze.json').read_text())
index=json.loads((OUT/'execution-index.json').read_text())
assert index['query_freeze_sha256']==FREEZE_SHA
assert index['normal_initialization'] is True and index['verifier_bypassed'] is False
assert index['portfolio_queries']==6 and index['native_checker_calls']==0
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()==freeze['repository_commit']
for pin in list(freeze['baseline_operational_pins'].values())+freeze['implementation_and_policy_pins']:
    assert ref(pin['path'])['sha256']==pin['sha256'],pin['path']
observations=[]
for q,execution in zip(freeze['queries'],index['records']):
    assert q['id']==execution['id'] and q['argv']==execution['argv']
    assert ref(q['given_path'])['sha256']==q['given_pin']['sha256']
    assert execution['exit_code']==0
    for key in ('stdout','stderr'):
        assert ref(execution[key]['path'])['sha256']==execution[key]['sha256']
    assert execution['stderr']['bytes']==0
    envelope=json.loads((ROOT/execution['stdout']['path']).read_text())
    result=envelope['result']
    assert envelope['backend']=='theory361_live_search_current'
    assert envelope['atlas_mutated'] is False and envelope['automatic_promotions']==0
    assert envelope['configuration']['sha256']==freeze['baseline_operational_pins']['search_configuration']['sha256']
    assert result['checker_calls']==0 and result['automatic_promotions']==0 and result['truncated'] is False
    assert len(result['matched_interfaces'])==1
    for request in result['requests']:
        assert request['payload_guards_checked'] is False
        assert request['requires_independent_goal_and_explicit_execution'] is True
        assert request['translation']['checker_calls']==0
        assert request['translation']['payloads_inferred_from_prose']==0
        assert request['translation']['status']=='bound'
    wrong_sort=q['id'].startswith(('orth01','orth04','orth06'))
    assert (len(result['requests']),len(result['holes']))==((0,1) if wrong_sort else (1,0))
    bound='Missing exact raw input sort; no implicit cast or adapter was generated.' if wrong_sort else 'One exact raw-sort request is visible; payload guards remain unchecked and execution requires an independent goal.'
    if q['id'].startswith('orth03'):
        bound='The coefficient 2 hostile receives one sort-bound request with payload_guards_checked=false. This is guard deferral, not mathematical acceptance or an observed native rejection.'
    observations.append(dict(id=q['id'],question=q['question'],output_sort=q['output_sort'],given_pin=q['given_pin'],
        observed_feedback=dict(matched_interfaces=result['matched_interfaces'],requests=result['requests'],holes=result['holes'],registry_digest=result['registry_digest'],truncated=result['truncated'],checker_calls=0),
        guard_axes=q['guard_axes'],guard=q['guard'],falsifier=q['falsifier'],falsifier_observed=False,
        residual='The named receiver input remains absent.' if wrong_sort else 'Every receiver-local payload guard remains pending; no semantic or native realization certificate is issued.',
        bounded_conclusion=bound,reopening_condition=q['reopen'],evidence=execution['stdout'],
        entry_authority='advisory operational interface observation; no mathematical promotion'))
packet=write('advisory-packet.json',dict(schema='Theory362BlindOrthogonalAdvisoryPacket-v1',sealed_utc=datetime.now(timezone.utc).isoformat(),role='fresh blind orthogonal and historical guard sentinel',repository_commit=freeze['repository_commit'],query_freeze=ref(OUT/'query-freeze.json'),execution_index=ref(OUT/'execution-index.json'),guard_source_observation=ref(OUT/'guard-source-observation.json'),bounds=freeze['bounds'],automatic_promotions=0,observations=observations,
    synthesis=dict(executed_queries=6,successful_operator_responses=6,sort_bound_requests=3,exact_missing_input_holes=3,native_checker_calls=0,advisory_source_queries=0,implicit_casts_observed=0,falsifiers_observed=0,new_theorems=0,new_constructors=0,authority_changes=0,
        conclusion='The diverse historical portfolio preserves exact sort boundaries and explicit payload-guard deferral. No new mathematical route or guard failure is established under these six frozen interface requests.',
        hard_boundary='A planned goal listing accepted_statuses constructed/obstructed is not an achieved construction. Translation status bound and a supplied raw type are not semantic acceptance.',
        shared_residual='Receiver-local literal inputs or payload validation remain necessary; domain, coefficient, variance, orientation and functoriality data are never filled by lineage proximity.',
        historical_annotation='All responses preserve the existing T344Actual4DAbelChartBoundary caution. Its six-coordinate rotation still has no supplied action on the actual four-dimensional Abel chart; this pass neither replays nor repairs it.',
        reopening='A changed declaration, supplied exact missing input, reviewed typed adapter, changed receiver guard or explicit independent native audit can reopen the associated residual. The three missing-input receipts are bounded interface holes, not impossibility theorems.',
        standing_clients='The four standing-client sentinel is a separate fresh lane; this orthogonal packet manufactures no benchmark connections.'),
    blind_integrity=dict(future362_plan_read=False,complete362_scope_read=False,future362_candidate_packets_read=False,mirror_or_OpenAI_repository_read=False,primary_corpus_semantic_reads=0,literature_queries=0,source_or_corpus_advisory_queries=0,normal_backend_pin_verification=True,verifier_bypass=False,catalogue=False,native_constructor_replay=False),
    nonclaims=freeze['nonclaims']))
validation=write('validation.json',dict(schema='Theory362BlindOrthogonalValidation-v1',query_freeze_unchanged=True,baseline_operational_pins_unchanged=True,normal_cli_initialization=True,verifier_bypassed=False,all_six_argv_match_freeze=True,all_six_exit_codes_zero=True,all_stdout_and_stderr_digests_verified=True,all_stderr_empty=True,all_six_outputs_untruncated=True,wrong_sort_requests=0,all_bound_requests_payload_guards_unchecked=True,all_bound_requests_require_independent_goal_and_explicit_execution=True,native_checker_calls=0,automatic_promotions=0,atlas_mutated=False,packet=packet))
manifest=write('manifest.json',dict(schema='Theory362BlindOrthogonalSealManifest-v1',sealed_utc=datetime.now(timezone.utc).isoformat(),repository_commit=freeze['repository_commit'],automatic_promotions=0,entry_authority='advisory packet only',query_freeze=ref(OUT/'query-freeze.json'),advisory_packet=packet,validation=validation,artifacts=[ref(p) for p in sorted(OUT.iterdir()) if p.is_file()],sealed=True))
print(json.dumps(manifest,sort_keys=True,indent=2))
