"""Install the reviewed candidate runtime only after actual publication.

No Source/index/native module imports, owner initialization, or default switch.
"""
import ast
import hashlib
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
CHILD = 'campaign-code/theory368/postchange/'
CURRENT = dict(atlas='atlas-deltas/theory368/atlas/manifest.json',
    grammar='atlas-deltas/theory368/grammar-manifest.json', coordinates='theory368-coordinate-delta.json',
    registry='adjudication/theory267/operational-records-v1.jsonl.gz')


def raw(path): return (ROOT/path).read_bytes()
def read(path): return json.loads(raw(path))
def data(value): return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True, allow_nan=False)+'\n').encode()
def pin(path, encoded=None):
    encoded = raw(path) if encoded is None else encoded
    return dict(path=path, bytes=len(encoded), sha256=hashlib.sha256(encoded).hexdigest())
def save(path, encoded):
    destination = ROOT/path
    if destination.exists():
        if raw(path) != encoded: raise ValueError('Immutable collision: '+path)
    else:
        destination.parent.mkdir(parents=True, exist_ok=True)
        with destination.open('xb') as stream: stream.write(encoded)
    return pin(path)
def walk(value):
    if isinstance(value, dict):
        yield value
        for child in value.values(): yield from walk(child)
    elif isinstance(value, list):
        for child in value: yield from walk(child)


