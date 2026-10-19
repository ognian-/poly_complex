"""Stage root-admitted Theory436 append-only outputs; never install or activate."""
from pathlib import Path
from hashlib import sha256
import argparse
import copy
import json
from atlas_delta_v1 import build as build_deltas

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent


def need(value, message):
    if not value:
        raise ValueError(message)


def encode(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':'), allow_nan=False)+'\n').encode()


def digest(value):
    return sha256(encode(value).rstrip(b'\n')).hexdigest()


def content_pin(path, raw):
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def contained(path):
    relative = Path(path)
    target = ROOT/relative
    need(not relative.is_absolute() and '..' not in relative.parts and target.resolve() == target,
         'Noncanonical publication path')
    return target


def pin(path):
    return content_pin(path, contained(path).read_bytes())


class Store:
    def __init__(self):
        self.pins = {}

    def observe(self, ref):
        need(set(ref) == {'path','bytes','sha256'} and pin(ref['path']) == ref, 'Changed publication input')
        need(ref['path'] not in self.pins or self.pins[ref['path']] == ref, 'Conflicting input pins')
        self.pins[ref['path']] = ref
        return contained(ref['path']).read_bytes()

    def checked(self, ref):
        return json.loads(self.observe(ref))

    def read(self, path):
        return self.checked(pin(path))

    def finish(self):
        for ref in self.pins.values():
            need(pin(ref['path']) == ref, 'Input changed during staging')


