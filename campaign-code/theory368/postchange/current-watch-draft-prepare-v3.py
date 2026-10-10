"""Freeze inactive current metadata questions, or prepare after actual gates.

Draft mode never imports or activates a metadata index. Prepare mode also
remains query-free and requires actual closed owners/publication first.
"""
from pathlib import Path
import argparse
import runpy
import sys

sys.dont_write_bytecode = True
C = runpy.run_path(str(Path(__file__).with_name('current-watch-draft-common-v2.py')))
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
    supplement_binding_count, supplement_directions = 0, []
    if extra_packet:
        extra_ref = pin(extra_packet)
        packet = read(extra_packet)
        require(packet.get('schema') == 'Theory368AdditionalCurrentMetadataPortfolio-v2' and
                packet.get('adjudicated_by') == 'root' and packet.get('metadata_queries_only') is True and
                packet.get('automatic_promotions') == 0 and packet.get('actual_queries_executed') == 0 and packet.get('root_query_portfolio_reviewed') is True,
                'Additional metadata queries need an exact root-reviewed inactive portfolio')
        descriptor = C['pinned'](packet['descriptor'])
        review = C['pinned'](packet['root_supplement_adjudication'])
        questions = descriptor.get('questions', [])
        require(descriptor.get('schema') == 'Theory368SourceReopeningDescriptor-v2' and
                descriptor.get('inactive_template') is False and 1 <= len(questions) <= 4 and
                review.get('schema') == 'Theory368SupplementRootAdjudication-v2' and
                review.get('adjudicated_by') == 'root' and review.get('automatic_promotions') == 0 and
                review.get('descriptor') == packet['descriptor'],
                'Additional queries must bind the actual reviewed four-or-fewer directions')
        ascii_digest = lambda value: C['sha256'](C['json'].dumps(value, sort_keys=True,
            separators=(',', ':'), ensure_ascii=True).encode()).hexdigest()
        require(review.get('accepted_question_ids') == [q['id'] for q in questions] and
                review.get('accepted_question_digests') == {q['id']: ascii_digest(q) for q in questions},
                'Additional question payloads lack exact root adjudication')
        expected = {}
        for qi, question in enumerate(questions):
            qid = question['id']
            supplement_directions.append(qid)
            key = 'supplement.' + qid
            expected[key] = dict(kind='supplement', identity=qid,
                full_context=C['record_ref'](packet['descriptor'], '/questions/' + str(qi), question),
                target_parent_ids=[b['commitment_id'] for b in question['parent_bindings']],
                direction_id=qid, parent_binding=False, query=question['question'],
                full_prospective_question=question['question'])
            for bi, binding in enumerate(question['parent_bindings']):
                bid = qid + '.' + binding['commitment_id']
                expected['supplement-binding.' + bid] = dict(kind='supplement-binding', identity=bid,
                    full_context=C['record_ref'](packet['descriptor'], '/questions/' + str(qi) + '/parent_bindings/' + str(bi), binding),
                    target_parent_ids=[binding['commitment_id']], direction_id=qid, parent_binding=True,
                    query=binding['original_question'] + ' ' + binding['receiver_interpretation'] + ' ' + binding['next_probe'],
                    full_prospective_question=binding['original_question'])
                supplement_binding_count += 1
        require(packet.get('request_count') == len(packet.get('requests', [])) == len(expected) and
                packet.get('direction_count') == len(questions) and
                packet.get('bound_parent_query_count') == supplement_binding_count and
                {r['request_id'] for r in packet['requests']} == set(expected),
                'Every additional direction and parent binding needs exactly one query')
        for row in packet['requests']:
            require(row.get('automatic_promotions') == 0 and row.get('native_checker_budget') == 0 and
                    row.get('limit_per_arm') == 4 and row.get('global_promotion_claimed') is False and
                    row.get('actual_query_executed') is False and isinstance(row.get('query'), str) and
                    row['query'].strip() and row.get('request_id') not in used,
                    'Malformed/duplicate additional metadata question')
            require(all(row.get(k) == v for k, v in expected[row['request_id']].items()),
                    'Additional query lost its exact direction or parent binding')
            C['verify_record'](row['full_context'])
            used.add(row['request_id'])
            requests.append(row)
    require(len(used) == len(requests) == len(portfolio['requests']) + len(science['components']) +
            (len(read(extra_packet)['requests']) if extra_packet else 0),
            'Incorrect dynamically derived complete question count')
    allowed_kinds={r['kind'] for r in portfolio['requests']}|{'science','supplement','supplement-binding'}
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
    additional_aliases = {r['request_id']: [r['request_id']] for r in requests if r['kind'] in {'supplement', 'supplement-binding'}}
    return dict(schema='Theory368PostpublicationMetadataQuestionInventory-v1', automatic_promotions=0,
        original_portfolio=pin(C['PORTFOLIO']), root_scientific_adjudication=pin(C['SCIENCE']),
        original_request_count=293, root_scientific_request_count=44,
        additional_metadata_portfolio=extra_ref, additional_request_count=len(requests) - len(portfolio['requests']) - len(science['components']),
        supplement_direction_ids=supplement_directions, supplement_bound_parent_query_count=supplement_binding_count,
        planned_total_request_count=len(requests), actual_executed_queries=0,
        logical_metadata_query_bindings=aliases, additional_metadata_query_bindings=additional_aliases, requests=requests,
        full_contexts_preserved=True, no_global_promotion=True, all_broader_parents_pending=True)


