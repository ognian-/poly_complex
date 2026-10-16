"""Current source/discovery publication by exact root-selected references.

Counts describe conserved identities and consumer pairs, never new experiments.
The previous backlog and original sources remain immutable predecessor inputs.
"""
def require(ok, why):
    if not ok:
        raise ValueError(why)


def current_frontier_fields(capture, portfolio_ref, selected_ref, read, pin):
    def checked(ref):
        require(type(ref) is dict and set(ref) == {'path', 'bytes', 'sha256'}, 'Exact current frontier pin required')
        require(pin(ref['path']) == ref, 'Changed current frontier input: '+ref['path'])
        return read(ref['path'])

    portfolio = checked(portfolio_ref)
    selected = checked(selected_ref)
    for item in (portfolio, selected):
        require(item.get('root_adjudicated') is True and type(item.get('automatic_promotions')) is int and item['automatic_promotions'] == 0, 'Current frontier needs explicit root selection')
    records = selected['records']
    ordinals = {r['ordinal'] for r in records}
    require(len(records) == len(ordinals) and {t['ordinal'] for t in portfolio['tests']} == ordinals, 'Current frontier test/producer coverage differs')
    require({r['id'] for r in records} == {rid for t in portfolio['tests'] for rid in t['consumes_record_ids']}, 'Current frontier loses selected producers')
    refs = {key: portfolio[key] for key in ('source_followups', 'source_consumer_probes', 'new_discovery_handoff')}
    sources, probes, discoveries = (checked(refs[key]) for key in ('source_followups', 'source_consumer_probes', 'new_discovery_handoff'))
    old_portfolio = checked(capture['predecessor_root_inputs']['successor_portfolio'])
    old_sources = checked(old_portfolio['source_followups'])
    old_probes = checked(old_portfolio['source_consumer_probes'])
    old_discoveries = checked(old_portfolio['new_discovery_handoff'])
    old = old_sources['additional_source_followups']
    current = sources['additional_source_followups']
    require(sources['source_actions'] == old_sources['source_actions'] and current[:len(old)] == old, 'Original source arrays or supplemental prefix changed')
    source_ids = {('literal', r['source_action_ordinal']) for r in sources['source_actions']} | {('supplemental', r['id']) for r in current}
    require(len(source_ids) == len(sources['source_actions'])+len(current), 'Duplicate source identities')
    source_pairs = [(r['source_kind'], r['source_id'], r['consumer_test_ordinal']) for r in probes['rows']]
    require(len(source_pairs) == len(set(source_pairs)) and all((kind, sid) in source_ids and n in ordinals for kind, sid, n in source_pairs), 'Invalid source consumer mapping')
    require({(kind, sid) for kind, sid, n in source_pairs} == source_ids, 'Source omitted from current consumer mapping')
    require({(r['source_kind'], r['source_id'], r['consumer_test_ordinal']) for r in old_probes['rows']} <= set(source_pairs), 'Inherited source consumer lost')
    questions = discoveries['questions']
    ids = [q['id'] for q in questions]
    require(len(ids) == len(set(ids)) and {q['id'] for q in old_discoveries['questions']} <= set(ids), 'Discovery identities lost or duplicated')
    discovery_pairs = []
    for question in questions:
        consumers = question['tests']
        require(type(consumers) is list and consumers and len(consumers) == len(set(consumers)) and set(consumers) <= ordinals, 'Invalid discovery consumer set')
        require(question['mandatory_successor_consumers'] is True and set(question['declared_primary_next_questions_by_consumer']) == {str(n) for n in consumers}, 'Discovery consumer question missing')
        discovery_pairs.extend((question['id'], n) for n in consumers)
    require({(q['id'], n) for q in old_discoveries['questions'] for n in q['tests']} <= set(discovery_pairs), 'Inherited discovery consumer lost')
    pointer = checked(capture['predecessor_pointer'])
    previous_backlog = pointer['complete_new_discovery_frontier']
    checked(previous_backlog)
    return dict(previous_backlog=previous_backlog, current_root_successor_portfolio=portfolio_ref,
                current_root_selected_producers=selected_ref, complete_current_discovery_handoff=refs['new_discovery_handoff'],
                current_source_followups=refs['source_followups'], current_source_consumer_probes=refs['source_consumer_probes'],
                current_source_identity_counts=dict(literal=len(sources['source_actions']), inherited_supplemental=len(old), appended_supplemental=len(current)-len(old), total_supplemental=len(current), consumer_pairs=len(source_pairs)),
                current_discovery_counts=dict(inherited_groups=len(old_discoveries['questions']), current_groups=len(questions), consumer_pairs=len(discovery_pairs)),
                current_producer_test_count=len(ordinals), identity_and_pair_counts_are_not_independent_experiments=True,
                original_source_prefix_unchanged=True, all_inherited_discovery_identities_retained=True)
