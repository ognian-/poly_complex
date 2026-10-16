"""Derive current successor header counts from exact arrays before scope freeze.

Opening prose and counts remain historical data. The new scope uses its
already root-admitted successor frontier, with no expected growth constants.
"""
from copy import deepcopy
from pathlib import PurePosixPath


def need(ok, message):
    if not ok:
        raise ValueError(message)


def unique(values, label):
    result = set(values)
    need(len(result) == len(values), 'Duplicate '+label)
    return result


def derive(tests, contexts, view, parent_ids, sources, probes, discoveries,
           qualifications, variants, routing):
    ordinals = [t['ordinal'] for t in tests]
    need(tests and all(type(n) is int and n > 0 for n in ordinals), 'Explicit positive successor test ordinals required')
    test_ids = unique(ordinals, 'test ordinal')
    unique([t['id'] for t in tests], 'test identity')
    parents = unique(parent_ids, 'parent identity')
    def pairs(key):
        values = view[key]
        need(type(values) is list and all(type(p) is list and len(p) == 2 and all(type(x) is str and x for x in p) for p in values), 'Malformed binding pairs: '+key)
        return unique([tuple(p) for p in values], key)
    historical = pairs('all_historical_pairs')
    pending = pairs('operative_pairs'); completed = pairs('completed_local_pairs')
    need(not pending & completed and pending | completed == historical, 'Successor binding partition differs')
    occurrences = [(r['commitment_id'], r['facet_id']) for r in contexts]
    need(set(occurrences) == historical and {p[0] for p in historical} <= parents, 'Historical contexts or parent identities lost')
    literal = unique([r['source_action_ordinal'] for r in sources['source_actions']], 'literal source identity')
    supplemental = unique([r['id'] for r in sources['additional_source_followups']], 'supplemental source identity')
    source_ids = {('literal', n) for n in literal} | {('supplemental', s) for s in supplemental}
    consumer_pairs = []
    for row in probes['rows']:
        source = (row['source_kind'], row['source_id']); consumer = row['consumer_test_ordinal']
        need(source in source_ids and type(consumer) is int and consumer in test_ids, 'Unknown source or successor consumer')
        consumer_pairs.append((*source, consumer))
    unique(consumer_pairs, 'source-consumer pair')
    need({(k, s) for k, s, n in consumer_pairs} == source_ids, 'A current source has no successor consumer')
    questions = discoveries['questions']
    unique([q['id'] for q in questions], 'discovery identity')
    discovery_pairs = []
    for question in questions:
        consumers = question['tests']
        need(type(consumers) is list and consumers and all(type(n) is int and n in test_ids for n in consumers), 'Missing or unknown discovery consumer')
        unique(consumers, 'discovery consumer')
        need(question['mandatory_successor_consumers'] is True, 'Discovery consumers must remain mandatory')
        need(set(question['declared_primary_next_questions_by_consumer']) == {str(n) for n in consumers}, 'Discovery consumer records differ from declared test set')
        discovery_pairs.extend((question['id'], n) for n in consumers)
    need(qualifications['root_adjudicated'] is True and type(qualifications['automatic_promotions']) is int and qualifications['automatic_promotions'] == 0, 'Current qualifications require root authority')
    unique([q['record_id'] for q in qualifications['qualifications']], 'record qualification')
    active = sum(pair in pending for pair in occurrences)
    return dict(tests=len(tests), pending_pairs=len(pending), completed_input_pairs=len(completed),
                all_historical_pairs=len(historical), pending_facets=len({f for c,f in pending}),
                pending_parents=len(parents), contexts=len(contexts), pending_contexts=active,
                completed_contexts=len(contexts)-active, literal_sources=len(literal),
                supplemental_sources=len(supplemental), active_sources=len(source_ids),
                source_consumer_pairs=len(consumer_pairs), discovery_groups=len(questions),
                discovery_consumer_pairs=len(discovery_pairs), qualifications=len(qualifications['qualifications']),
                literal_variants=len(variants['rows']), literal_routed_bindings=len(routing['rows']))


def qualify(scope, draft, portfolio_ref, qualification_ref, contexts, parent_ids, read, pin):
    def checked(ref):
        need(type(ref) is dict and set(ref) == {'path','bytes','sha256'}, 'Exact successor count input pin required')
        path = PurePosixPath(ref['path'])
        need(not path.is_absolute() and '..' not in path.parts and str(path) == ref['path'], 'Confined successor count input required')
        need(pin(ref['path']) == ref, 'Changed successor count input: '+ref['path'])
        return read(ref['path'])
    portfolio = checked(portfolio_ref)
    need(portfolio['root_adjudicated'] is True and type(portfolio['automatic_promotions']) is int and portfolio['automatic_promotions'] == 0, 'Root successor portfolio required')
    refs = {key:portfolio[key] for key in ('source_followups','source_consumer_probes','new_discovery_handoff','complete_literal_variants','complete_receiver_routing')}
    documents = {key:checked(ref) for key,ref in refs.items()}
    qualifications = checked(qualification_ref); view = checked(draft['operative_binding_view'])
    counts = derive(portfolio['tests'], contexts, view, parent_ids, documents['source_followups'],
                    documents['source_consumer_probes'], documents['new_discovery_handoff'], qualifications,
                    documents['complete_literal_variants'], documents['complete_receiver_routing'])
    frontier = draft['primary_frontier']
    need(type(frontier) is str and frontier.strip(), 'Already admitted current successor frontier required')
    need(draft['successor_campaign'] == 423 and draft['successor_opened'] is False and draft['goal_complete'] is False and draft['enclosing_goal_still_active'] is True, 'Successor or aggregate-goal boundary changed')
    historical_key = 'historical_theory422_opening_headers'
    need(historical_key not in draft, 'Opening header history already exists')
    draft[historical_key] = {key:deepcopy(scope[key]) for key in ('counts','mathematical_scope','opening_count_semantics','current_input_authority_qualification') if key in scope}
    draft['counts'] = deepcopy(counts)
    draft['actual_final_successor_counts'] = deepcopy(counts)
    draft['mathematical_scope'] = frontier
    draft['opening_count_semantics'] = 'Theory422 opening headers are preserved in historical_theory422_opening_headers. Current counts describe the exact final successor arrays and binding partition.'
    draft['current_input_authority_qualification'] = dict(
        schema='Theory422SuccessorHeaderAuthority-v1', automatic_promotions=0,
        exact_current_inputs=dict(portfolio=portfolio_ref, qualifications=qualification_ref,
                                  operative_view=draft['operative_binding_view'], **refs),
        implementation=pin('campaign-code/theory422/publication-prep/successor_headers_v1.py'),
        counts_derived_from_actual_arrays=True, expected_growth_constants_used=False,
        mathematical_scope_source='Already root-admitted primary_frontier from successor_frontier_input_v1.py; historical opening prose retained separately.',
        mathematical_execution_credit=0, source_execution_credit=0)
    return counts