def draft_additional_portfolio(descriptor_path, root_review_path, tag):
    #Data-only deterministic query projection. Root must review and seal the
    #result separately; this template itself cannot enter the actual watch.
    descriptor_pin, review_pin = pin(descriptor_path), pin(root_review_path)
    descriptor, review = read(descriptor_path), read(root_review_path)
    require(descriptor.get('schema') == 'Theory368SourceReopeningDescriptor-v2' and
            descriptor.get('inactive_template') is False and 1 <= len(descriptor.get('questions', [])) <= 4,
            'Actual populated supplement descriptor required')
    require(review.get('adjudicated_by') == 'root' and review.get('descriptor') == descriptor_pin,
            'Actual root supplement review must bind the descriptor')
    requests = []
    bindings = 0
    for qi, question in enumerate(descriptor['questions']):
        qid = question['id']
        requests.append(dict(request_id='supplement.' + qid, kind='supplement', identity=qid,
            query=question['question'], full_prospective_question=question['question'],
            full_context=C['record_ref'](descriptor_pin, '/questions/' + str(qi), question),
            target_parent_ids=[b['commitment_id'] for b in question['parent_bindings']],
            direction_id=qid, parent_binding=False, automatic_promotions=0,
            native_checker_budget=0, limit_per_arm=4, global_promotion_claimed=False,
            actual_query_executed=False))
        for bi, binding in enumerate(question['parent_bindings']):
            identity = qid + '.' + binding['commitment_id']
            requests.append(dict(request_id='supplement-binding.' + identity, kind='supplement-binding', identity=identity,
                query=binding['original_question'] + ' ' + binding['receiver_interpretation'] + ' ' + binding['next_probe'],
                full_prospective_question=binding['original_question'],
                full_context=C['record_ref'](descriptor_pin, '/questions/' + str(qi) + '/parent_bindings/' + str(bi), binding),
                target_parent_ids=[binding['commitment_id']], direction_id=qid, parent_binding=True,
                automatic_promotions=0, native_checker_budget=0, limit_per_arm=4,
                global_promotion_claimed=False, actual_query_executed=False))
            bindings += 1
    result = write('current-watch-draft-additional-portfolio-UNREVIEWED-' + tag + '.json', dict(
        schema='Theory368AdditionalCurrentMetadataPortfolio-v2', adjudicated_by=None,
        root_query_portfolio_reviewed=False, automatic_promotions=0, metadata_queries_only=True,
        actual_queries_executed=0, descriptor=descriptor_pin, root_supplement_adjudication=review_pin,
        request_count=len(requests), direction_count=len(descriptor['questions']),
        bound_parent_query_count=bindings, requests=requests,
        query_recipe='literal direction question; each binding original question + receiver interpretation + next probe',
        no_Source_or_native_construction_inferred=True, mathematical_promotions=0))
    print(dict(status='UNREVIEWED-NOT-EXECUTABLE', additional_portfolio=result))


def prepare_routes(requests):
    #Explicitly authorized precreation, before any current live owner opens.
    kinds = {r['kind'] for r in requests} | {'science', 'supplement', 'supplement-binding'}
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
        additional_metadata_portfolio=deck['additional_metadata_portfolio'],
        required_supplement_direction_count=4,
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
    packet = inputs.get('additional_metadata_portfolio')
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
        total_request_count=len(deck['requests']), query_limit=len(deck['requests']), display_cap=4, native_checker_budget=0,
        code_pins=[pin(__file__), pin(OWN / 'current-watch-draft-common-v2.py'),
                   pin(OWN / 'current-watch-draft-run-v2.py'), pin(C['FINALIZER']), pin('campaign-code/theory368/scope-design/common_v1.py'),
                   pin('campaign-code/theory368/scope-design/successor_recipe_v1.py'),
                   pin('apoly/research_commitments.py')],
        no_Source_or_owner_import=True, no_index_cache_build_or_adoption=True,
        source_proximity_promotes_nothing=True, activation_authorized=False)
    pp = write('current-watch-draft-execution-plan-' + tag + '.json', plan)
    ready = write('current-watch-draft-ready-template-' + tag + '.json', dict(
        schema='Theory368PostpublicationMetadataReady-v1', automatic_promotions=0,
        authorized_by=None, root_reviewed=False, exact_function_AST_closure_reviewed=False,
        current_closed_owner_and_cache_witnesses_reviewed=False, arm_execution_authorized=False,
        plan=pp, runner=pin(OWN / 'current-watch-draft-run-v2.py')))
    print(dict(status='PREPARED-NOT-RUN', plan=pp, unsealed_ready=ready))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--draft', action='store_true')
    group.add_argument('--prepare', metavar='ACTUAL_INPUT')
    group.add_argument('--draft-additional-portfolio', metavar='ACTUAL_DESCRIPTOR')
    parser.add_argument('--supplement-root-review')
    parser.add_argument('--extra-packet')
    parser.add_argument('--tag', default='v1')
    args = parser.parse_args()
    try:
        require(all(ch.isalnum() or ch in '-_' for ch in args.tag), 'Unsafe draft tag')
        if args.draft:
            draft(args.tag, args.extra_packet)
        elif args.draft_additional_portfolio:
            require(args.supplement_root_review is not None, 'Actual supplement root review path required')
            draft_additional_portfolio(args.draft_additional_portfolio, args.supplement_root_review, args.tag)
        else:
            prepare(args.prepare, args.tag)
    except (ValueError, KeyError, FileNotFoundError) as exc:
        print('FAIL-STOP: ' + str(exc), file=sys.stderr)
        raise SystemExit(2)