def stage(admission_path, version):
    need(type(version) is int and version > 0, 'Positive stage version required')
    store = Store()
    admission_ref = pin(admission_path)
    a = store.checked(admission_ref)
    need(a.get('schema') == 'Theory436PublicationAdmission-v1' and a.get('adjudicated_by') == 'root'
         and a.get('root_adjudicated') is True and a.get('automatic_promotions') == 0,
         'Explicit root publication admission required')
    need(a['implementation'] == pin(str(Path(__file__).relative_to(ROOT))), 'Changed publisher')
    store.observe(a['implementation'])
    store.observe(a['detour_execution_scope'])
    required_dependencies = {'campaign-code/theory436/publication/atlas_delta_v1.py',
        'apoly/federated_atlas.py','apoly/theory253_global_index.py',
        'campaign-code/theory436/publication/services/checked_services_v1.py',
        'campaign-code/theory436/publication/services/specifications-v1.json'}
    need(required_dependencies <= {p['path'] for p in a['implementation_dependencies']},
         'Missing explicit publisher dependency pins')
    for ref in a['implementation_dependencies']:
        store.observe(ref)
    for key in ('selected_records','selected_services','receiver_overlay','mathematical_adjudication',
                'runtime_review','source_context','campaign_lanes','effort'):
        store.observe(a[key])
    need(a['independent_reviews'], 'Independent review required')
    for ref in a['independent_reviews']:
        store.observe(ref)
    baseline_ref = pin('theory435-search-current-v2.json')
    need(a['baseline_configuration'] == baseline_ref and baseline_ref['sha256'] ==
         'd9d6afe0274a99f378d4f555448e6498c71e9b415e2429e2a2293ca0f2a69f47',
         'Wrong or changed Theory435 v2 baseline')
    baseline = store.checked(baseline_ref)
    for key in ('current_written_atlas','current_written_grammar','current_written_coordinates'):
        store.observe(baseline[key])
    selected = store.checked(a['selected_records'])
    records = selected['records']
    need(selected.get('root_adjudicated') is True and len(records) == a['expected_records'] and
         1 <= len(records) <= 10 and len({r['id'] for r in records}) == len(records), 'Invalid admitted record selection')
    for row in records:
        need(row['root_adjudicated'] is True and row['full_parent_closed'] is False and
             row['semantic_executable'] is False and row['native_ports'] == 0 and
             row['automatic_promotions'] == 0 and row['record_kind'] in ('scoped-result','pending-question'),
             'Written record authority boundary changed')
        for field in ('id','statement','actual_receiver','authority_class','remaining_operand','next_exact_test','canonical_family'):
            need(type(row.get(field)) is str and row[field].strip(), 'Missing record '+field)
        for field in ('parents','guards','evidence'):
            need(isinstance(row.get(field), list) and row[field], 'Missing record '+field)
        for ref in row['evidence']:
            store.observe(ref)
    service_document = store.checked(a['selected_services'])
    services = service_document['services']
    need(service_document.get('root_adjudicated') is True and len(services) == a['expected_new_services']
         and len(services) <= 3, 'Invalid service selection')
    for row in services:
        need(row['native_source_port'] is False and row['native_composable'] is False and
             row['automatic_promotions'] == 0, 'Service claims native authority')
        for ref in [row['implementation'],*row['dependencies'],*row['evidence']]:
            store.observe(ref)
    outputs = {}
    def put(path, value, raw=False):
        need(path not in outputs, 'Duplicate publication destination')
        data = value if raw else encode(value)
        need(type(data) is bytes and len(data) < 100_000_000, 'Oversize/nonbinary output')
        outputs[path] = data
        return content_pin(path, data)
    frontend_refs = {}
    for filename in ('reviewed_frontier_qualified_435.py','current_atlas_search_qualified_435.py'):
        ref = a['frontends'][filename]
        need(ref == pin('apoly/' + filename) and ref in baseline['reviewed_frontier']['operator_dependencies'],
             'Only the unchanged reviewed435 frontend may be reused')
        raw = store.observe(ref)
        frontend_refs[filename] = ref  # Reuse the exact reviewed config-driven435 frontend.
    record_ref = put('atlas-deltas/theory436/reviewed-records-v1.json', dict(
        schema='ReviewedFrontierRecords-v1', records=records,
        mathematical_results=sum(r['record_kind']=='scoped-result' for r in records),
        pending_questions=sum(r['record_kind']=='pending-question' for r in records), automatic_promotions=0))
    math_admission = put('campaign-code/theory436/root/scoped-math-publication-admission-v1.json', dict(
        schema='ReviewedFrontierAdmission-v1', adjudicated_by='root', status='ADMITTED-SCOPED-WITH-GUARDS',
        root_decision=admission_ref, root_mathematics=a['mathematical_adjudication'], automatic_promotions=0,
        decisions=[dict(id=r['id'],record_sha256=digest(r),authority_class=r['authority_class'],
                        original_parent_closed=False) for r in records]))
    library = copy.deepcopy(store.checked(baseline['reviewed_frontier']['manifest']))
    library['previous_manifest'] = baseline['reviewed_frontier']['manifest']
    library['libraries'].append(dict(campaign='Theory436', records=record_ref, admission=math_admission))
    library_ref = put('atlas-deltas/theory436/reviewed-frontier-manifest-v1.json', library)
    overlay = store.checked(a['receiver_overlay'])
    need(overlay.get('schema') == 'ReviewedRecordQualificationOverlay-v1' and
         overlay.get('adjudicated_by') == 'root' and overlay.get('root_adjudicated') is True and
         overlay.get('automatic_promotions') == 0, 'Root qualification overlay required')
    old_quals = store.checked(baseline['reviewed_frontier']['current_receiver_qualifications'])
    old_ids = {q['record_id'] for q in old_quals['qualifications']}
    for inherited_overlay_ref in baseline['reviewed_frontier'].get('qualification_overlays', []):
        inherited_overlay = store.checked(inherited_overlay_ref)
        old_ids.update(q['record_id'] for q in inherited_overlay['qualifications'])
    overlay_ids = [q['record_id'] for q in overlay['qualifications']]
    need(len(set(overlay_ids)) == len(overlay_ids) and
         set(overlay['replaces_record_ids']) == set(overlay_ids) & old_ids, 'Wrong explicit qualification replacements')
    all_records = {r['id']:r for r in records}
    for inherited_library in library['libraries'][:-1]:
        for inherited in store.checked(inherited_library['records'])['records']:
            need(inherited['id'] not in all_records, 'Written record ID collision')
            all_records[inherited['id']] = inherited
    for row in overlay['qualifications']:
        need(row['record_id'] in all_records and row['historical_record_sha256'] == digest(all_records[row['record_id']]),
             'Overlay historical record hash differs')
        need(type(row.get('current_statement')) is str and row['current_statement'].strip() and
             type(row.get('current_guards')) is list and row['current_guards'] and
             row.get('native_execution') is False and row.get('automatic_promotions') == 0,
             'Invalid compact receiver qualification')
        for ref in row['evidence']:
            store.observe(ref)
    old_registry = store.checked(baseline['checked_source_services']['manifest'])
    old_service_admission = store.checked(baseline['checked_source_services']['admission'])
    need(len(all_records) - len(records) == 4333 and len(old_registry['services']) == 429,
         'Theory435 v2 inherited written/service counts changed')
    repaired = [r for r in old_registry['services'] if r['id'] == 't421-octic-marked-recipe-checked-v1']
    need(len(repaired) == 1 and repaired[0]['implementation']['path'] ==
         'campaign-code/theory435/publication/service-compatibility/octic_marked_recipe_service_v2.py',
         'The repaired421 contract must be inherited from Theory435 v2')
    all_services = old_registry['services'] + services
    need(len({r['id'] for r in all_services}) == len(all_services), 'Duplicate service ID')
    known_services = {r['id'] for r in all_services}
    for record in records:
        need(type(record.get('callable_services', [])) is list and
             set(record.get('callable_services', [])) <= known_services,
             'Written record names an unregistered callable service')
    registry = dict(old_registry, services=all_services, previous_registry=baseline['checked_source_services']['manifest'],
                    inherited_services=len(old_registry['services']), new_services=len(services),
                    current_authority_decision=admission_ref, root_adjudicated=True,
                    current_admission_status='ADMITTED-CHECKED-INSTANCES', root_admission_pending=False,
                    public_admission_performed=True, runtime_review_only=False)
    need(registry['services'][:429] == old_registry['services'], 'Inherited service contract rewritten')
    registry_ref = put('atlas-deltas/theory436/checked-source-services-v1.json', registry)
    service_admission = put('campaign-code/theory436/root/checked-service-admission-v1.json', dict(
        schema='CheckedSourceServiceAdmission-v1', adjudicated_by='root', status='ADMITTED-CHECKED-INSTANCES',
        registry=registry_ref, runtime_validation=a['runtime_review'], new_native_ports=0, automatic_promotions=0,
        decisions=old_service_admission['decisions'] + [dict(id=r['id'],record_sha256=digest(r),
            authority=r['authority'],root_admission=True) for r in services]))
    deltas = build_deltas(store, baseline, records, a, put, record_ref, math_admission, library_ref)
    source_ref = put('theory436-source-context-manifest-v1.json', dict(
        schema='Theory436SourceContext-v1', root_admission=admission_ref, actual_sources=a['source_context'],
        previous_source_context=baseline['current_source_context_manifest'], effort=a['effort'],
        campaign_lanes=a['campaign_lanes'], mirrors_read_only=True, automatic_promotions=0))
    works = []
    assigned = []
    for prefix,number,title in [('t436-k3-',43601,'Explicit K3 correspondence and Chow projector'),
                                 ('t436-octic-',43602,'An explicit nonplane octic cycle'),
                                 ('t436-curved-',43603,'Primitive cycles on the moving octic branch')]:
        rows = [r for r in records if r['id'].startswith(prefix)]
        need(rows, 'Missing paper work group')
        assigned.extend(r['id'] for r in rows)
        evidence = put(f'evidence/Theory436-work-{number}-v1.json',dict(
            schema='Theory436WorkEvidence-v1', work=number,title=title,
            records=[r['id'] for r in rows],root_admission=admission_ref,
            mathematical_adjudication=a['mathematical_adjudication'],reviews=a['independent_reviews'],
            evidence=[p for r in rows for p in r['evidence']],
            remaining_operands=[r['remaining_operand'] for r in rows],automatic_promotions=0))
        text = '# Work '+str(number)+': '+title+'\n\n'+'\n\n'.join(r['statement'] for r in rows)
        text += '\n\nEvidence, exact guards and retained residuals: ['+evidence['path']+']('+evidence['path']+').\n'
        works.append(put(f'work-{number}.md',text.encode(),True))
    need(set(assigned)=={r['id'] for r in records} and len(assigned)==len(records), 'Work grouping lost or duplicated records')
    work_manifest = put('theory436-work-evidence-manifest-v1.json',dict(
        schema='AppendOnlyWorkEvidenceManifest-v1',parent=pin(baseline['current_written_work_evidence_manifest']),
        works=works,records=record_ref,root_admission=admission_ref,automatic_promotions=0))
    config = copy.deepcopy(baseline)
    config.update(schema='Theory436CurrentSearch-v1', documentation_revision='theory436-v1',
        immutable_configuration='theory436-search-current-v1.json', immutable_manual='theory436-search-manual-v1.md',
        manual='theory436-search-manual-v1.md', previous_documentation_configuration=baseline_ref,
        status='Theory436 paper detour: reviewed mathematics; campaign closure is separate.',
        documentation_change=f'{len(records)} guarded written views and {len(services)} separately callable checks; zero native additions.',
        current_written_atlas=deltas['atlas'], current_written_grammar=deltas['grammar'],
        current_written_coordinates=deltas['coordinates'], current_source_context_manifest=source_ref,
        current_written_work_evidence_manifest=work_manifest['path'],
        root_publication_admission=admission_ref, current_root_adjudication=a['mathematical_adjudication'],
        current_paper_detour=a['detour_execution_scope'], recurrent_lanes=a['campaign_lanes'])
    reviewed = config['reviewed_frontier']
    reviewed.update(entrypoint='apoly/reviewed_frontier_qualified_435.py',
        combined_entrypoint='apoly/current_atlas_search_qualified_435.py',
        combined_operator=frontend_refs['current_atlas_search_qualified_435.py'], manifest=library_ref,
        qualification_overlays=reviewed.get('qualification_overlays',[])+[a['receiver_overlay']],
        required_qualification_record_ids=sorted(old_ids | set(overlay_ids)))
    dependencies = list(reviewed['operator_dependencies'])
    reviewed['operator_dependencies'] = list({p['path']:p for p in dependencies+list(frontend_refs.values())}.values())
    config['default_info_query_operator'] = frontend_refs['current_atlas_search_qualified_435.py']
    config['entrypoint_scope'] = 'Native417 routing retained; info/query use reviewed_frontier.combined_entrypoint with explicit436 overlays.'
    config['checked_source_services'].update(manifest=registry_ref, admission=service_admission,
                                           services=len(all_services), native_ports=0)
    config['policy_bound_native_search']['prepare'] = ('python3 '+config['policy_bound_native_search']['entrypoint']+
        ' prepare --directory SIBLING_DIRECTORY --config theory436-search-current-v1.json')
    need(all(config[k] == baseline[k] for k in ('data','runtime_revision','entrypoint')), 'Native backend changed')
    cfg_ref = put('theory436-search-current-v1.json', config)
    manual = store.observe(a['manual_input']).decode()
    total_records = len(all_records)
    for key, value in dict(new_records=len(records),new_services=len(services),
                           total_records=total_records,total_services=len(all_services)).items():
        manual = manual.replace('{'+key+'}',str(value))
    commands = {}
    get_rows = [next(r for r in records if r['id'].startswith(prefix))
                for prefix in ('t436-k3-', 't436-octic-', 't436-curved-')]
    commands['get_example_commands'] = '\n'.join(
        'python3 apoly/reviewed_frontier_qualified_435.py --config theory436-search-current-v1.json get ' + r['id']
        for r in get_rows)
    for key, field in (('execute_example_commands', 'positive'), ('execute_changed_commands', 'changed')):
        commands[key] = '\n'.join('python3 apoly/checked_source_service_context_429.py '
            '--config theory436-search-current-v1.json execute ' + r['id'] + ' --input ' + r[field]['path']
            for r in services)
    for key, value in commands.items():
        manual = manual.replace('{' + key + '}', value)
    manual_ref = put('theory436-search-manual-v1.md',manual.encode(),True)
    publication = put('theory436-scoped-math-publication-v1.json', dict(
        schema='Theory436ScopedPublication-v1', root_admission=admission_ref, records=record_ref,
        search_library=library_ref, checked_services=registry_ref, **deltas,
        new_written_records=len(records), cumulative_reviewed_records=total_records,
        new_checked_services=len(services), total_checked_services=len(all_services),
        new_native_rules=0, new_native_interfaces=0, automatic_promotions=0, campaign_closure_performed=False))
    stage_root = HERE/f'outputs-v{version}'
    rows = []
    for destination, raw in outputs.items():
        path = stage_root/destination
        path.parent.mkdir(parents=True,exist_ok=True)
        need(not path.exists() or path.read_bytes()==raw, 'Immutable stage conflict')
        path.write_bytes(raw)
        rows.append(dict(destination=destination, staged=pin(str(path.relative_to(ROOT))),
                         expected=content_pin(destination,raw), mutable=False))
    store.finish()
    report = dict(schema='Theory436StagedPublication-v1', root_admission=admission_ref,
        outputs=rows, configuration=cfg_ref, manual=manual_ref, publication=publication,
        input_pins=list(store.pins.values()), aliases_activated=False, installed=False,
        original_qualification_blob_unchanged=True, automatic_promotions=0)
    report_path = HERE/f'publication-stage-v{version}.json'
    need(not report_path.exists() or report_path.read_bytes()==encode(report), 'Stage report conflict')
    report_path.write_bytes(encode(report))
    return pin(str(report_path.relative_to(ROOT)))


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--admission',required=True)
    parser.add_argument('--version',type=int,required=True)
    args=parser.parse_args()
    print(json.dumps(stage(args.admission,args.version),indent=2))
