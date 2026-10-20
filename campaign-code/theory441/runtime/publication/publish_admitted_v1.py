"""Stage root-admitted Theory441 deltas over final440; never install or activate."""
from pathlib import Path
from hashlib import sha256
import argparse
import copy
import json
from atlas_delta_v1 import build as build_deltas

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent


def need(value, message):
    if not value:
        raise ValueError(message)


def zero(value):
    return type(value) is int and value == 0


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
        need(type(ref) is dict and set(ref) == {'path','bytes','sha256'} and
             type(ref['bytes']) is int and ref['bytes'] >= 0 and
             type(ref['sha256']) is str and len(ref['sha256']) == 64 and
             pin(ref['path']) == ref, 'Changed publication input')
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
    need(a.get('schema') == 'Theory441PublicationAdmission-v1' and a.get('adjudicated_by') == 'root'
         and a.get('root_adjudicated') is True and zero(a.get('automatic_promotions')),
         'Explicit root publication admission required')
    need(a['implementation'] == pin(str(Path(__file__).relative_to(ROOT))), 'Changed publisher')
    store.observe(a['implementation'])
    store.observe(a['detour_execution_scope'])
    required_dependencies = {'campaign-code/theory441/runtime/publication/atlas_delta_v1.py',
        'apoly/federated_atlas.py','apoly/theory253_global_index.py'}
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
    baseline_ref = pin('theory440-search-current-v2.json')
    need(a['baseline_configuration'] == baseline_ref and baseline_ref['sha256'] ==
         '250a0253661010d48320edac1ce07f57e032ae761cdfee64583d8119f361726a', 'Wrong or changed final Theory440 baseline')
    baseline = store.checked(baseline_ref)
    # Reuse the admitted439v2 runtime without preparing another filesystem view.
    # The unchanged440 wrapper reads current reviewed metadata from the supplied configuration.
    runtime_ref = baseline_ref
    runtime = baseline
    policy_ref = baseline['current_native_policy_admission']
    need(a['native_policy_admission'] == policy_ref, 'Inherited live-policy admission changed')
    policy = store.checked(policy_ref)
    need(policy['schema'] == 'Theory438NativePolicyMigrationRootAdmission-v1' and
         policy['status'] == 'ADMITTED-POLICY-MIGRATION' and policy['root_adjudicated'] is True and
         policy['adjudicated_by'] == 'root' and zero(policy['automatic_promotions']) and
         zero(policy['native_rule_additions']) and zero(policy['native_interface_additions']),
         'Unadmitted inherited policy route')
    for key in ('current_policy', 'wrapper', 'validator', 'independent_review'):
        store.observe(policy[key])
    metadata_ref = baseline['current_native_policy_metadata_admission']
    store.observe(metadata_ref)
    preparation_ref = a['runtime_preparation_admission']
    preparation = store.checked(preparation_ref)
    helper_ref = pin('campaign-code/theory440/runtime/split_route_v1.py')
    inherited_route = baseline['runtime_overlay440']
    need(preparation_ref == baseline['current_runtime_preparation_admission'] and
         preparation_ref == inherited_route['admission'] and helper_ref == inherited_route['implementation'],
         'Exact inherited440 runtime route and admission required')
    need(preparation['schema'] == 'Theory440RuntimeOverlayAdmission-v1' and
         preparation['root_adjudicated'] is True and preparation['adjudicated_by'] == 'root' and
         preparation['status'] == 'ADMITTED-UNCHANGED-NATIVE-AND-REVIEWED-OVERLAY' and
         zero(preparation['automatic_promotions']) and
         preparation['baseline_configuration'] == inherited_route['baseline_configuration'] and
         preparation['implementation'] == helper_ref and
         preparation['native_contracts_unchanged'] is True and
         preparation['new_filesystem_view_required'] is False,
         'Root-admitted no-copy runtime overlay required')
    store.observe(helper_ref)
    store.observe(preparation['independent_review'])
    for ref in preparation['dependencies']:
        store.observe(ref)
    required_runtime_dependencies = {policy['current_policy']['path'], policy['wrapper']['path'],
        policy['validator']['path'], baseline['policy_bound_native_search']['readonly_intake_caches']['path'],
        'apoly/reviewed_frontier_qualified_435.py','apoly/checked_source_service_context_429.py'}
    need(required_runtime_dependencies <= {r['path'] for r in preparation['dependencies']},
         'Missing exact inherited overlay dependencies')
    changed_policy_keys = {'native_principal_product_extension', 'native_recorder_continuation_extension',
        'native_recorder_principal_extension', 'policy_bound_native_search', 'theory438_policy_migration'}
    for key in changed_policy_keys - {'theory438_policy_migration', 'policy_bound_native_search'}:
        store.observe(baseline[key]['admission'])
    need(baseline['policy_bound_native_search']['native_rules'] == 436 and
         baseline['policy_bound_native_search']['native_interfaces'] == 443,
         'Inherited native union changed')
    for key in ('current_written_atlas','current_written_grammar','current_written_coordinates'):
        store.observe(baseline[key])
    selected = store.checked(a['selected_records'])
    records = selected['records']
    need(selected.get('root_adjudicated') is True and zero(selected.get('automatic_promotions')) and
         type(a['expected_records']) is int and
         len(records) == a['expected_records'] and
         1 <= len(records) <= 12 and len({r['id'] for r in records}) == len(records), 'Invalid admitted record selection')
    for row in records:
        need(row['root_adjudicated'] is True and row['full_parent_closed'] is False and
             row['semantic_executable'] is False and zero(row['native_ports']) and
             zero(row['automatic_promotions']) and row['record_kind'] in ('scoped-result','pending-question'),
             'Written record authority boundary changed')
        for field in ('id','statement','actual_receiver','authority_class','remaining_operand','next_exact_test','canonical_family'):
            need(type(row.get(field)) is str and row[field].strip(), 'Missing record '+field)
        for field in ('parents','guards','evidence'):
            need(isinstance(row.get(field), list) and row[field], 'Missing record '+field)
        families = {
            'paper-detour-k3-explicit-nikulin-abelian-bridge': 't435-k3-paper-family',
            'paper-detour-octic-orbit-lattice-marking': 't435-octic-paper-family',
            'paper-detour-curved-octic-integral-descent-extension': 't435-moving-paper-family'}
        need(len(row['parents']) == 2 and set(row['parents']) ==
             {'hodge-kuga-satake-tensor','compiler-definable-algebraization'},
             'Written atlas question parents differ from inherited actual routing')
        paper_ids = row.get('paper_commitment_ids')
        primary = row.get('paper_commitment_id')
        need(type(paper_ids) is list and paper_ids and len(paper_ids) == len(set(paper_ids)) and
             set(paper_ids) <= set(families) and primary in paper_ids,
             'Missing precise active paper commitment routing')
        need(row['canonical_family'] == families[primary], 'Wrong ancestral435 family')
        for ref in row['evidence']:
            store.observe(ref)
    service_document = store.checked(a['selected_services'])
    services = service_document['services']
    need(service_document.get('root_adjudicated') is True and zero(service_document.get('automatic_promotions')) and
         type(a['expected_new_services']) is int and
         len(services) == a['expected_new_services']
         and len(services) <= 4, 'Invalid service selection')
    if services:
        service_dependencies = {r['implementation']['path'] for r in services}
        need(service_dependencies <= {p['path'] for p in a['implementation_dependencies']},
             'Missing exact new-service implementation pins')
    for row in services:
        need(row.get('root_adjudicated') is True, 'Service row requires explicit root admission')
        need(row['native_source_port'] is False and row['native_composable'] is False and
             zero(row['automatic_promotions']), 'Service claims native authority')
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
    record_ref = put('atlas-deltas/theory441/reviewed-records-v1.json', dict(
        schema='ReviewedFrontierRecords-v1', records=records,
        mathematical_results=sum(r['record_kind']=='scoped-result' for r in records),
        pending_questions=sum(r['record_kind']=='pending-question' for r in records), automatic_promotions=0))
    math_admission = put('campaign-code/theory441/root/scoped-math-publication-admission-v1.json', dict(
        schema='ReviewedFrontierAdmission-v1', adjudicated_by='root', status='ADMITTED-SCOPED-WITH-GUARDS',
        root_decision=admission_ref, root_mathematics=a['mathematical_adjudication'], automatic_promotions=0,
        decisions=[dict(id=r['id'],record_sha256=digest(r),authority_class=r['authority_class'],
                        original_parent_closed=False) for r in records]))
    library = copy.deepcopy(store.checked(baseline['reviewed_frontier']['manifest']))
    library['previous_manifest'] = baseline['reviewed_frontier']['manifest']
    library['libraries'].append(dict(campaign='Theory441', records=record_ref, admission=math_admission))
    library_ref = put('atlas-deltas/theory441/reviewed-frontier-manifest-v1.json', library)
    overlay = store.checked(a['receiver_overlay'])
    need(overlay.get('schema') == 'ReviewedRecordQualificationOverlay-v1' and
         overlay.get('adjudicated_by') == 'root' and overlay.get('root_adjudicated') is True and
         zero(overlay.get('automatic_promotions')), 'Root qualification overlay required')
    old_quals = store.checked(baseline['reviewed_frontier']['current_receiver_qualifications'])
    old_effective = {q['record_id']:q for q in old_quals['qualifications']}
    old_ids = set(old_effective)
    for inherited_overlay_ref in baseline['reviewed_frontier'].get('qualification_overlays', []):
        inherited_overlay = store.checked(inherited_overlay_ref)
        old_effective.update((q['record_id'],q) for q in inherited_overlay['qualifications'])
        old_ids.update(old_effective)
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
             row.get('native_execution') is False and zero(row.get('automatic_promotions')),
             'Invalid compact receiver qualification')
        previous = old_effective.get(row['record_id'], all_records[row['record_id']])
        need(row.get('inherited_qualification_context') == previous,
             'Qualification omitted complete previous row context')
        prior_guards = set(previous.get('current_guards', previous.get('guards', [])))
        changes = row.get('superseded_guard_refinements', [])
        need(type(changes) is list and len({c['previous_guard'] for c in changes}) == len(changes),
             'Duplicate or malformed guard supersession')
        retired = set()
        for change in changes:
            need(set(change) == {'previous_guard','current_guard','reason','evidence'} and
                 change['previous_guard'] in prior_guards and
                 change['previous_guard'] not in row['current_guards'] and
                 change['current_guard'] in row['current_guards'] and
                 type(change['reason']) is str and change['reason'].strip() and
                 type(change['evidence']) is list and change['evidence'],
                 'Unjustified or contradictory guard supersession')
            for ref in change['evidence']:
                store.observe(ref)
                need(ref in row['evidence'], 'Supersession evidence absent from active row')
            retired.add(change['previous_guard'])
        need(prior_guards <= set(row['current_guards']) | retired,
             'Qualification dropped an active inherited guard')
        need(all(ref in row['evidence'] for ref in previous.get('evidence', [])),
             'Qualification dropped active inherited evidence')
        prior_statement = previous.get('current_statement', previous.get('statement'))
        need(prior_statement in row['current_statement'], 'Qualification erased previous construction')
        for field in ('current_remaining_operand', 'current_next_exact_test'):
            need(type(row.get(field)) is str and row[field].strip(), 'Missing current qualification '+field)
        for field in ('current_actual_receiver','current_original_receiver','current_local_status',
                      'completed_local_bindings','inherited_guard_context'):
            if field in previous:
                need(row.get(field) == previous[field], 'Whole-row qualification dropped '+field)
        for ref in row['evidence']:
            store.observe(ref)
    old_registry = store.checked(baseline['checked_source_services']['manifest'])
    old_service_admission = store.checked(baseline['checked_source_services']['admission'])
    need(len(all_records) - len(records) == 4380 and len(old_registry['services']) == 445,
         'Theory440 inherited written/service counts changed')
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
    need(registry['services'][:445] == old_registry['services'], 'Inherited service contract rewritten')
    registry_ref = put('atlas-deltas/theory441/checked-source-services-v1.json', registry)
    service_admission = put('campaign-code/theory441/root/checked-service-admission-v1.json', dict(
        schema='CheckedSourceServiceAdmission-v1', adjudicated_by='root', status='ADMITTED-CHECKED-INSTANCES',
        registry=registry_ref, runtime_validation=a['runtime_review'], new_native_ports=0, automatic_promotions=0,
        decisions=old_service_admission['decisions'] + [dict(id=r['id'],record_sha256=digest(r),
            authority=r['authority'],root_admission=True) for r in services]))
    deltas = build_deltas(store, baseline, records, a, put, record_ref, math_admission, library_ref)
    source_ref = put('theory441-source-context-manifest-v1.json', dict(
        schema='Theory441SourceContext-v1', root_admission=admission_ref, actual_sources=a['source_context'],
        previous_source_context=baseline['current_source_context_manifest'], effort=a['effort'],
        campaign_lanes=a['campaign_lanes'], mirrors_read_only=True, automatic_promotions=0))
    works = []
    assigned = []
    for prefix,number,title in [('t441-k3-',44101,'Actual K3 integral quotient and model comparison'),
                                 ('t441-octic-',44102,'Octic integral orbit and descent comparisons'),
                                 (('t441-moving-', 't441-curved-'),44103,'Moving integral periods and retained-cover descent')]:
        rows = [r for r in records if r['id'].startswith(prefix)]
        if not rows:
            continue
        assigned.extend(r['id'] for r in rows)
        evidence = put(f'evidence/Theory441-work-{number}-v1.json',dict(
            schema='Theory441WorkEvidence-v1', work=number,title=title,
            records=[r['id'] for r in rows],root_admission=admission_ref,
            mathematical_adjudication=a['mathematical_adjudication'],reviews=a['independent_reviews'],
            evidence=[p for r in rows for p in r['evidence']],
            remaining_operands=[r['remaining_operand'] for r in rows],automatic_promotions=0))
        text = '# Work '+str(number)+': '+title+'\n\n'+'\n\n'.join(r['statement'] for r in rows)
        text += '\n\nEvidence, exact guards and retained residuals: ['+evidence['path']+']('+evidence['path']+').\n'
        works.append(put(f'work-{number}.md',text.encode(),True))
    need(set(assigned)=={r['id'] for r in records} and len(assigned)==len(records), 'Work grouping lost or duplicated records')
    work_manifest = put('theory441-work-evidence-manifest-v1.json',dict(
        schema='AppendOnlyWorkEvidenceManifest-v1',parent=pin(baseline['current_written_work_evidence_manifest']),
        works=works,records=record_ref,root_admission=admission_ref,automatic_promotions=0))
    config = copy.deepcopy(runtime)
    config.update(schema='Theory441CurrentSearch-v1', documentation_revision='theory441-v1',
        immutable_configuration='theory441-search-current-v1.json', immutable_manual='theory441-search-manual-v1.md',
        manual='theory441-search-manual-v1.md', previous_documentation_configuration=baseline_ref, runtime_configuration_template=runtime_ref,
        current_native_policy_admission=policy_ref, current_native_policy_metadata_admission=metadata_ref,
        current_runtime_preparation_admission=preparation_ref,
        status='Theory441 paper detour: reviewed mathematics; campaign closure is separate.',
        documentation_change=f'{len(records)} guarded written views and {len(services)} separately callable checks; zero native additions.',
        current_written_atlas=deltas['atlas'], current_written_grammar=deltas['grammar'],
        current_written_coordinates=deltas['coordinates'], current_source_context_manifest=source_ref,
        current_written_work_evidence_manifest=work_manifest['path'],
        root_publication_admission=admission_ref, current_root_adjudication=a['mathematical_adjudication'],
        current_paper_detour=a['detour_execution_scope'], recurrent_lanes=a['campaign_lanes'])
    config['previous_runtime_validation'] = baseline.get('current_runtime_validation')
    config['current_runtime_validation'] = None
    config['current_configuration_verification_pending'] = True
    reviewed = config['reviewed_frontier']
    reviewed.update(entrypoint='apoly/reviewed_frontier_qualified_435.py',
        combined_entrypoint='apoly/current_atlas_search_qualified_435.py',
        combined_operator=frontend_refs['current_atlas_search_qualified_435.py'], manifest=library_ref,
        qualification_overlays=reviewed.get('qualification_overlays',[])+[a['receiver_overlay']],
        required_qualification_record_ids=sorted(old_ids | set(overlay_ids)))
    dependencies = list(reviewed['operator_dependencies'])
    reviewed['operator_dependencies'] = list({p['path']:p for p in dependencies+list(frontend_refs.values())}.values())
    config['default_info_query_operator'] = frontend_refs['current_atlas_search_qualified_435.py']
    config['entrypoint_scope'] = 'Inherited admitted438 live-policy route retains Native417 contracts; info/query use unchanged reviewed435 frontends with explicit441 overlays.'
    config['checked_source_services'].update(manifest=registry_ref, admission=service_admission,
                                           services=len(all_services), native_ports=0)
    # The440wrapper already routes arbitrary checked currentmetadata over exact439native.
    config['runtime_overlay440'] = copy.deepcopy(inherited_route)
    need(config['runtime_overlay440'] == baseline['runtime_overlay440'],
         'Inherited440route metadata/admission must remain literal')
    config['default_info_query_operator'] = helper_ref
    config['entrypoint_scope'] = ('Theory441 split route: inherited native/Source commands use exact439v2 '
        'configuration in its verified sibling; reviewed435 retrieval and separately callable429 services '
        'use441 metadata in the live root. No new filesystem view or native contracts.')
    config['runtime_overlay_command'] = ('python3 '+helper_ref['path']+
        ' run --config theory441-search-current-v1.json --directory /home/ogi-agent/github/poly_complex-theory439-independent-v2 -- COMMAND')
    need(config['policy_bound_native_search'] == baseline['policy_bound_native_search'],
         'Inherited policy route must remain byte-for-byte structurally equal')
    need(all(config[k] == baseline[k] for k in ('data','runtime_revision','entrypoint')), 'Native backend changed')
    for key in changed_policy_keys - {'policy_bound_native_search'}:
        need(config[key] == runtime[key], 'Admitted policy component changed')
    need({k:v for k,v in config['policy_bound_native_search'].items() if k not in ('prepare', 'run', 'preparation_helper')} ==
         {k:v for k,v in runtime['policy_bound_native_search'].items() if k not in ('prepare', 'run', 'preparation_helper')},
         'Admitted policy route changed')
    cfg_ref = put('theory441-search-current-v1.json', config)
    manual = store.observe(a['manual_input']).decode()
    total_records = len(all_records)
    for key, value in dict(new_records=len(records),new_services=len(services),
                           total_records=total_records,total_services=len(all_services)).items():
        manual = manual.replace('{'+key+'}',str(value))
    commands = {}
    get_rows = [next(r for r in records if r['id'].startswith(prefix))
                for prefix in ('t441-k3-', 't441-octic-', ('t441-moving-', 't441-curved-'))
                if any(r['id'].startswith(prefix) for r in records)]
    commands['get_example_commands'] = '\n'.join(
        'python3 apoly/reviewed_frontier_qualified_435.py --config theory441-search-current-v1.json get ' + r['id']
        for r in get_rows)
    for key, field in (('execute_example_commands', 'positive'), ('execute_changed_commands', 'changed')):
        commands[key] = '\n'.join('python3 apoly/checked_source_service_context_429.py '
            '--config theory441-search-current-v1.json execute ' + r['id'] + ' --input ' + r[field]['path']
            for r in services)
    for key, value in commands.items():
        manual = manual.replace('{' + key + '}', value)
    manual_ref = put('theory441-search-manual-v1.md',manual.encode(),True)
    publication = put('theory441-scoped-math-publication-v1.json', dict(
        schema='Theory441ScopedPublication-v1', root_admission=admission_ref, records=record_ref,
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
    report = dict(schema='Theory441StagedPublication-v1', root_admission=admission_ref,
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
