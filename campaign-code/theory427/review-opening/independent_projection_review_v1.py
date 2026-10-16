#!/usr/bin/env python3
"""Independent exact-reference review; never invokes opening prepare or install.

Own reader and joins intentionally do not import the implementation under review.
This checks transport of current obligations, not their mathematical truth.
"""
from pathlib import Path
from hashlib import sha256
import argparse
import gzip
import json
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
SCOPE = 'planning/after-theory426/scope-v1.json'
ADDENDUM = 'planning/after-theory426/mandatory-observer-addendum-v1.json'
ROLES = ['root', 'analytic', 'geometry', 'integral-history']


def require(test, message):
    if not test:
        raise ValueError(message)


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


class Reader:
    def __init__(self):
        self.pins = {}
        self.cache = {}

    def read(self, exact):
        path = exact['path']
        require(not Path(path).is_absolute() and '..' not in Path(path).parts,
                'Non-repository reference')
        require(path not in self.pins or self.pins[path] == exact, 'Conflicting pin')
        if path not in self.cache:
            require(pin(path) == exact, 'Stale exact input: ' + path)
            raw = (ROOT / path).read_bytes()
            self.cache[path] = json.loads(gzip.decompress(raw) if path.endswith('.gz') else raw)
            self.pins[path] = exact
        return self.cache[path]

    def resolve(self, reference):
        value = self.read(reference['manifest'])
        pointer = reference['json_pointer']
        require(pointer == '' or pointer.startswith('/'), 'Malformed reference pointer')
        for token in pointer.split('/')[1:]:
            token = token.replace('~1', '/').replace('~0', '~')
            value = value[int(token)] if isinstance(value, list) else value[token]
        return value

    def finish(self):
        for path, exact in self.pins.items():
            require(pin(path) == exact, 'Input changed during review: ' + path)


