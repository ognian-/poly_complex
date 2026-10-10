"""Freeze inactive current metadata questions, or prepare after actual gates.

Draft mode never imports or activates a metadata index. Prepare mode also
remains query-free and requires actual closed owners/publication first.
"""
from pathlib import Path
import argparse
import runpy
import sys

sys.dont_write_bytecode = True
C = runpy.run_path(str(Path(__file__).with_name('current-watch-draft-common-v1.py')))
ROOT, OWN, OUTPUT = C['ROOT'], C['OWN'], C['OUTPUT']
read, pin, require, write = [C[n] for n in ('read', 'pin', 'require', 'write')]


def inventory(extra_packet=None):
    portfolio, science = read(C['PORTFOLIO']), read(C['SCIENCE'])
    require(portfolio['request_count'] == len(portfolio['requests']) == 293,
            'Original full293 question inventory missing')
    require(science['adjudicated_by'] == 'root' and science['component_count'] == len(science['components']) == 44,
            'Root44 scientific questions missing')
    requests = list(portfolio['requests'])
    used = {r['request_id'] for r in requests}
    for i, component in enumerate(science['components']):
        identity = component['slug']
        rid = 'science.' + identity
        require(rid not in used, 'Duplicate scientific request identity')
        used.add(rid)
        question = component['title'] + '. ' + component['metadata']['statement']
        requests.append(dict(request_id=rid, kind='science', identity=identity,
            query=question, full_prospective_question=question,
            full_context=C['record_ref'](pin(C['SCIENCE']), '/components/' + str(i), component),
            target_parent_ids=component['metadata'].get('affected_parent_ids', component.get('original_question_ids', [])),
            actual_query_executed=False, exact_original_parent_question=False,
            no_source_or_native_input_inference=True, limit_per_arm=4,
            native_checker_budget=0, automatic_promotions=0))
    extra_ref = None
    if extra_packet:
        extra_ref = pin(extra_packet)
        packet = read(extra_packet)
        require(packet.get('schema') == 'Theory368OptionalCurrentMetadataQuestions-v1' and
                packet.get('adjudicated_by') == 'root' and packet.get('metadata_queries_only') is True and
                packet.get('automatic_promotions') == 0 and
                1 <= len(packet.get('requests', [])) <= 3,
                'Optional surprise queries need an exact reviewed packet, at most3')
        for row in packet['requests']:
            require(row.get('kind') == 'optional-extra' and row.get('automatic_promotions') == 0 and
                    row.get('native_checker_budget') == 0 and row.get('limit_per_arm') == 4 and
                    row.get('global_promotion_claimed') is False and
                    isinstance(row.get('query'), str) and row['query'].strip() and
                    row.get('request_id') not in used, 'Malformed/duplicate optional metadata question')
            C['verify_record'](row['full_context'])
            used.add(row['request_id'])
            requests.append(row)
    require(len(used) == len(requests) and 337 <= len(requests) <= 340, 'Incorrect actual planned question count')
    allowed_kinds={r['kind'] for r in portfolio['requests']}|{'science','optional-extra'}
    for row in requests:
        require(row['kind'] in allowed_kinds and all(ch.isalnum() or ch in '.-_' for ch in row['kind']) and
                all(ch.isalnum() or ch in '.-_' for ch in row['identity']), 'Unsafe output identity')
    #Only canonical question/ref mapping is reused; no Source/index activation.
    finalizer = runpy.run_path(str(C['FINALIZER']))
    scientific = finalizer['scientific_bindings'](finalizer['baseline']())
    aliases = {r['request_id']: [r['request_id']] for r in portfolio['requests']}
    for fid, refs in scientific.items():
        aliases['facet.' + fid] = ['science.' + science['components'][int(r['json_pointer'].rsplit('/', 1)[1])]['slug'] for r in refs]
    require(len(aliases) == 335 and sum(len(v) for k, v in aliases.items() if k.startswith('facet.t368-')) == 44,
            'Logical42/scientific44 alias map incomplete')
    return dict(schema='Theory368PostpublicationMetadataQuestionInventory-v1', automatic_promotions=0,
        original_portfolio=pin(C['PORTFOLIO']), root_scientific_adjudication=pin(C['SCIENCE']),
        original_request_count=293, root_scientific_request_count=44,
        optional_packet=extra_ref, optional_request_count=len(requests) - 337,
        planned_total_request_count=len(requests), actual_executed_queries=0,
        logical_metadata_query_bindings=aliases, requests=requests,
        full_contexts_preserved=True, no_global_promotion=True, all_broader_parents_pending=True)


def prepare_routes(requests):
    #Explicitly authorized precreation, before any current live owner opens.
    kinds = {r['kind'] for r in requests} | {'science', 'optional-extra'}
    for kind in sorted(kinds):
        (OUTPUT / 'queries' / kind).mkdir(parents=True, exist_ok=True)
    require(not (OUTPUT / 'freeze.json').exists() and not (OUTPUT / 'receipt.json').exists() and
            not (OUTPUT / 'failure.json').exists(), 'Output route already occupied; preserve earlier execution')