def main():
    publication_path = CHILD+'root-actual-publication-v1.json'
    publication = read(publication_path)
    if not (publication.get('status') == 'PASS' and publication.get('actual_append_only_publication_completed') is True
            and publication.get('automatic_promotions') == 0):
        raise ValueError('Actual complete root publication required')
    closed = read(publication['closed_owners']['path'])
    if pin(publication['closed_owners']['path']) != publication['closed_owners']:
        raise ValueError('Changed closed-owner inventory')
    if closed.get('active_source_owner_count') != 0 or closed.get('all_expected_owners_closed') is not True:
        raise ValueError('All prepublication owners must be closed')
    for ref in publication['planned_output_pins']:
        if pin(ref['path']) != ref: raise ValueError('Changed published output: '+ref['path'])
    root_science_path = CHILD+'root-science-adjudication-v2.json'
    independent = read(CHILD+'root-installed-operator-expected-v3.json')
    if publication['root_scientific_adjudication'] != independent['root_mathematics'] or pin(root_science_path) != independent['root_mathematics']:
        raise ValueError('Publication changed the independent root scientific authority')
    science = read(root_science_path)
    context = read('theory368-question-context-v1.json')
    primary = read('theory368-question-context-v1-primary.json')
    if context['rows'] != primary['rows'] or context['counts']['total_contexts'] != 1035:
        raise ValueError('Complete primary/current context differs')
    main_text = raw(CHILD+'main-integration-draft-v1.md')
    main_text += ('\n\nRoot publication supplement: four scoped local results and seven pending directions are retained in '
        '[source reopening](theory368-source-reopening-supplement-v2.json) and '
        '[late backlog](theory368-late-discovery-backlog-v1.json). '
        'All four guarded successor tests remain pending in ['+CHILD+'root-guarded-successor-subtests-v1.json]('
        +CHILD+'root-guarded-successor-subtests-v1.json). '
        'No new native ports or original broad-parent closures are claimed.\n').encode()
    save('theory368-main-integration.md', main_text)
    initial_adjudication = dict(schema='Theory368InitialRootCommitmentAdjudication-v1', adjudicated_by='root',
        automatic_promotions=0, root_scientific_adjudication=pin(root_science_path),
        actual_publication=pin(publication_path), full_original_question_count=63, scoped_scientific_records=48,
        new_native_ports=0, broad_parent_closures=0, current_contexts=1035,
        mathematical_boundary='Initial installation authority; actual current operational feedback and final continuity remain separate.',
        rows=[dict(commitment_id=r['commitment_id'], question=r['question'], completion_test=r['completion_test'],
            status='pending', full_original_parent_closed=False,
            scoped_component_slugs=[c['slug'] for c in science['components'] if r['commitment_id'] in c['original_question_ids']])
            for r in context['rows']],
        supplement_adjudication=publication['root_supplement_review'],
        late_question_admission=publication['actual_late_backlog_bindings']['root_question_admission'],
        guarded_successor_subtests=pin(CHILD+'root-guarded-successor-subtests-v1.json'))
    save('theory368-commitment-adjudication-v1.json', data(initial_adjudication))
    family = read('theory367-metadata-family-map-v1.json')
    family.update(schema='Theory368MetadataFamilyMap-v1', parent_inventory=pin('theory367-metadata-family-map-v1.json'),
        current_question_context=pin('theory368-question-context-v1-primary.json'),
        current_family_extension_authority='Exact same registered original question; retain every historical payload and guard. New science and late questions remain singleton families.')
    by_id = {r['commitment_id']:r for r in primary['rows']}
    node_delta = 'atlas-deltas/theory368/atlas/nodes.jsonl'
    node_records = [json.loads(line) for line in raw(node_delta).splitlines() if line.strip()]
    node_by_id = {r['payload']['id']:(i,r) for i,r in enumerate(node_records)}
    if len(family['families']) != 63: raise ValueError('Inherited exact63 family map required')
    for f in family['families']:
        if f['original_question'] != by_id[f['commitment_id']]['question']:
            raise ValueError('Family parent question changed')
        ident = 't368-question-'+f['commitment_id']
        if ident in f['exact_metadata_ids']: raise ValueError('Already extended family map')
        if ident not in node_by_id: raise ValueError('Missing actual current question occurrence')
        line, actual_node = node_by_id[ident]
        if actual_node['payload'].get('question') != f['original_question']:
            raise ValueError('Actual current family occurrence has another question')
        f['exact_metadata_ids'].append(ident)
        parent_index = next(i for i,r in enumerate(primary['rows']) if r['commitment_id'] == f['commitment_id'])
        parent = primary['rows'][parent_index]
        f['current_parent_reference'] = dict(manifest=pin('theory368-question-context-v1-primary.json'),
            json_pointer='/rows/'+str(parent_index), full_record_preserved=True,
            canonical_sha256=hashlib.sha256(json.dumps(parent, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()).hexdigest())
        f['current_metadata_occurrence'] = dict(delta=pin(node_delta), line_index=line,
            ordinal=actual_node['ordinal'], id=ident,
            payload_sha256=hashlib.sha256(json.dumps(actual_node['payload'], sort_keys=True,
                separators=(',', ':'), ensure_ascii=True).encode()).hexdigest())
    exact_ids = [ident for f in family['families'] for ident in f['exact_metadata_ids']]
    if len(exact_ids) != len(set(exact_ids)): raise ValueError('Duplicate exact display-family occurrence')
    family_path = 'theory368-metadata-family-map-v1.json'
    save(family_path, data(family))
    family_code = raw(CHILD+'runtime-draft-family-v1.py').decode()
    if family_code.count("FAMILY_SHA='PENDING'") != 1: raise ValueError('Sole family activation required')
    family_code = family_code.replace("FAMILY_SHA='PENDING'", "FAMILY_SHA='"+pin(family_path)['sha256']+"'", 1)
    codes = {
        'apoly/theory368_source.py': family_code.encode(),
        'apoly/theory368_current_source.py': raw(CHILD+'runtime-supplement-source-draft-v3.py'),
        'apoly/theory368_search.py': raw(CHILD+'runtime-review-fixed-cli-v1.py'),
    }
    for path, encoded in codes.items():
        ast.parse(encoded)
        save(path, encoded)
    save('theory368-search-manual-v1.md', raw(CHILD+'root-manual-draft-v4.md'))
    # All previously published outputs plus their physical inputs are pinned.
    dependencies = {r['path']:r for r in publication['planned_output_pins']}
    dependencies.update({p:pin(p) for p in [family_path,'theory368-main-integration.md',
        'theory368-commitment-adjudication-v1.json',publication_path,
        CHILD+'root-guarded-successor-subtests-v1.json',CHILD+'root-late-conditioned-halo-adjudication-v1.json']})
    for ref in list(dependencies.values()):
        if ref['path'] in {publication_path, CHILD+'publication-late-backlog-original-combined-publication-v1.json'}:
            # The root receipt is physically pinned; its historical plan fields
            # are documentary before-pins, not additional active dependencies.
            continue
        try: objects = [json.loads(raw(ref['path']))]
        except (ValueError, UnicodeDecodeError):
            try: objects = [json.loads(row) for row in raw(ref['path']).splitlines() if row.strip()]
            except (ValueError, UnicodeDecodeError): continue
        for obj in objects:
            if ref['path'] == 'theory368-late-discovery-history-routing-qualification-v1.json':
                for rewrite in obj['named_pin_rewrites']:
                    before, after = rewrite['before'], rewrite['after']
                    aliases = {'atlas-deltas/theory368/atlas/manifest.json':'atlas-deltas/theory368/atlas/source-reopening-manifest-v2.json',
                               'theory368-question-context-v1.json':'theory368-question-context-source-reopening-v2.json'}
                    if aliases.get(before['path']) != after['path'] or before['sha256'] != after['sha256'] or before['bytes'] != after['bytes']:
                        raise ValueError('Unqualified historical pin routing')
                    if pin(after['path']) != after: raise ValueError('Historical alias changed')
                    del rewrite['before']
            for item in walk(obj):
                if isinstance(item.get('path'), str) and isinstance(item.get('sha256'), str) and len(item['sha256']) == 64:
                    actual = pin(item['path'])
                    if actual['sha256'] != item['sha256'] or ('bytes' in item and actual['bytes'] != item['bytes']):
                        raise ValueError('Physical data input changed: '+item['path'])
                    dependencies[item['path']] = actual
    dependencies.pop(CHILD+'publication-late-backlog-original-combined-publication-v1.json', None)
    dependency_path = 'theory368-search-data-dependencies-v1.json'
    save(dependency_path, data(dict(schema='Theory368SearchDataDependencies-v1', current=CURRENT,
        root_review_accepted=True, pins=sorted(dependencies.values(), key=lambda r:r['path']), automatic_promotions=0)))
    cfg = read(CHILD+'runtime-draft-current-v1.json')
    cfg.update(actual_current368_installed=True, draft_only=False,
        status='Installed candidate368; actual operator checks precede default activation.',
        data_dependency=pin(dependency_path))
    cfg['completed_prepublication_watch']['receipt'] = closed['full_source293']
    cfg['reviewed_external_source_branch']['cards'] = 38
    cfg['reviewed_written_mechanism_branch']['contracts'] = 76
    cfg['retained_pending_supplemental_questions'] = dict(manifest='theory368-source-reopening-supplement-v2.json',
        directions=4, bindings=32, matching='exact ID/body/bound original parent', semantic_executable=False)
    cfg['retained_late_metadata_questions'] = dict(manifest='theory368-late-discovery-backlog-v1.json',
        directions=3, bindings=16, semantic_executable=False)
    if 'PENDING_ROOT' in json.dumps(cfg): raise ValueError('Unresolved configuration template')
    config_path = 'theory368-search-current-v1.json'
    save(config_path, data(cfg))
    runtime_reviews = [CHILD+'root-current-runtime-supplement-code-review-v2.json',
        CHILD+'root-current-metadata-code-admission-v1.json',CHILD+'root-late-publication-operator-code-admission-v1.json',
        CHILD+'root-late-metadata-annex-code-admission-v1.json']
    extra_paths = [*codes, *CURRENT.values(), config_path, 'theory368-search-manual-v1.md', dependency_path,
        'apoly/theory368_verified_pin_snapshot.py', 'apoly/verified_pin_snapshot.py',
        'apoly/continuation_search_extension.py', 'apoly/autonomous_runtime.py',
        *runtime_reviews, CHILD+'publication-late-backlog-extension-v2.py',
        CHILD+'publication-late-backlog-extension-v3.py', CHILD+'current-watch-draft-public-definitions-v5.json',
        CHILD+'root-installed-operator-expected-v3.json', CHILD+'root-current-runtime-expected-goals-v1.json',
        CHILD+'root_installed_operator_v2.py', CHILD+'root_current_owner_controls_v1.py']
    extension_pins = dict(dependencies)
    for p in extra_paths: extension_pins[p] = pin(p)
    extension_path = 'theory368-search-revision-dependencies.json'
    backend_path = 'apoly/theory368_live_search_current.py'
    unactivated = raw(CHILD+'runtime-review-fixed-backend-v2.py')
    if unactivated.count(b"EXTENSION_SHA='PENDING'") != 1: raise ValueError('Sole backend activation required')
    extension = dict(schema='Theory368SearchRevisionDependencies-v1', current=CURRENT,
        pins=sorted(extension_pins.values(), key=lambda r:r['path']),
        parent_manifests=[pin('theory367-search-revision-dependencies.json'),pin('theory366-search-revision-dependencies.json')],
        reviewed_unactivated_backend=pin(backend_path, unactivated), root_review_accepted=True,
        root_review_evidence=[pin(p) for p in runtime_reviews], native_rules=427, native_interfaces=439,
        new_native_rules=0, new_native_interfaces=0, automatic_promotions=0,
        authority_boundary='Written scoped results and pending questions only; no new executable ports.',
        immutable_configuration=config_path, immutable_manual='theory368-search-manual-v1.md')
    save(extension_path, data(extension))
    activated = unactivated.replace(b"EXTENSION_SHA='PENDING'",
        ("EXTENSION_SHA='"+pin(extension_path)['sha256']+"'").encode(),1)
    ast.parse(activated)
    save(backend_path, activated)
    readiness_pins = dict(extension_pins)
    for p in [extension_path, backend_path]: readiness_pins[p] = pin(p)
    ready = dict(schema='Theory368RootInstalledCandidateReady-v1', authorized_by='root', root_ready=True,
        all_prepublication_owners_closed=True, actual_current_data=CURRENT, automatic_promotions=0,
        full_source293=closed['full_source293'], pins=sorted(readiness_pins.values(),key=lambda r:r['path']),
        configuration=pin(config_path), publication=pin(publication_path),
        installed_operator_goals=pin(CHILD+'root-installed-operator-expected-v3.json'),
        operator_driver=pin(CHILD+'root_installed_operator_v2.py'), operator_execution_authorized=True,
        root_materialization_and_code_seal_reviewed=True,
        public_metadata_definitions=pin(CHILD+'current-watch-draft-public-definitions-v5.json'),
        default_search_changed=False, actual_owner_execution_by_this_script=False)
    ready_path = CHILD+'root-installed-candidate-ready-v1.json'
    save(ready_path, data(ready))
    print(json.dumps(dict(status='PASS-installed-candidate-not-yet-executed',ready=ready_path,
        pins=len(readiness_pins), default_search_changed=False, Source_owners=0)))


if __name__ == '__main__': main()