def inspect(projections=None):
    r = Reader()
    scope = r.read(pin(SCOPE))
    inputs = scope['complete_current_inputs']
    portfolio = r.read(scope['current_execution_test_portfolio'])
    binding = r.read(inputs['complete_binding_handoff'])['rows']
    routing = r.read(inputs['complete_receiver_routing'])['rows']
    coverage = r.read(inputs['current_coverage'])['rows']
    completed_pin = inputs['current_completed_scoped_operands']
    completed = r.read(completed_pin)
    qualification = r.read(inputs['current_qualifications'])
    records_pin = qualification['current_selection']
    records = r.read(records_pin)['records']
    sources = r.read(inputs['source_consumer_probes'])['rows']
    discoveries = r.read(inputs['new_discovery_handoff'])['questions']
    discussion = r.read(inputs['mandatory_discussion_consumer_results'])['rows']
    contexts = r.read(scope['current_context_projection']['original_complete_context_inventory'])['contexts']
    addendum = r.read(pin(ADDENDUM))
    identity = lambda b: (b['commitment_id'], b['facet_id'], b['current_array_index'])
    expected_bindings = {identity(b) for b in binding}
    require(len(expected_bindings) == len(binding) == len(routing) == 2272,
            'Binding/routing cardinality')
    require(expected_bindings == {identity(b) for b in routing} and coverage == binding,
            'Binding/routing/coverage identities')
    require(len({b['facet_id'] for b in binding}) == 557, 'Facet inventory')
    active = {n for b in binding for n in b['all_context_indices']}
    require(len(contexts) == 5353 and len(active) == 5067 and
            len(set(range(5353)) - active) == 286, 'Context inventory')
    require(len(portfolio['test_occurrences']) == 89 and len(records) ==
            len({x['id'] for x in records}) == 32, 'Current tests/records')
    require(len(completed['rows']) == 42 and len(qualification['qualifications']) == 846,
            'Qualification/completion inventory')
    require(scope['completed_scoped_operand_metadata'] == completed_pin ==
            qualification['current_completed_scoped_operands'], 'Completion precedence')
    require(all(q['current_completion_precedence'] == completed_pin
                for q in qualification['qualifications']), 'Qualification completion precedence')
    seen_records = set()
    for n, occurrence in enumerate(portfolio['test_occurrences'], 1):
        current = occurrence['overrides']
        require(occurrence['ordinal'] == n and current['completed_scoped_operands'] == completed_pin,
                'Current occurrence ordinal/completion')
        handoff = r.resolve(current['current_root_test_handoff'])
        for field in ['current_statement', 'current_guards', 'actual_receiver',
                      'remaining_operand', 'next_exact_test', 'current_qualified_producers']:
            require(current[field] == handoff[field], 'Current handoff mismatch: ' + field)
        require(current['current_guards'] == current['guards'] == current['inherited_guards'],
                'Current operative guard mismatch')
        for producer in current['current_qualified_producers']:
            require(producer['manifest'] == records_pin, 'Producer selection precedence')
            seen_records.add(r.resolve(producer)['id'])
    require(seen_records == {x['id'] for x in records}, 'Current producer union')
    expected_sources = {(x['source_kind'], x['source_id'], x['consumer_test_ordinal'])
                        for x in sources}
    expected_discoveries = {(q['id'], n) for q in discoveries for n in q['tests']}
    expected_discussion = {(q['persistent_question_id'], q['consumer_test_ordinal'])
                           for q in discussion}
    require(len(expected_sources) == len(sources) == 1581 and
            len({x[:2] for x in expected_sources}) == 207, 'Source inventory')
    require(len(discoveries) == 1296 and len(expected_discoveries) == 7567,
            'Inherited discovery inventory')
    require(len(expected_discussion) == len(discussion) == 54, 'Discussion inventory')
    require(addendum['inherited_complete_scope'] == pin(SCOPE) and
            addendum['additional_discovery_count'] == 1 and
            addendum['additional_consumer_count'] == 3, 'Mandatory addendum scope/counts')
    require(len(addendum['questions']) == 1, 'Mandatory addendum question count')
    observer = addendum['questions'][0]
    require(observer['id'] == 'batch425-source-gram-expanded-observer-kernel' and
            observer['tests'] == [83, 87, 89] and observer['question_closed'] is False,
            'Mandatory observer obligation')
    for key in ['producer', 'evidence', 'root_admission']:
        r.read(observer[key])
    observer_consumers = {(observer['id'], n) for n in observer['tests']}
    require(not expected_discoveries.intersection(observer_consumers), 'Duplicate observer question')
    role_counts = {}
    if projections is not None:
        effective_counts = dict(scope['counts'])
        for field, amount in [('current_discoveries', 1), ('discovery_groups', 1),
                              ('current_discovery_consumer_pairs', 3), ('discovery_consumer_pairs', 3)]:
            effective_counts[field] += amount
        registry_pin = pin('campaign-code/theory427/root/mandatory-addenda-registry-v1.json')
        observed = {key: [] for key in ['tests', 'bindings', 'sources', 'discoveries', 'discussion']}
        for role in ROLES:
            view = projections[role]
            require(view['automatic_promotions'] == 0 and view['campaign_opened'] is False,
                    'Projection promotion/opening')
            require(view['scope'] == pin(SCOPE) and view['current_complete_inputs'] == inputs,
                    'Projection source scope/current inputs')
            require(view['effective_opening_counts'] == effective_counts, 'Projection effective counts')
            pathway = view['mandatory_addendum_pathway']
            require(pathway['registry'] == registry_pin and pathway['complete_root_registry'] is True and
                    pathway['mandatory_addenda'] == [pin(ADDENDUM)] and
                    pathway['all_addenda_mandatory_in_every_role'] is True and
                    pathway['scheduling_does_not_discharge_addenda'] is True,
                    'Projection mandatory addendum pathway')
            require(view['all42_completed_scoped_operands'] == completed_pin and
                    view['all846_current_qualifications'] == inputs['current_qualifications'],
                    'Projection completion/qualification precedence')
            require(view['current_record_selection'] == records_pin and view['distinct_current_records'] == 32 and
                    view['current_guard_precedence'] == qualification['current_guard_precedence'] and
                    view['completed_input_precedence'] == completed['precedence'] and
                    view['completed_context_indices'] == sorted(set(range(5353)) - active),
                    'Projection record/guard/completion/context precedence')
            for test in view['tests']:
                occurrence = portfolio['test_occurrences'][test['ordinal'] - 1]
                require(r.resolve(test['exact_current_occurrence']) == occurrence,
                        'Projection current occurrence address')
                require(test['exact_historical_test'] == occurrence['exact_inherited_test'],
                        'Projection historical occurrence address')
                for field in ['current_statement', 'current_guards', 'current_qualified_producers',
                              'actual_receiver', 'remaining_operand', 'next_exact_test']:
                    require(test[field] == occurrence['overrides'][field], 'Projected current field: ' + field)
                observed['tests'].append(test['ordinal'])
            for item in view['literal_obligations']:
                actual = r.resolve(item['current_binding'])
                require(identity(item) == identity(actual), 'Projected binding identity')
                for key in ['exact_original_question', 'exact_original_completion',
                            'all_context_indices', 'current_changed_producer_test_ordinals']:
                    require(item[key] == actual[key], 'Projected original obligation: ' + key)
                for key in ['current_qualified_producers', 'current_test_handoffs']:
                    require(r.resolve(item[key]) == actual[key], 'Projected current producer/handoff')
                require(identity(r.resolve(item['current_routing'])) == identity(actual),
                        'Projected routing join')
                observed['bindings'].append(identity(item))
            for item in view['current_source_consumers']:
                actual = r.resolve(item['current'])
                key = (item['source_kind'], item['source_id'], item['consumer_test_ordinal'])
                require(key == (actual['source_kind'], actual['source_id'], actual['consumer_test_ordinal']),
                        'Projected source consumer join')
                source = r.resolve(item['exact_source'])
                require(source['source_action_ordinal'] == item['source_id'] if item['source_kind'] == 'literal'
                        else source['id'] == item['source_id'], 'Projected source identity')
                observed['sources'].append(key)
            for item in view['current_discovery_consumers']:
                question = r.resolve(item['exact_question'])
                key = (item['discovery_id'], item['consumer_test_ordinal'])
                require(key[0] == question['id'] and key[1] in question['tests'],
                        'Projected discovery join')
                if 'declared_primary_next_questions_by_consumer' in question:
                    require(r.resolve(item['current']) ==
                            question['declared_primary_next_questions_by_consumer'][str(key[1])],
                            'Projected discovery consumer reference')
                else:
                    require(question == observer and item['exact_question']['manifest'] == pin(ADDENDUM),
                            'Unrecognized additional discovery')
                    require(item['current'] == item['exact_question'] and
                            item['mandatory_opening_addendum'] is True,
                            'Mandatory observer consumer current reference')
                observed['discoveries'].append(key)
            for item in view['current_discussion_consumers']:
                actual = r.resolve(item['current'])
                key = (item['persistent_question_id'], item['consumer_test_ordinal'])
                require(key == (actual['persistent_question_id'], actual['consumer_test_ordinal']),
                        'Projected discussion join')
                observed['discussion'].append(key)
            role_counts[role] = {key: len(view[key]) for key in ['tests', 'literal_obligations',
                'current_source_consumers', 'current_discovery_consumers', 'current_discussion_consumers']}
        require(sorted(observed['tests']) == list(range(1, 90)), 'Projection test partition')
        require(set(observed['bindings']) == expected_bindings, 'Projection binding union')
        for kind, expected in [('sources', expected_sources),
                               ('discoveries', expected_discoveries | observer_consumers),
                               ('discussion', expected_discussion)]:
            require(len(observed[kind]) == len(set(observed[kind])) and
                    set(observed[kind]) == expected, 'Projection exact consumer union: ' + kind)
    r.finish()
    return dict(status='PASS-INDEPENDENT-EXACT-REFERENCE-RECONSTRUCTION',
                predecessor_scope=pin(SCOPE), mandatory_addendum=pin(ADDENDUM),
                counts=dict(tests=89, records=32, pending_bindings=2272, pending_facets=557,
                            contexts=5353, discussion_consumers=54, discoveries=1297,
                            discovery_consumers=7570, sources=207, source_consumers=1581,
                            qualifications=846, completed_scoped_operands=42),
                role_counts=role_counts, inputs=list(r.pins.values()),
                automatic_promotions=0, mathematical_execution_credit=0, paper_to_execution_credit=0)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--projection-dir', type=Path)
    args = parser.parse_args()
    views = {role: json.loads((args.projection_dir / (role + '-view-v1.json')).read_text())
             for role in ROLES} if args.projection_dir else None
    print(json.dumps(inspect(views), indent=2))