def draft(tag, extra_packet=None):
    deck = inventory(extra_packet)
    prepare_routes(deck['requests'])
    dp = write('current-watch-draft-inventory-' + tag + '.json', deck)
    spec = write('current-watch-draft-public-definitions-' + tag + '.json', C['definition_spec']())
    inp = write('current-watch-draft-UNEXECUTED-input-' + tag + '.json', dict(
        schema='Theory368PostpublicationMetadataInputs-v1', adjudicated_by=None, automatic_promotions=0,
        actual_receipts_verified_for_preparation=False, old_complete_Source293=None,
        configuration=None, root_scientific_adjudication=pin(C['SCIENCE']), publication=None,
        installed_search=None, closed_current_operator=None,
        expected_complete_metadata_index_digest=None, existing_closed_warm_cache=None,
        optional_extra_questions_packet=deck['optional_packet'],
        execution_status='UNEXECUTED', actual_queries_executed=0))
    result = write('current-watch-draft-inactive-plan-' + tag + '.json', dict(
        schema='Theory368InactivePostpublicationMetadataPlan-v1', automatic_promotions=0,
        status='UNEXECUTED', inventory=dp, public_definition_spec=spec, required_actual_inputs=inp,
        output_root=str(OUTPUT.relative_to(ROOT)), planned_queries=len(deck['requests']),
        complete_old293_closed_receipt_mandatory=True, current_owner_must_close_first=True,
        cache_build_or_adoption_allowed=False, index_activation_authorized=False,
        Source_imports=0, Source_instances=0, metadata_queries=0, global_or_mirror_writes=0))
    print(dict(status='UNEXECUTED', plan=result, output_routes_precreated=True))


def prepare(inputs_path, tag):
    inputs = read(inputs_path)
    #All actual prerequisites are checked before AST activation/index imports.
    cfg, warm = C['gate_inputs'](inputs)
    packet = inputs.get('optional_extra_questions_packet')
    if packet:
        C['verify'](packet)
    deck = inventory(packet['path'] if packet else None)
    require(all((OUTPUT / 'queries' / r['kind']).is_dir() for r in deck['requests']) and
            not (OUTPUT / 'freeze.json').exists(), 'Routes must already be prepared before current-owner initialization')
    inventory_pin = write('current-watch-draft-inventory-' + tag + '.json', deck)
    spec_pin = write('current-watch-draft-public-definitions-' + tag + '.json', C['definition_spec']())
    canonical_pins = C['data_graph'](cfg)
    family = read(C['FAMILIES'])
    require(family.get('adjudicated_by') == 'root' and family.get('automatic_promotions') == 0,
            'Current display-family map is not root reviewed')
    plan = dict(schema='Theory368PostpublicationMetadataExecutionPlan-v1', automatic_promotions=0,
        status='PREPARED-NOT-RUN', actual_inputs=pin(inputs_path), inventory=inventory_pin,
        public_definition_spec=spec_pin, configuration=inputs['configuration'],
        actual_backend=cfg['backend'], root_scientific_adjudication=pin(C['SCIENCE']),
        publication=inputs['publication'], installed_search=inputs['installed_search'],
        closed_current_operator=inputs['closed_current_operator'], old_complete_Source293=inputs['old_complete_Source293'],
        expected_complete_metadata_index_digest=inputs['expected_complete_metadata_index_digest'],
        existing_closed_warm_cache=warm, canonical_data_pins=canonical_pins,
        family_map=pin(C['FAMILIES']), output_root=str(OUTPUT.relative_to(ROOT)),
        total_request_count=len(deck['requests']), query_limit=340, display_cap=4, native_checker_budget=0,
        code_pins=[pin(__file__), pin(OWN / 'current-watch-draft-common-v1.py'),
                   pin(OWN / 'current-watch-draft-run-v1.py'), pin(C['FINALIZER'])],
        no_Source_or_owner_import=True, no_index_cache_build_or_adoption=True,
        source_proximity_promotes_nothing=True, activation_authorized=False)
    pp = write('current-watch-draft-execution-plan-' + tag + '.json', plan)
    ready = write('current-watch-draft-ready-template-' + tag + '.json', dict(
        schema='Theory368PostpublicationMetadataReady-v1', automatic_promotions=0,
        authorized_by=None, root_reviewed=False, exact_function_AST_closure_reviewed=False,
        current_closed_owner_and_cache_witnesses_reviewed=False, arm_execution_authorized=False,
        plan=pp, runner=pin(OWN / 'current-watch-draft-run-v1.py')))
    print(dict(status='PREPARED-NOT-RUN', plan=pp, unsealed_ready=ready))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--draft', action='store_true')
    group.add_argument('--prepare', metavar='ACTUAL_INPUT')
    parser.add_argument('--extra-packet')
    parser.add_argument('--tag', default='v1')
    args = parser.parse_args()
    try:
        require(all(ch.isalnum() or ch in '-_' for ch in args.tag), 'Unsafe draft tag')
        draft(args.tag, args.extra_packet) if args.draft else prepare(args.prepare, args.tag)
    except (ValueError, KeyError, FileNotFoundError) as exc:
        print('FAIL-STOP: ' + str(exc), file=sys.stderr)
        raise SystemExit(2)
