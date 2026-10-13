"""Read-only independent review of an uninstalled zero-port search projection.

The transport author's builder/validator and the live owner are not imported.
This checks proposed bytes through a destination map, not public deployment.
"""
from pathlib import Path
from hashlib import sha256
import copy, json, sys

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent

def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False,
                      separators=(',', ':'), allow_nan=False).encode()

def digest(value):
    return sha256(canonical(value)).hexdigest()

def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())

def load(path):
    return json.loads((ROOT / path).read_bytes())

def differences(left, right, location=''):
    if type(left) is not type(right):
        return [location]
    if type(left) is dict:
        result = [location + '/' + key for key in left.keys() ^ right.keys()]
        for key in left.keys() & right.keys():
            result.extend(differences(left[key], right[key], location + '/' + key))
        return sorted(result)
    if type(left) is list:
        return [] if left == right else [location]
    return [] if left == right else [location]

def refs(value):
    if type(value) is dict:
        if {'path', 'bytes', 'sha256'} <= value.keys():
            yield {key: value[key] for key in ('path', 'bytes', 'sha256')}
        for child in value.values():
            yield from refs(child)
    elif type(value) is list:
        for child in value:
            yield from refs(child)

def row_projection_ok(source, target):
    return (type(source.get('native_ports')) is list and source['native_ports'] == []
            and type(target.get('native_ports')) is int and target['native_ports'] == 0
            and differences(source, target) == ['/native_ports'])

