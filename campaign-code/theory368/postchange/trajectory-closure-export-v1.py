"""Append actual receipt references; stdlib only, no source/query/checker replay.

Root may append later actual receipts with a new explicit spec/tag and the last
manifest. Existing records/receipts are immutable. Output is reference evidence,
never training data, mathematical AST execution, publication or adjudication.
"""
import argparse
import collections
import gzip
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / 'campaign-code/theory368/postchange'
VERIFIED = {}


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'),
                      ensure_ascii=False, allow_nan=False).encode()


def digest(value): return hashlib.sha256(canonical(value)).hexdigest()
def raw(path): return (ROOT / path).read_bytes()
def load(path): return json.loads(raw(path))


def pin(path, encoded=None):
    encoded = raw(path) if encoded is None else encoded
    return dict(path=str(path), bytes=len(encoded),
                sha256=hashlib.sha256(encoded).hexdigest())


def verify(ref):
    actual = pin(ref['path'])
    assert actual['sha256'] == ref['sha256'], ('Changed input', ref['path'])
    assert 'bytes' not in ref or actual['bytes'] == ref['bytes']
    VERIFIED[ref['path']] = actual
    return actual


def pointer(value, address):
    if not address: return value
    for part in address.lstrip('/').split('/'):
        part = part.replace('~1', '/').replace('~0', '~')
        value = value[int(part)] if isinstance(value, list) else value[part]
    return value


def reference(ref, address, value):
    return dict(artifact=ref, json_pointer=address,
                canonical_record_sha256=digest(value), full_record_preserved=True)


def event_gate(kind, value):
    assert value.get('automatic_promotions') == 0
    if kind == 'actual-Source293':
        assert value['schema'] == 'Theory368CompactProspectivePortfolio-v1:ExecutionReceipt'
        assert value['status'] == 'PASS'
        assert value['request_count'] == value['expected_request_count'] == 293
        assert value['all_actual_owners_closed'] is True
        assert value['all_frozen_requests_executed_with_complete_branch_capture'] is True
        assert value['native_checker_calls'] == value['native_constructor_calls'] == 0
        assert value['uncaptured_branches'] == 0 and not value['pending_request_ids']
        assert value['actual_backend'] == 'theory368_batch_planned_live_search'
    elif kind == 'actual-data-plan':
        assert value['status'] == 'PASS-root-sealed-late-question-data-only-plan'
        assert value['authoritative_publication'] is False and value['global_writes'] == 0
        assert value['planned_outputs'] == len(value['planned_output_pins']) == 92
        assert value['contexts'] == 1035 and value['explicit_apply_still_required'] is True
        assert value['new_native_ports'] == 0
    elif kind == 'failed-data-plan':
        assert value['schema'] == 'Theory368ActualPublicationPlanFailure-v1'
        assert value['status'] == 'FAIL-before-global-installation'
        assert value['adjudicated_by'] == 'root' and value['global_writes'] == 0
        assert value['actual_global_publication'] is False
    elif kind == 'identifier-case-qualification':
        assert value['schema'] == 'Theory368SupplementIdentifierCaseQualification-v1'
        assert value['status'] == 'PASS-PURE-VALIDATOR-QUALIFICATION'
        assert value['hostile_all_rejected'] is True
        assert value['actual_validation_result']['questions'] == 4
        assert value['actual_validation_result']['scoped_local_results'] == 4
    elif kind == 'root-engineering-admission':
        assert value['schema'] == 'Theory368RootCaseSensitiveIdentifierRepairAdmission-v1'
        assert value['adjudicated_by'] == 'root'
        assert value['root_exact_diff_checked'] is True
        assert value['root_mathematical_descriptors_unchanged'] is True
    elif kind == 'actual-closed-owner-inventory':
        assert value['schema'] == 'Theory368RootClosedSourceOwners-v1'
        assert value['attested_by'] == 'root' and value['active_source_owner_count'] == 0
        assert value['all_expected_owners_closed'] is True
        assert set(value['expected_source_owner_ids']) == set(value['closed_source_owner_ids'])
    elif kind == 'actual-publication':
        assert value['status'] == 'PASS' and value['adjudicated_by'] == 'root'
        assert value['actual_append_only_publication_completed'] is True
    elif kind == 'actual-publication-physical-verification':
        assert value['schema'] == 'Theory368RootActualPublicationPhysicalVerification-v1'
        assert value['status'] == 'PASS' and value['adjudicated_by'] == 'root'
        assert value['physical_published_output_pins_checked'] == 92
        verify(value['actual_publication'])
    elif kind == 'actual-closed-current-operator':
        assert value['schema'] == 'Theory368ActualInstalledClosedOperator-v2'
        assert value['status'] == 'PASS' and value['actual_instance_closed'] is True
        assert value['all_actual_owners_closed'] is True
    elif kind in {'actual-metadata373-watch', 'actual-late19-watch'}:
        schema, count = (('Theory368ActualPostpublicationMetadataReceipt-v1', 373)
                         if kind == 'actual-metadata373-watch' else
                         ('Theory368ActualLateMetadataAnnexReceipt-v1', 19))
        assert value['schema'] == schema and value['status'] == 'PASS'
        assert value['total_request_count'] == value['completed_requests'] == count
        assert value['initial_complete_index_digest'] == value['final_complete_index_digest']
        assert value['all_referenced_context_pins_reverified'] is True
    elif kind == 'actual-root-campaign-closure':
        assert value['status'] == 'PASS' and value['adjudicated_by'] == 'root'
        assert value['actual_campaign_closure_completed'] is True
    else:
        raise ValueError('Unsupported actual receipt kind: ' + kind)


