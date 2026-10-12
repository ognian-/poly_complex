"""Independent Theory386 publication audit; no receiver computation is replayed.

Run only after immutable publication and current aliases have been installed.
The reviewer separately reads statements, qualifications and source mappings.
"""
from pathlib import Path
import hashlib
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
D = 'campaign-code/theory386/'
CACHE = {}
EXECUTED_SCRIPT_BYTES = Path(__file__).read_bytes()


def read(path):
    return json.loads((ROOT / path).read_bytes())


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False,
                      separators=(',', ':'), allow_nan=False).encode()


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())


def exact(ref):
    path = ref['path']
    literal = Path(path)
    assert not literal.is_absolute() and (ROOT / path).resolve().is_relative_to(ROOT)
    wanted = {k: ref[k] for k in ('path', 'bytes', 'sha256')}
    if path not in CACHE:
        CACHE[path] = pin(path)
    assert CACHE[path] == wanted, ('Changed evidence', path)
    return read(path) if path.endswith('.json') else None


def refs(value):
    if isinstance(value, dict):
        if {'path', 'bytes', 'sha256'} <= value.keys():
            exact(value)
        for child in value.values():
            refs(child)
    elif isinstance(value, list):
        for child in value:
            refs(child)


def main():
    versions = read(D + 'root/input-versions-v1.json')
    assert versions['root_adjudicated'] is True and versions['automatic_promotions'] == 0
    for ref in versions['inputs'].values():
        exact(ref)
    selected = exact(versions['inputs']['selected_records'])['records']
    review = exact(versions['inputs']['reviewed_mathematics'])
    assert review['root_adjudicated'] is True
    refs(review)
    publication = read('theory386-scoped-math-publication-v1.json')
    contract = read(D + 'root/publication-contract-v1.json')
    records = exact(publication['records'])['records']
    assert records == selected
    assert len(records) == len({r['id'] for r in records}) == contract['record_count'] == 48
    record_ids = {r['id'] for r in records}
    lane_counts = {}
    for row in records:
        assert row['record_kind'] == 'scoped-result' and row['root_adjudicated'] is True
        assert row['semantic_executable'] is False and row['full_parent_closed'] is False
        assert row['receiver_scope_binding'] is False and row['native_ports'] == row['automatic_promotions'] == 0
        assert row['statement'].strip() and row['guards'] and row['remaining_operand'].strip()
        assert row['authority_class'] != 'root-review-pending'
        assert not row.get('root_adjudication_required', False)
        assert row['parents'] and row['evidence']
        lane = row['integration_lane']
        lane_counts[lane] = lane_counts.get(lane, 0) + 1
        refs(row['evidence'])
    assert sorted(lane_counts.values()) == [4, 13, 14, 17]
    original_actions = read(D + 'continuity-prep/generated/all-literal-source-actions-v1.json')['source_actions']
    assert len(original_actions) == 46
    associations = []
    standalone = []
    for record in records:
        for action in record['source_action_results']:
            ordinal = action['inventory_ordinal']
            assert type(ordinal) is int and 0 <= ordinal < 46
            assert action['literal_parent'] == original_actions[ordinal]['commitment_id']
            assert isinstance(action['remaining_operand'], str) and action['remaining_operand'].strip()
            assert action['whole_action_closed'] is False
            assert action['source_theorem_automatically_imported'] is False
            assert action['automatic_promotions'] == 0
            if action['literal_parent'] not in record['parents']:
                assert action['application_kind'] == 'separate-receiver-comparison-only'
                assert action['new_parent_relation_inferred'] is False
            if action['application_kind'] == 'separately-scoped-reviewed-source-adjunct':
                assert action['main_record_statement_enlarged'] is False
                assert action['native_execution'] is False
                assert action['literal_parent'] in record['parents']
                standalone.append(ordinal)
            refs(action)
            associations.append(ordinal)
    assert set(associations) == set(range(46))
    assert sorted(standalone) == [13, 16, 20, 22, 34]
    original_selected = read(D+'root/selected-records-input-v1.json')['records']
    for old, new in zip(original_selected, records):
        assert {k:v for k,v in old.items() if k not in {'source_action_results','evidence'}} == {
            k:v for k,v in new.items() if k not in {'source_action_results','evidence'}}

    previous_services = read('atlas-deltas/theory385/checked-source-services-v1.json')['services']
    registry = exact(publication['checked_service_registry'])
    services = registry['services']
    assert registry['schema'] == 'CheckedSourceServiceRegistry-v2'
    assert len(previous_services) == 88 and services[:88] == previous_services
    assert len(services) == len({r['id'] for r in services}) == 109
    assert publication['new_checked_services'] == contract['new_checked_services'] == 21
    service_ids = {r['id'] for r in services}
    new_dependency_paths = set()
    for row in services[88:]:
        assert row['capability'] == 'checked-instance' and row['native_source_port'] is False
        assert row['automatic_promotions'] == 0 and 0 < row['timeout_seconds'] <= 300
        for ref in [row['implementation'], *row['dependencies'], *row['evidence']]:
            exact(ref)
            new_dependency_paths.add(ref['path'])
            assert not ref['path'].endswith(('.pyc', '.pyo'))
            assert '__pycache__' not in Path(ref['path']).parts
            assert not Path(ref['path']).is_absolute()
    for row in records:
        for service in row['callable_services']:
            ident = service if isinstance(service, str) else service.get('id', service.get('service_id'))
            assert ident in service_ids
    service_qualifications = exact(registry['receiver_qualifications'])
    assert service_qualifications['root_adjudicated'] is True
    assert service_qualifications['adjudicated_by'] == 'root'
    assert set(registry['required_qualification_service_ids']) == {'t384-angular', 't385-angular'}
    assert {q['service_id'] for q in service_qualifications['qualifications']} == set(registry['required_qualification_service_ids'])
    by_service = {r['id']: r for r in services}
    for q in service_qualifications['qualifications']:
        assert q['service_record_sha256'] == hashlib.sha256(canonical(by_service[q['service_id']])).hexdigest()
        assert q['historical_output_requires_qualification'] is True
        assert q['original_cyclic_same_reference_claim_valid'] is False
        assert 'commutator_entry_abs' in q['affected_output_fields']
        refs(q['evidence'])

    library = exact(publication['search_library'])
    old_library = read('atlas-deltas/theory385/reviewed-frontier-manifest-v1.json')
    assert library['libraries'][:-1] == old_library['libraries']
    all_records = []
    for item in library['libraries']:
        all_records.extend(exact(item['records'])['records'])
    assert len(all_records) == publication['cumulative_reviewed_records'] == 803
    assert sum(r['record_kind'] == 'scoped-result' for r in all_records) == publication['cumulative_scoped'] == 558
    assert sum(r['record_kind'] == 'pending-question' for r in all_records) == publication['cumulative_pending'] == 245
    cfg = read('theory386-search-current-v1.json')
    old_cfg = read('theory385-search-current-v1.json')
    for key in ('data', 'data_dependency', 'runtime_revision'):
        assert cfg[key] == old_cfg[key]
    assert cfg['runtime_revision']['native_rules'] == 427
    assert cfg['runtime_revision']['native_interfaces'] == 439
    assert cfg['entrypoint'] == 'apoly/current_atlas_search_qualified.py'
    assert cfg['reviewed_frontier']['entrypoint'] == 'apoly/reviewed_frontier_qualified.py'
    assert cfg['checked_source_services']['entrypoint'] == 'apoly/checked_source_service_qualified.py'
    record_qualifications = exact(cfg['reviewed_frontier']['current_receiver_qualifications'])
    expected = {'t384-analytic-angular-threshold-noncommuting-corner',
                't385-analytic-actual-angular-tight-crossing',
                't385-analytic-contact-whole-spectral-mass',
                '370-frontier-certified-Gamma-normalization-DAG'}
    assert set(cfg['reviewed_frontier']['required_qualification_record_ids']) == expected
    assert {q['record_id'] for q in record_qualifications['qualifications']} == expected
    by_record = {r['id']: r for r in all_records}
    for q in record_qualifications['qualifications']:
        assert q['historical_record_sha256'] == hashlib.sha256(canonical(by_record[q['record_id']])).hexdigest()
        assert q['current_statement'] and q['current_guards']
        assert q['automatic_promotions'] == 0 and q['native_execution'] is False
        refs(q['evidence'])
    assert cfg['root_input_versions'] == pin(D + 'root/input-versions-v1.json')
    assert cfg['checked_source_services']['services'] == 109
    assert publication['new_native_rules'] == publication['new_native_interfaces'] == publication['automatic_promotions'] == 0

    atlas = exact(publication['atlas'])
    parent = read(atlas['parent_manifest'])
    assert atlas['parent_manifest_sha256'] == pin(atlas['parent_manifest'])['sha256']
    delta_counts = {}
    for collection, ref in atlas['deltas'].items():
        raw = (ROOT / ref['path']).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == ref['file_sha256']
        rows = [json.loads(line) for line in raw.splitlines()]
        meta = atlas['collections'][collection]
        assert len(rows) == meta['delta_length'] == ref['record_count']
        assert meta['parent_length'] == parent['collections'][collection]['target_length']
        assert [r['ordinal'] for r in rows] == list(range(meta['parent_length'], meta['target_length']))
        delta_counts[collection] = len(rows)
        if collection == 'nodes':
            assert {r['payload']['id'] for r in rows} == record_ids
            for row in rows:
                payload = row['payload']
                assert all(payload[k] == v for k, v in by_record[payload['id']].items())
                assert payload['executor'] is None
        if collection in {'edges', 'proof_routes', 'residual_signatures'}:
            for row in rows:
                assert row['payload']['automatic_promotions'] == 0
                assert row['payload']['semantic_executable'] is False
    assert delta_counts == publication['new_counts']
    grammar = exact(publication['grammar'])
    raw = (ROOT / grammar['delta_path']).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == grammar['delta_sha256']
    rules = [json.loads(line)['payload'] for line in raw.splitlines()]
    assert len(rules) == grammar['delta_length'] == 48
    assert {r['receiver_record_id'] for r in rules} == record_ids
    assert all(r['semantic_executable'] is False and r['native_binding'] is None and r['automatic_promotions'] == 0 for r in rules)
    coordinates = exact(publication['coordinates'])
    assert coordinates['new_count'] == contract['coordinate_count']
    assert all(r['carrier'] in record_ids and r['semantic_executable'] is False and r['automatic_promotions'] == 0 for r in coordinates['records'])

    coverage = read(D + 'root/complete-receiver-coverage-v1.json')
    assert coverage['root_adjudicated'] is True and coverage['adjudicated_by'] == 'root'
    assert (coverage['parents'], coverage['facets'], coverage['bindings'], coverage['source_actions']) == (63, 557, 2298, 46)
    assert len(coverage['rows']) == 2298
    actual_pairs = {(r['commitment_id'], r['facet_id']) for r in coverage['rows']}
    assert len(actual_pairs) == 2298
    for row in coverage['rows']:
        assert row['root_adjudicated'] is True and row['automatic_promotions'] == 0
        assert row['broader_parent_closed'] is False
        assert row['facet_closed'] is False
        assert row.get('whole_local_binding_closed', False) is (row['facet_id'] == '370-frontier-certified-Gamma-normalization-DAG')
        assert row['literal_original_and_all_current_contexts_retained'] is True
        assert row['current_residual']
    conservation = read(D + 'root/continuity-conservation-v1.json')
    assert conservation['status'] == 'PASS' and conservation['automatic_promotions'] == 0
    assert conservation['ledger_prefix_preserved'] and conservation['all_context_prefixes_preserved']
    assert (conservation['successor_facets'], conservation['successor_bindings'], conservation['successor_contexts'], conservation['literal_actions_preserved'], conservation['completed_local_bindings']) == (556, 2290, 5307, 46, 94)
    opening = read(D + 'execution-scope-v1.json')
    successor = exact(conservation['successor'])
    assert successor['successor_opened'] is False and successor['goal_complete'] is False
    assert successor['successor_campaign'] == 387
    assert len(opening['questions']) == len(successor['questions']) == 63
    for old, new in zip(opening['questions'], successor['questions']):
        assert all(new[k] == value for k, value in old.items()), old['commitment_id']
    view = exact(successor['operative_binding_view'])
    locally_closed = {(r['commitment_id'],r['facet_id']) for r in coverage['rows'] if r.get('whole_local_binding_closed', False)}
    assert len(locally_closed) == 8
    assert {tuple(p) for p in view['operative_pairs']} == actual_pairs - locally_closed
    assert len(view['completed_local_pairs']) == 94
    portfolio = exact(versions['inputs']['successor_portfolio'])
    assert portfolio['root_adjudicated'] is True and portfolio['automatic_promotions'] == 0
    assert portfolio['successor_opened'] is False and portfolio['successor_execution_claimed'] is False
    assert portfolio['all_other_literal_obligations_remain_mandatory'] is True
    assert portfolio['sequencing_is_not_scope_reduction'] is True
    consumed = {ident for t in portfolio['tests'] for ident in t['consumes_record_ids']}
    assert record_ids <= consumed, ('New records omitted from successor', sorted(record_ids-consumed))
    prior_portfolio = exact(opening['root_theory385_successor_test_portfolio'])
    prior_tests = {t['id'] for t in prior_portfolio['tests']}
    assert len(prior_tests) == 50
    carried_tests = {ident for t in portfolio['tests']
                     for key in ('predecessor_test_ids', 'carries_inherited_test_ids')
                     for ident in t.get(key, [])}
    assert prior_tests <= carried_tests, ('Predecessor tests dropped', sorted(prior_tests-carried_tests))
    lifecycle = exact(versions['inputs']['local_debt_lifecycle'])
    assert len(lifecycle['completed_bindings']) == 94
    assert lifecycle['new_completed_scoped_clauses'] == 48
    assert lifecycle['new_exact_local_discharges'] == 8
    assert lifecycle['all_broad_original_parents_pending'] is True

    assert (ROOT/'search-current.json').read_bytes() == (ROOT/'theory386-search-current-v1.json').read_bytes()
    assert (ROOT/'search-manual.md').read_bytes() == (ROOT/'theory386-search-manual-v1.md').read_bytes()
    manual = (ROOT/'theory386-search-manual-v1.md').read_text()
    assert not any('{'+key+'}' in manual for key in ['total','scoped','pending','new_records','new_services','services'])
    assert 'current_atlas_search_qualified.py' in manual and 'checked_source_service_qualified.py' in manual
    baseline = read('theory386-baseline.json')
    # Name/status is sufficient here. Disable rename similarity, which can
    # otherwise diff enormous immutable JSON lines solely to classify paths.
    changes = subprocess.check_output(['git','diff','--no-renames','--name-status','-z',baseline['repository_commit']],cwd=ROOT)
    fields = [value for value in changes.split(b'\0') if value]
    assert len(fields) % 2 == 0
    statuses = list(zip(fields[0::2],fields[1::2]))
    assert all(status not in {b'D',b'U'} for status,_ in statuses), 'Tracked deletion or unresolved path'
    untracked = subprocess.check_output(['git','ls-files','-o','--exclude-standard','-z'],cwd=ROOT)
    files = sorted({path.decode() for _,path in statuses} | {p.decode() for p in untracked.split(b'\0') if p})
    for path in files:
        historical = re.match(r'(?:campaign-code|atlas-deltas|halo-deltas)/theory([0-9]+)(?:/|-)',path)
        assert not historical or int(historical[1]) >= 386, ('Historical campaign bytes changed',path)
    protected_operators = ['apoly/checked_source_service.py','apoly/reviewed_frontier.py','apoly/current_atlas_search.py']
    assert not (set(files) & set(protected_operators))
    sizes = [(path, (ROOT/path).stat().st_size) for path in files if (ROOT/path).is_file()]
    assert all(size < 100_000_000 for _, size in sizes)
    assert all(not path.endswith(('.pyc', '.pyo')) and '__pycache__' not in Path(path).parts for path, _ in sizes)
    result = dict(schema='Theory386IndependentPublishedAudit-v2', status='PASS',
        selected_records=48, lane_counts=lane_counts, inherited_services=88,
        new_services=21, total_services=109, reviewed_library=dict(total=803,scoped=558,historical_pending=245,
            currently_unresolved_historical_question_records=244,locally_completed_historical_question_records=1),
        native_rules=427,native_interfaces=439,new_native_rules=0,new_native_interfaces=0,
        mandatory_current_record_qualifications=sorted(expected),
        mandatory_current_service_qualifications=sorted(registry['required_qualification_service_ids']),
        atlas_delta_counts=delta_counts, written_grammar_records=48,
        complete_receiver_bindings=2298,opening_facets=557,parents=63,contexts=5307,source_actions=46,
        successor_operative_bindings=2290,successor_operative_facets=556,
        completed_inputs=94,new_exact_local_discharges=8,successor_tests=len(portfolio['tests']),successor_new_records_consumed=len(record_ids),
        predecessor_tests_carried=len(prior_tests),
        next_campaign_unopened=True,broad_parent_closures=0,whole_binding_closures=8,
        unique_new_dependency_paths=len(new_dependency_paths),pinned_references_checked=len(CACHE),
        searchable_source_associations=len(associations),literal_source_actions_represented=46,
        independently_scoped_source_adjunct_ordinals=sorted(standalone),
        changed_files_size_checked=len(sizes),decimal_byte_cap=100_000_000,
        prior_campaign_files_and_historical_operator_bytes_preserved=True,tracked_file_deletions=0,
        largest_files=[dict(path=p,bytes=n) for p,n in sorted(sizes,key=lambda pair:pair[1],reverse=True)[:6]],
        manual_execution_separately_required=True,
        semantic_review=pin(D+'review-publication/review.md'),
        source_mapping_review=pin(D+'review-publication/source-mapping-correction-review-v1.json'),
        closure_v2_preparation_review=pin(D+'review-publication/closure-v2-review-v1.json'),
        assembly_v2_review=pin(D+'review-publication/assembly-v2-review-v1.json'),
        coverage_field_precedence=pin(D+'root/coverage-field-precedence-v1.json'),
        inputs=[pin(p) for p in ['theory386-baseline.json',D+'root/input-versions-v1.json',
                versions['inputs']['selected_records']['path'],versions['inputs']['reviewed_mathematics']['path'],
                versions['inputs']['successor_portfolio']['path'],D+'root/complete-receiver-coverage-v1.json',
                D+'root/continuity-conservation-v1.json','theory386-scoped-math-publication-v1.json',
                'theory386-search-current-v1.json','theory386-search-manual-v1.md']],
        script=pin(str(Path(__file__).relative_to(ROOT))),
        supersedes_receipt=pin(D+'review-publication/published-audit-v1.json'),
        provenance_qualification=pin(D+'review-publication/publication-audit-provenance-qualification-v1.json'),
        runtime_manual_review=pin(D+'review-runtime/manual-validation/review-v1.json'),
        automatic_promotions=0)
    assert Path(__file__).read_bytes() == EXECUTED_SCRIPT_BYTES, 'Audit implementation changed while running'
    destination = OUT/'published-audit-v2.json'
    assert not destination.exists(), 'Independent review receipt is append-only'
    destination.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(status='PASS',records=48,services=109,bindings=2298,successor_tests=len(portfolio['tests']),automatic_promotions=0)))


if __name__ == '__main__':
    main()