def main(map_path):
    manifest = load(map_path)
    assert manifest['authoritative_writes_performed'] is False
    assert manifest['activation_performed'] is False
    assert manifest['root_admission_required'] is True
    routes = {row['destination']['path']: row['preview']['path'] for row in manifest['files']}
    assert len(routes) == len(manifest['files']) == 10
    for row in manifest['files']:
        assert pin(row['preview']['path']) == row['preview']
        assert {k:v for k,v in row['destination'].items() if k != 'path'} == {
            k:v for k,v in row['preview'].items() if k != 'path'}
    def proposed(path):
        return load(routes.get(path, path))
    def check_ref(ref):
        actual = pin(routes.get(ref['path'], ref['path']))
        assert actual['bytes'] == ref['bytes'] and actual['sha256'] == ref['sha256'], ref['path']
    base = 'campaign-code/theory399/root/'
    source = load('atlas-deltas/theory399/reviewed-records-v1.json')
    selection = load(base + 'selected-records-input-v4.json')
    target = proposed('atlas-deltas/theory399/reviewed-records-v2.json')
    assert len(source['records']) == len(target['records']) == 75
    assert source['records'] == selection['records']
    assert {k:v for k,v in source.items() if k != 'records'} == {
        k:v for k,v in target.items() if k != 'records'}
    associations = []
    for left, right in zip(source['records'], target['records']):
        assert row_projection_ok(left, right), left['id']
        assert right['automatic_promotions'] == 0
        assert all(right[key] is False for key in (
            'semantic_executable', 'native_composable', 'native_input_inferred', 'full_parent_closed'))
        assert right['original_completion_tests_pending'] is True
        assert right['authority_class'] == 'reviewed-scoped-written-result-with-selective-exact-reconstruction'
        associations.append(dict(record_id=left['id'], source_record_sha256=digest(left),
                                 projected_record_sha256=digest(right), changed_fields=['native_ports']))
    assert len({r['id'] for r in target['records']}) == 75
    cert = proposed(base + 'search-native-ports-projection-v1.json')
    assert cert['record_hash_associations'] == associations
    assert cert['allowed_change'] == dict(field='native_ports', source_value=[], projected_value=0,
                                          source_type='list', projected_type='integer')
    expected_sources = dict(source_records='atlas-deltas/theory399/reviewed-records-v1.json',
        source_selection=base+'selected-records-input-v4.json',
        source_admission=base+'scoped-math-publication-admission-v1.json',
        source_frontier_manifest='atlas-deltas/theory399/reviewed-frontier-manifest-v1.json',
        source_qualifications=base+'reviewed-record-receiver-qualifications-v1.json',
        source_configuration='theory399-search-current-v1.json', source_manual='theory399-search-manual-v1.md',
        prior_actual_public_failure='campaign-code/theory399/publication-support-followup/public-check/failure-receipt-v1.json')
    for key,path in expected_sources.items():
        assert cert[key] == pin(path)
    assert cert['mathematical_authority_expansion'] is False
    assert cert['new_native_ports'] == cert['new_mathematical_results'] == cert['automatic_promotions'] == 0
    assert cert['original_atlas_and_proofs_unchanged'] is True
    assert cert['original_evidence_preserved'] is True
    oldad = load(expected_sources['source_admission'])
    newad = proposed(base + 'scoped-math-publication-admission-v2.json')
    assert len(oldad['decisions']) == len(newad['decisions']) == 75
    expected_ad = copy.deepcopy(oldad)
    for left,right,old,new in zip(source['records'],target['records'],oldad['decisions'],newad['decisions']):
        assert old['id'] == new['id'] == left['id'] == right['id']
        assert old['record_sha256'] == digest(left)
        assert new['record_sha256'] == digest(right)
    for decision, row in zip(expected_ad['decisions'], target['records']):
        decision['record_sha256'] = digest(row)
    expected_ad.update(original_admission=cert['source_admission'], original_records=cert['source_records'],
                       search_encoding_admission=newad['search_encoding_admission'])
    assert newad == expected_ad
    oldman = load(expected_sources['source_frontier_manifest'])
    newman = proposed('atlas-deltas/theory399/reviewed-frontier-manifest-v2.json')
    assert len(oldman['libraries']) == len(newman['libraries']) == 34
    assert newman['libraries'][:-1] == oldman['libraries'][:-1]
    expect_man = copy.deepcopy(oldman)
    expect_man['libraries'][-1] = newman['libraries'][-1]
    assert newman['libraries'][-1]['campaign'] == oldman['libraries'][-1]['campaign'] == 'Theory399'
    assert newman['libraries'][-1]['records'] == cert['projected_records']
    assert newman['libraries'][-1]['admission']['path'] == base+'scoped-math-publication-admission-v2.json'
    expect_man.update(previous_search_manifest=cert['source_frontier_manifest'],
                      search_encoding_admission=newad['search_encoding_admission'])
    assert expect_man == newman
    cumulative = {}
    for library in newman['libraries']:
        check_ref(library['records']); check_ref(library['admission'])
        records = proposed(library['records']['path'])['records']
        decisions = proposed(library['admission']['path'])['decisions']
        admitted = {d['id']:d for d in decisions}
        assert len(admitted) == len(decisions) == len(records)
        assert {r['id'] for r in records} == set(admitted)
        for row in records:
            assert row['id'] not in cumulative
            assert digest(row) == admitted[row['id']]['record_sha256']
            cumulative[row['id']] = row
    oldq = load(expected_sources['source_qualifications'])
    newq = proposed(base+'reviewed-record-receiver-qualifications-v2.json')
    expectq = copy.deepcopy(oldq)
    expectq.update(original_qualifications=cert['source_qualifications'],
                   search_encoding_admission=newad['search_encoding_admission'],
                   source_projected_record_hash_associations=associations)
    assert expectq == newq and len(newq['qualifications']) == 17
    for q in newq['qualifications']:
        assert q['historical_record_sha256'] == digest(cumulative[q['record_id']])
        assert q['current_statement'].strip() and all(g.strip() for g in q['current_guards'])
        assert q['native_execution'] is False and q['automatic_promotions'] == 0
    assert not ({q['record_id'] for q in newq['qualifications']} & {r['id'] for r in target['records']})
    oldcfg = load(expected_sources['source_configuration'])
    cfg = proposed('theory399-search-current-v2.json')
    allowed = {'documentation_revision','immutable_configuration','immutable_manual','manual',
        'previous_documentation_configuration','documentation_change','current_documentation_ancestry',
        'reviewed_frontier','search_encoding_admission','policy_bound_native_search'}
    assert {k:v for k,v in oldcfg.items() if k not in allowed} == {k:v for k,v in cfg.items() if k not in allowed}
    expected_rf = copy.deepcopy(oldcfg['reviewed_frontier'])
    expected_rf.update(manifest=cfg['reviewed_frontier']['manifest'],
                       current_receiver_qualifications=cfg['reviewed_frontier']['current_receiver_qualifications'])
    assert expected_rf == cfg['reviewed_frontier']
    assert set(cfg['reviewed_frontier']['required_qualification_record_ids']) == {q['record_id'] for q in newq['qualifications']}
    expected_policy = copy.deepcopy(oldcfg['policy_bound_native_search'])
    expected_policy['prepare'] = expected_policy['prepare'].replace('theory399-search-current-v1.json','theory399-search-current-v2.json')
    assert expected_policy == cfg['policy_bound_native_search']
    assert cfg['previous_documentation_configuration'] == cert['source_configuration']
    assert cfg['current_documentation_ancestry']['configuration'] == cert['source_configuration']
    assert cfg['current_documentation_ancestry']['manual'] == cert['source_manual']
    assert cfg['current_documentation_ancestry']['scope_closure_recorded_separately'] is True
    manual = (ROOT / routes['theory399-search-manual-v2.md']).read_text()
    old_manual = (ROOT / 'theory399-search-manual-v1.md').read_text()
    inserted = ('The current search library uses a canonical zero-port encoding for the75 new\n'
                'written records. Their original admitted evidence remains frozen; the encoding\n'
                'repair changes no mathematical statement, guard, native capability or authority.\n\n')
    assert manual.replace(inserted, '', 1) == old_manual.replace('theory399-search-current-v1.json','theory399-search-current-v2.json')
    assert manual.count(inserted) == 1
    # Source evidence and literal JSON pointers are checked without executing mathematics.
    checked = {}
    scope_qualification = proposed(base+'current-scope-search-qualification-v1.json')
    frozen_scope = load(scope_qualification['frozen_complete_successor']['path'])
    assert scope_qualification['historical_search_configuration'] == frozen_scope['current_search_configuration'] == cert['source_configuration']
    assert scope_qualification['historical_search_manual'] == frozen_scope['current_manual'] == cert['source_manual']
    assert scope_qualification['operative_search_configuration'] == next(row['destination'] for row in manifest['files'] if row['destination']['path'] == 'theory399-search-current-v2.json')
    assert scope_qualification['operative_search_manual'] == next(row['destination'] for row in manifest['files'] if row['destination']['path'] == 'theory399-search-manual-v2.md')
    assert scope_qualification['failed_original_retrieval'] == cert['prior_actual_public_failure']
    assert scope_qualification['scope_rewritten'] is False and scope_qualification['mathematical_commitments_changed'] is False
    assert scope_qualification['mathematical_authority_expansion'] is False and scope_qualification['successor_opened'] is False
    assert scope_qualification['new_native_ports'] == scope_qualification['new_completed_bindings'] == scope_qualification['automatic_promotions'] == 0
    protected_configuration = {k:cfg[k] for k in ['checked_source_services','native_composition_extension','policy_bound_native_search','reviewed_frontier','current_written_atlas','current_written_grammar','current_written_coordinates']}
    for document in [source,target,newad,cert,newq,newman,scope_qualification,protected_configuration]:
        for ref in refs(document):
            key = (ref['path'], ref['bytes'], ref['sha256'])
            if key not in checked:
                check_ref(ref); checked[key] = ref
    pointer_count = 0
    for row in target['records']:
        candidates = [row['current_receiver_ref'],row['original_candidate'],*row['full_original_record_refs']]
        for reference in candidates:
            document = load(reference['manifest']['path'])
            for segment in reference['json_pointer'].split('/')[1:]:
                segment = segment.replace('~1','/').replace('~0','~')
                document = document[int(segment)] if type(document) is list else document[segment]
            assert type(document) is dict and document.get('id')
            pointer_count += 1
    hostile = []
    for name, change in [
        ('boolean-zero',lambda r:r.update(native_ports=False)),
        ('nonzero-native-port',lambda r:r.update(native_ports=1)),
        ('retained-list',lambda r:r.update(native_ports=[])),
        ('statement-mutation',lambda r:r.update(statement=r['statement']+' expanded')),
        ('guard-deletion',lambda r:r.update(guards=[])),
        ('authority-promotion',lambda r:r.update(semantic_executable=True)),
        ('evidence-deletion',lambda r:r.update(evidence=[]))]:
        altered = copy.deepcopy(target['records'][0]); change(altered)
        assert not row_projection_ok(source['records'][0],altered)
        hostile.append(dict(case=name, rejected=True, method='independent exact changed-field predicate'))
    # Recheck all examined input bytes at the end; this also detects concurrent drift.
    for ref in checked.values(): check_ref(ref)
    for row in manifest['files']: assert pin(row['preview']['path']) == row['preview']
    report = dict(schema='Theory399IndependentSearchProjectionReview-v2',
        status='PASS-STRUCTURAL-REVIEW-WITH-EXPLICIT-DEPLOYMENT-GATES',
        reviewer='independent continuity/source/discovery reviewer',
        scope='Final ten-file preview map; source and projected data, provenance, authority, native dependencies and frozen-scope search qualification. Closure/capture code receives a separate independent review.',
        root_adjudicated=False, automatic_promotions=0, authoritative_writes=False,
        live_public_validation_performed=False, successful_public_validation_claim=False,
        sealed_mathematical_tests_rerun=False, transport_code_imported=False,
        preview_map=pin(map_path), implementation=pin(str(Path(__file__).relative_to(ROOT))),
        projected_records=75, inherited_libraries=33,cumulative_libraries=34,
        cumulative_records=len(cumulative), original_qualification_rows_unchanged=17,
        independent_hashed_pin_count=len(checked), literal_record_pointers_resolved=pointer_count,
        scope_qualification=next(row['destination'] for row in manifest['files'] if row['destination']['path'] == base+'current-scope-search-qualification-v1.json'),
        frozen_successor_scope=scope_qualification['frozen_complete_successor'],
        no_scope_v2_required=True, candidate_root_authority_flags='Proposed root-admitted content only; authority becomes operative only after explicit root adoption and installation.',
        record_hash_associations=associations, exact_source_provenance={k:pin(v) for k,v in expected_sources.items()},
        files=manifest['files'], config_changed_paths=differences(oldcfg,cfg),
        preserved=dict(selected_v4=True, original_published_records_and_admission=True,
            all_mathematical_statements_and_guards=True, all_source_evidence_and_residuals=True,
            all17_historical_qualifications=True, checked_source_service_configuration=True,
            native_router_and_implementation_dependencies=True, native_policy=True,
            historical_native_rule_and_interface_counts=True, current_written_atlas=True),
        qualification_interpretation='The17 historical qualification rows remain exactly identical and reference inherited record hashes. None refers to a projected399 record. The75 old/new canonical hash associations are additional document-level provenance, not75 new mathematical qualifications.',
        manual_interpretation='Only v1→v2 config recipe substitution and the explicit zero-port encoding paragraph. No new public success receipt is asserted by this review.',
        hostile_controls=hostile,
        remaining_gates=['Root must explicitly admit and install the exact reviewed projected records/admission/manifest/qualification/config/manual bytes.',
            'Actual backend public validation must run after activation; the pinned four-command failure remains historical evidence, not success.',
            'Root must publish current search/manual v2 and the reviewed scope qualification using the final reviewed closure helper; the frozen successor scope identity is unchanged.',
            'Successor capture/publisher must inherit the captured current frontier and qualification refs and accept the reviewed pinned closure helper.'],
        checked_pins=sorted(checked.values(),key=lambda r:(r['path'],r['sha256'])))
    raw = (json.dumps(report,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode()
    path = OUT/'projection-review-v2.json'
    if path.exists(): assert path.read_bytes() == raw
    else: path.write_bytes(raw)
    print(json.dumps(dict(report=pin(str(path.relative_to(ROOT))), status=report['status'],
        records=75, libraries=34, cumulative_records=len(cumulative), checked_pins=len(checked),
        live_public_validation=False),sort_keys=True))

if __name__ == '__main__':
    main(sys.argv[1])