def append(spec_path, tag):
    assert re.fullmatch('[A-Za-z0-9][A-Za-z0-9-]*', tag)
    spec = load(spec_path)
    assert spec['schema'] == 'Theory368ActualReceiptTrajectoryAppendSpec-v1'
    assert spec['automatic_promotions'] == 0
    prior = load(spec['previous_manifest']['path']); verify(spec['previous_manifest'])
    assert prior['effective_training_sample_size'] == 0
    datasets = spec['predecessor_datasets']
    old_records = []
    for ref in datasets:
        verify(ref)
        old_records.extend(json.loads(gzip.decompress(raw(ref['path'])))['records'])
    assert len(old_records) == prior['logical_append_union_records']
    old_ids = {r['trajectory_id'] for r in old_records}
    assert len(old_ids) == len(old_records)
    frozen_commit = old_records[0]['frozen_commit']
    versions = old_records[0]['version_pins']
    required = load('campaign-code/theory368/postchange/trajectory-supplement-schema-v1.json')['required_fields']
    records = []
    corpus = collections.defaultdict(lambda: dict(requests=0, mechanism_refs=0, paper_refs=0,
                                                 mechanism_ids=set(), paper_ids=set()))
    request_kinds = collections.Counter()
    historical = dict(source_requests=0, source_completion_receipts=0, data_plans=0,
                      failed_plans=0, engineering_hostiles=0, current_publications=0,
                      current_operators=0, metadata_watches=0, campaign_closures=0)
    family = 'theory368-dependent-source-publication-companion-closure'

    def record(kind, ref, value, state, terminal='useful-partial', authority='actual-receipt-reference', extra=None):
        action = dict(tag='frozen-actual-receipt-reference', reference=ref,
                      not_executable_mathematical_AST=True)
        item = dict(schema='AtlasTrajectoryActualReceiptReference-v1',
            trajectory_id='t368-actual-ref-' + digest([kind, ref])[:24], campaign=368,
            record_kind=kind, origin_class='conditioned-actual-operational-evidence',
            frozen_commit=frozen_commit, version_pins=dict(
                inherited_baseline=versions, actual_receipt=ref['artifact'],
                actual_executed_environment=state.get('actual_executed_environment'),
                receipt_configuration=value.get('configuration',value.get('runtime_configuration')),
                planned_target_not_active_environment=(kind=='actual-data-plan')),
            initial_state=state, initial_state_sha256=digest(state),
            construction_AST=action, actions=[action],
            dependency_partial_order=dict(nodes=['frozen-inputs','actual-receipt','reference'],
                edges=[['frozen-inputs','actual-receipt'],['actual-receipt','reference']]),
            retained_guards=state.get('guards', []), residual_AST=dict(
                tag='receiver-mathematics-native-adapters-and-broader-parent-tests-remain-separate',
                full_parent_closed=False), terminal_class=terminal,
            authority_before='frozen-provenance', authority_after=authority,
            provenance=dict(reference=ref, append_spec=pin(spec_path),
                actual_retrieval_not_mathematical_conclusion=True, exporter_replayed_source=False),
            mathematical_family=family, companion_not_independent_example=True,
            checker_requests=[], checker_results=[], training_example_eligible=False,
            training_features_emitted=False, training_labels_emitted=False, automatic_promotions=0,
            manual_decision='Root receipt/admission retained; exporter does not adjudicate mathematics.',
            blindness='Conditioned evidence and later feedback; never relabeled blind or first origin.',
            model=None, model_calls=0, native_constructor_calls=0, Source_instances=0,
            source_theorem_imported=False, benchmark_closed=False,
            actual_current_publication_episode=(kind=='actual-publication'),
            actual_current_operator_episode=(kind=='actual-closed-current-operator'),
            actual_current_watch_episode=(kind in {'actual-metadata373-watch','actual-late19-watch'}),
            actual_campaign_closure_episode=(kind=='actual-root-campaign-closure'))
        if extra: item.update(extra)
        assert all(k in item for k in required)
        records.append(item)

    for event in spec['events']:
        ref = verify(event['receipt']); value = load(ref['path']); kind = event['kind']
        event_gate(kind, value)
        state = dict(source_target_interfaces='Actual frozen receipt to provenance-only trajectory reference',
            actual_receipt_schema=value.get('schema'), actual_receipt_status=value.get('status'),
            guards=['automatic_promotions=0','retrieval/engineering evidence does not prove receiver mathematics',
                    'receipts from a dependent run remain companion evidence; training ESS0'])
        terminal = 'invalid' if kind == 'failed-data-plan' else 'useful-partial'
        record(kind, reference(ref, '', value), value, state, terminal)
        if kind == 'actual-Source293':
            historical['source_completion_receipts'] += 1
            for key in ['freeze','portfolio','runtime_configuration','runtime_review']: verify(value[key])
            freeze = load(value['freeze']['path']); verify(freeze['ready'])
            portfolio = load(value['portfolio']['path'])
            assert [r['request_id'] for r in portfolio['requests']] == [r['request_id'] for r in value['requests']]
            assert len({r['request_id'] for r in value['requests']}) == 293
            for i, (expected, request) in enumerate(zip(portfolio['requests'], value['requests'])):
                assert request['frozen_proposal_sha256'] == digest(expected)
                raw_ref = verify(request['raw']); query_ref = verify(request['query_receipt'])
                query_receipt = load(query_ref['path'])
                capture = json.loads(gzip.decompress(raw(raw_ref['path'])))
                assert capture['frozen_proposal'] == expected and capture['full_context'] == expected['full_context']
                assert capture['status'] == query_receipt['status'] == 'PASS'
                assert capture['actual_public_source_call'] is True and capture['source_query_branch_captured'] is True
                assert capture['native_checker_calls'] == capture['automatic_promotions'] == 0
                assert query_receipt['raw'] == raw_ref and query_receipt['frozen_proposal_sha256'] == digest(expected)
                actual_query = capture['actual_query']
                assert actual_query['question'] == expected['query'] and actual_query['automatic_promotions'] == 0
                historical['source_requests'] += 1; request_kinds[request['kind']] += 1
                source_state = dict(source_target_interfaces=dict(
                    source='Source.query literal frozen query with cap4/native budget0',
                    target='captured full advisory retrieval portfolio'),
                    query=expected['query'], request_id=request['request_id'], kind=request['kind'],
                    parents=request['parents'], frozen_proposal=expected,
                    actual_executed_environment=dict(configuration=value['runtime_configuration'],
                        runtime_review=value['runtime_review'], freeze=value['freeze'],
                        atlas_context='theory367 prepublication; planned368 is not the executed environment'),
                    guards=['full original receiver context remains referenced',
                        'native checker budget0','actual retrieval is not theorem verification',
                        'no receiver input inferred; broad parents pending'])
                record('actual-Source-request-reference',reference(ref, '/requests/'+str(i), request),
                    request,source_state,extra=dict(
                        historical_actual_public_source_call=True,historical_actual_source_owner_closed=True,
                        raw_capture=raw_ref,query_receipt=query_ref,actual_Source293_completion_reference=ref,
                        actual_source_query_reference=reference(raw_ref,'/actual_query',actual_query)))
                for library in actual_query.get('literature_candidates',{}).get('libraries',[]):
                    name=library['library']; stats=corpus[name]; stats['requests']+=1
                    mechanisms=library.get('mechanisms',{}).get('matches',[])
                    papers=library.get('paper_leads',{}).get('matches',[])
                    stats['mechanism_refs']+=len(mechanisms);stats['paper_refs']+=len(papers)
                    stats['mechanism_ids'].update(m['mechanism_id'] for m in mechanisms)
                    stats['paper_ids'].update(p['paper_id'] for p in papers)
        elif kind == 'identifier-case-qualification':
            for i, control in enumerate(value['hostile_controls']):
                assert control['status'] == 'REJECTED'
                historical['engineering_hostiles'] += 1
                record('actual-identifier-engineering-hostile-reference',reference(ref,'/hostile_controls/'+str(i),control),
                    control,dict(source_target_interfaces='Rebound pure engineering validator control',
                        guards=['synthetic copied descriptor/review; actual pinned validator',
                                'not a mathematical hostile or learned-policy abstention trial'],
                        control=control),terminal='invalid',authority='recorded-engineering-rejection')
        elif kind == 'actual-data-plan': historical['data_plans'] += 1
        elif kind == 'failed-data-plan': historical['failed_plans'] += 1
        elif kind == 'actual-publication': historical['current_publications'] += 1
        elif kind == 'actual-closed-current-operator': historical['current_operators'] += 1
        elif kind in {'actual-metadata373-watch','actual-late19-watch'}: historical['metadata_watches'] += 1
        elif kind == 'actual-root-campaign-closure': historical['campaign_closures'] += 1
    ids={r['trajectory_id'] for r in records}
    assert len(ids)==len(records) and not old_ids & ids, 'Duplicate/replayed receipt episode'
    assert all(r['initial_state_sha256']==digest(r['initial_state']) for r in records)
    prefix='trajectory-closure-'+tag+'-'

    def write(name, obj, compressed=False):
        path=OUT/(prefix+name)
        encoded=canonical(obj) if compressed else (json.dumps(obj,sort_keys=True,indent=2,ensure_ascii=False,allow_nan=False)+'\n').encode()
        if compressed: encoded=gzip.compress(encoded,mtime=0)
        with path.open('xb') as stream:stream.write(encoded)
        return pin(str(path.relative_to(ROOT)))

    schema=write('schema.json',dict(schema='AtlasTrajectoryActualReceiptReferenceSchema-v1',
        required_fields=required,training_example_eligible=dict(const=False),automatic_promotions=dict(const=0),
        reference_boundary='UTF8 exact record references; no executable mathematical ASTs.',
        unknown_not_negative=True,alpha_or_coherence_quotient_not_claimed=True))
    logical=len(old_records)+len(records)
    dataset=write('canonical.json.gz',dict(schema='Theory368ActualReceiptTrajectoryDelta-v1',
        schema_reference=schema,previous_manifest=spec['previous_manifest'],predecessor_datasets=datasets,
        predecessor_records=len(old_records),logical_append_union_records=logical,records=records,
        old_records_rewritten=0,effective_training_sample_size=0,automatic_promotions=0,
        append_spec=pin(spec_path),exporter=pin(str(Path(__file__).relative_to(ROOT)))),True)
    card=write('model-card.json',dict(schema='Theory368ActualReceiptReferenceModelCard-v1',
        dataset=dataset,raw_reference_records=len(records),canonical_reference_records=len(records),
        logical_append_union_reference_records=logical,reference_action_steps=len(records),native_action_steps=0,
        independent_statistical_families_claimed=0,effective_training_sample_size=0,
        companion_family=family,predecessor_families_preserved=True,
        holdouts=dict(temporal=dict(scored=False,trials=0,policy='Current later operational feedback is evaluation-only; no first-origin label.'),
            whole_lineage=dict(scored=False,trials=0,policy='Keep connected original families, shared sources/proofs and all run/fix/checker companions together.'),
            masked_route=dict(scored=False,trials=0)),
        hostile_abstention=dict(learned_policy_trials=0,new_mathematical_trials=0,
            referenced_actual_engineering_rejections=historical['engineering_hostiles']),
        equal_checker_budget=dict(new_symbolic_policy_trials=0,new_learned_trials=0,learned_gain_claimed=False),
        leakage_audit=dict(training_features_emitted=False,training_labels_emitted=False,
            excluded_features=['claim/work IDs','addresses','filenames','successor prose','benchmark verdicts'],
            unknown_not_negative=True,claim='Reference integrity only; no training/generalization certificate.'),
        actual_receipt_counts=historical,model=None,weights=None,model_calls=0,RL=False,
        return_conditioning=False,readiness_gate=False,readiness_reasons=['ESS0','No native mathematical action trajectories','No learned policy or equal-budget holdout gain'],
        automatic_promotions=0))
    corpus_rows=[]
    for name,stats in sorted(corpus.items()):
        corpus_rows.append(dict(library=name,requests=stats['requests'],
            captured_mechanism_references=stats['mechanism_refs'],unique_mechanism_ids=len(stats['mechanism_ids']),
            captured_paper_references=stats['paper_refs'],unique_paper_ids=len(stats['paper_ids'])))
    corpus_delta=write('corpus-delta.json',dict(schema='Theory368ActualSourceClosureCorpusDelta-v1',
        libraries=corpus_rows,actual_request_kind_counts=dict(request_kinds),
        source_requests=historical['source_requests'],new_exact_source_reads=0,new_source_verifications=0,
        new_receiver_adapters=0,automatic_promotions=0,corpus_mirror_mutated=False,
        authority='Counts of candidates in frozen actual Source captures; lexical hits are not new relations or source/receiver proofs.',
        lane='Fresh bounded review of newly closed Source capture coverage; no mirror rerun/download or source theorem promotion.'))
    evaluation=write('validation.json',dict(schema='Theory368ActualReceiptTrajectoryValidation-v1',
        status='PASS-reference-integrity-only',dataset=dataset,state_hashes_verified=len(records),
        unique_new_ids=len(ids),predecessor_records_preserved=len(old_records),source_raw_captures_verified=historical['source_requests'],
        actual_receipt_counts=historical,training_features_or_labels_emitted=False,
        effective_training_sample_size=0,model_calls=0,Source_instances=0,index_instances=0,
        native_checker_calls=0,native_constructor_calls=0,public_queries_replayed=0,
        mathematical_checkers_rerun=0,automatic_promotions=0))
    manifest=write('manifest.json',dict(schema='Theory368ActualReceiptTrajectoryManifest-v1',
        status='advisory-actual-receipt-reference-export-complete',dataset=dataset,schema_reference=schema,
        model_card=card,corpus_delta=corpus_delta,evaluation_receipt=evaluation,
        previous_manifest=spec['previous_manifest'],predecessor_datasets=datasets,
        reference_records=len(records),logical_append_union_records=logical,
        effective_training_sample_size=0,readiness_gate=False,root_review_required=True,
        actual_receipt_counts=historical,verified_inputs=list(VERIFIED.values()),
        append_spec=pin(spec_path),exporter=pin(str(Path(__file__).relative_to(ROOT))),
        global_writes=0,automatic_promotions=0,
        later_append_recipe='Use this manifest as previous_manifest; predecessor_datasets are its predecessor_datasets plus its dataset; list only NEW actual pinned receipts in a fresh spec/tag. Duplicate IDs refuse replay.'))
    return manifest


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--spec',required=True)
    parser.add_argument('--tag',required=True)
    args=parser.parse_args()
    print(json.dumps(append(args.spec,args.tag),sort_keys=True))
