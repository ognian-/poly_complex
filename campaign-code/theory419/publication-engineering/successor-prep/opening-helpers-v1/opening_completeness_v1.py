"""Exact complete contexts and historical-owner/current-producer routing.

These are input-selection guards. They confer no execution or mathematical
credit and never turn a historical ownership label into a receiver comparison.
"""


def need(ok, message):
    if not ok:
        raise ValueError(message)


def exact_complete_contexts(scope, capture, checked, context_inventory):
    ref = capture['roles']['complete_context_inventory']
    complete = checked(ref)
    reconstructed = context_inventory(scope)['contexts']
    need(complete['contexts'] == reconstructed,
         'Final complete context manifest differs from exact scope reconstruction')
    preservation = checked(capture['roles']['successor_preservation'])
    need(preservation['all_historical_contexts'] == ref,
         'Context selection is not the final predecessor preservation manifest')
    need(len(reconstructed) == capture['counts']['historical_contexts'],
         'Complete predecessor context count differs')
    return ref


def semantic(ref, index):
    return dict(manifest=ref, json_pointer='/rows/' + str(index),
                full_record_preserved=True)


def discovery_role_views(routing, tests, complete, complete_ref):
    """Use the final handoff, including late and merged current consumer views."""
    ordinal_roles = {n: role for role, ordinals in routing.items() for n in ordinals}
    need(len(ordinal_roles) == sum(map(len, routing.values()))
         and set(ordinal_roles) == set(range(1, len(tests) + 1)),
         'Discovery role partition differs from current tests')
    roles = {role: [] for role in routing}
    actual, identities = set(), set()
    for index, question in enumerate(complete['questions']):
        identity = question['id']
        need(identity not in identities, 'Duplicate complete discovery identity')
        identities.add(identity)
        consumers = question['declared_primary_next_questions_by_consumer']
        need(type(consumers) is dict and consumers, 'Discovery has no declared consumers')
        for key in consumers:
            need(type(key) is str and key.isascii() and key.isdecimal()
                 and str(int(key)) == key and int(key) in ordinal_roles,
                 'Invalid exact discovery consumer ordinal')
            ordinal = int(key)
            actual.add((identity, ordinal))
            roles[ordinal_roles[ordinal]].append(dict(discovery_id=identity,
                consumer_test_ordinal=ordinal, complete_current_question=dict(
                    manifest=complete_ref,
                    json_pointer='/questions/' + str(index) + '/declared_primary_next_questions_by_consumer/' + key,
                    full_record_preserved=True)))
    expected = {(q['discovery_id'], t['ordinal']) for t in tests
                for q in t['inherited_discovery_consumer_followups']}
    expected |= {(q['id'], t['ordinal']) for t in tests
                 for q in t['additional_discovery_questions']}
    need(actual == expected, 'Complete final discovery consumer set differs from exact portfolio union')
    return roles


def literal_role_views(routing, tests, bindings, rows, binding_ref, routing_ref,
                       portfolio_ref, historical_owner_roles=None):
    """Return every owned OR watched row, retaining explicit peer-only joins.

    A renamed historical owner requires an explicit root contract map. An
    owned row with only another role's current producer remains mandatory for
    its owner, with exact producer references and no fictitious own execution.
    """
    historical_owner_roles = historical_owner_roles or {}
    need(type(historical_owner_roles) is dict, 'Explicit owner-role map required')
    ordinal_roles = {}
    for role, ordinals in routing.items():
        for ordinal in ordinals:
            need(type(ordinal) is int and ordinal not in ordinal_roles,
                 'Current ordinal has duplicate or invalid role')
            ordinal_roles[ordinal] = role
    need(set(ordinal_roles) == set(range(1, len(tests) + 1)),
         'Current test roles do not exhaust the exact portfolio')
    need(len(rows) == len(bindings), 'Literal routing/binding length differs')
    identities = set()
    result = {role: dict(owned_literal_binding_indices=[],
                         watched_literal_binding_indices=[],
                         mandatory_literal_binding_indices=[],
                         peer_only_owned_bindings=[]) for role in routing}
    owner_labels = {row['execution_owner'] for row in rows}
    need(set(historical_owner_roles) <= owner_labels,
         'Owner-role map contains an unused historical owner')
    for index, (binding, row) in enumerate(zip(bindings, rows)):
        identity = (binding['commitment_id'], binding['facet_id'])
        need(identity not in identities, 'Duplicate exact literal binding')
        identities.add(identity)
        need(identity == (row['commitment_id'], row['facet_id'])
             and binding['binding_index'] == row['binding_index']
             and row['current_array_index'] == index,
             'Literal routing identity or array position differs')
        old_owner = row['execution_owner']
        owner = historical_owner_roles.get(old_owner, old_owner)
        need(owner in routing, 'Historical owner needs an explicit current role: ' + old_owner)
        ordinals = row['current_changed_producer_test_ordinals']
        need(type(ordinals) is list and ordinals
             and len(ordinals) == len(set(ordinals))
             and all(type(n) is int and n in ordinal_roles for n in ordinals),
             'Exact literal binding lacks valid current producers')
        producers = sorted({ordinal_roles[n] for n in ordinals})
        result[owner]['owned_literal_binding_indices'].append(index)
        for role in producers:
            if role != owner:
                result[role]['watched_literal_binding_indices'].append(index)
        if owner not in producers:
            result[owner]['peer_only_owned_bindings'].append(dict(
                current_array_index=index, binding_index=binding['binding_index'],
                commitment_id=identity[0], facet_id=identity[1],
                historical_owner=old_owner, opening_owner=owner,
                exact_binding=semantic(binding_ref, index),
                exact_routing=semantic(routing_ref, index),
                current_producer_roles=producers,
                current_producer_test_ordinals=ordinals[:],
                current_producer_tests=[dict(manifest=portfolio_ref,
                    json_pointer='/tests/' + str(n - 1),
                    full_record_preserved=True) for n in ordinals],
                predecessor_primary_pass=row['actual_primary_pass'],
                requirement='The owner must inspect the exact current peer evidence and preserve the original receiver and completion predicate; no own-line execution is inferred.',
                own_line_execution_inferred=False, mathematical_execution_credit=0,
                source_execution_credit=0, automatic_promotions=0))
    for role, view in result.items():
        owned, watched = map(set, (view['owned_literal_binding_indices'],
                                  view['watched_literal_binding_indices']))
        need(not owned & watched, 'Owned/watched partition overlaps')
        view['mandatory_literal_binding_indices'] = sorted(owned | watched)
        view.update(role=role, exact_binding_manifest=binding_ref,
                    exact_routing_manifest=routing_ref,
                    all_historical_owned_and_current_watched_rows_mandatory=True,
                    mathematical_execution_credit=0, source_execution_credit=0,
                    automatic_promotions=0)
    need(sum(len(v['owned_literal_binding_indices']) for v in result.values()) == len(bindings),
         'Historical-owned partition lost a literal binding')
    return result
