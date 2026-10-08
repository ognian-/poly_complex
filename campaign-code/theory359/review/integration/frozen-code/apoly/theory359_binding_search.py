"""Advisory receiver-binding visibility over the unchanged reviewed 46 rows.

This module retrieves references. It does not import native services, infer a
literal input, execute a checker, or change any mathematical authority.
"""
from __future__ import annotations

from copy import deepcopy
import json
import re

import theory358_adjudication as inherited

MANIFEST = inherited.MANIFEST
INDEX_FIELDS = ('title', 'receiver', 'tags', 'input_sort', 'output_sort', 'interface', 'profile')
_INTENT_KEYS = ('input_sort', 'output_sort', 'interface')
# A declaration is syntactic and exact. Unlabelled sort mentions are lexical
# hints, never automatically substituted for supplied typed intent.
_DECLARATION = re.compile(
    r'\b(input(?:_sort)?|output(?:_sort)?|interface)(?:\s*[:=]\s*|\s+)'
    r'([A-Za-z][A-Za-z0-9_-]*)\b'
)


def tokens(value):
    """Split CamelCase, acronym boundaries and digits, without stemming."""
    if type(value) is not str:
        raise ValueError('tokenization requires a literal string')
    value = re.sub(r'([A-Z]+)([A-Z][a-z])', r'\1 \2', value)
    value = re.sub(r'([a-z0-9])([A-Z])', r'\1 \2', value)
    value = re.sub(r'([A-Za-z])([0-9])|([0-9])([A-Za-z])', r'\1\3 \2\4', value)
    return frozenset(re.findall(r'[a-z0-9]+', value.lower()))


def declared_intent(question, **supplied):
    """Collect labelled or keyword declarations; conflicting declarations reject."""
    values = {k: [] for k in _INTENT_KEYS}
    for key, value in supplied.items():
        if key not in values:
            raise ValueError('unknown intent field: ' + key)
        if value is not None:
            if type(value) is not str or not value or value.strip() != value:
                raise ValueError('declared intent must be an exact literal identifier')
            values[key].append(value)
    for key, value in _DECLARATION.findall(question):
        values[{'input': 'input_sort', 'output': 'output_sort'}.get(key, key)].append(value)
    conflicts = {key: sorted(set(v)) for key, v in values.items() if len(set(v)) > 1}
    return {key: v[0] for key, v in values.items() if v and key not in conflicts}, conflicts


def _family(row):
    """Execution-interface grouping is a diversity proxy, not independence."""
    binding = row['native_binding']
    return (binding['interface'], binding['input_sort'], binding['output_sort'])


def _rank(row, terms):
    binding = row['native_binding']
    old = tokens(' '.join((row['title'], row['receiver'], *row['tags'])))
    native = tokens(' '.join(binding[k] for k in ('input_sort', 'output_sort', 'interface', 'profile')))
    profile = tokens(binding['profile'])
    overlap = terms & (old | native)
    return dict(row=row, lexical_overlap=len(overlap), matched_tokens=sorted(overlap),
                native_field_overlap=len(terms & native), original_field_overlap=len(terms & old),
                profile_overlap=len(terms & profile))


def _key(candidate):
    return (-candidate['lexical_overlap'], -candidate['profile_overlap'],
            -candidate['native_field_overlap'], -candidate['original_field_overlap'],
            candidate['row']['id'])


def _ref(row):
    binding = row['native_binding']
    return dict(id=row['id'], profile=binding['profile'],
                input_sort=binding['input_sort'], output_sort=binding['output_sort'],
                interface=binding['interface'], registry=MANIFEST,
                input_path=binding['input_path'], request_path=binding['request_path'],
                goal_path=binding['goal_path'])


def query(question, *, limit=4, input_sort=None, output_sort=None, interface=None):
    if type(question) is not str or type(limit) is not int or not 1 <= limit <= 16:
        raise ValueError('literal question and bounded integer limit 1..16 required')
    rows, manifest = inherited.records()
    intent, conflicts = declared_intent(question, input_sort=input_sort,
                                        output_sort=output_sort, interface=interface)
    compatible = [row for row in rows if all(row['native_binding'][k] == v for k, v in intent.items())]
    if conflicts:
        compatible = []
    terms = tokens(question)
    scored = [_rank(row, terms) for row in compatible]
    candidates = [c for c in scored if c['lexical_overlap'] or intent]
    families = {}
    for candidate in candidates:
        families.setdefault(_family(candidate['row']), []).append(candidate)
    for group in families.values():
        group.sort(key=_key)
    family_order = sorted(families, key=lambda family: (_key(families[family][0]), family))
    # One best profile from each eligible family before a second profile from
    # any family. The complete profile inventory survives below as references.
    ordered = []
    for depth in range(max((len(v) for v in families.values()), default=0)):
        ordered.extend(families[f][depth] for f in family_order if depth < len(families[f]))
    if conflicts:
        status = 'conflicting-declared-intent'
    elif intent and not compatible:
        status = 'declared-intent-not-visible'
    elif not terms and not intent:
        status = 'empty-query-abstention'
    elif not ordered:
        status = 'bounded-no-lexical-match'
    else:
        status = 'advisory-matches'
    if status != 'advisory-matches':
        ordered, family_order = [], []
    matches = []
    for candidate in ordered[:limit]:
        metrics = {k: v for k, v in candidate.items() if k != 'row'}
        matches.append(dict(deepcopy(candidate['row']), **metrics))
    retained = []
    for family in family_order:
        siblings = sorted((row for row in compatible if _family(row) == family), key=lambda r: r['id'])
        retained.append(dict(interface=family[0], input_sort=family[1], output_sort=family[2],
                             lexically_matching_profiles=len(families[family]),
                             profiles=[_ref(row) for row in siblings]))
    return dict(schema='Theory359ManualReceiverBindings-v1', automatic_promotions=0,
                authority='advisory retrieval of unchanged root-adjudicated named literal bindings',
                status=status, question=question, declared_intent=intent,
                conflicting_declarations=conflicts, matches=matches,
                retained_family_profiles=retained, manifest=MANIFEST if manifest else None,
                registry_record_count=len(rows), compatible_record_count=len(compatible),
                candidate_record_count=len(ordered), candidate_family_count=len(family_order),
                index_fields=list(INDEX_FIELDS),
                ranking='union token overlap; profile/native/original tie-breaks; deterministic interface-family rounds',
                diversity_family='exact interface/input/output tuple; not an independent mathematical-family claim',
                bounds=dict(profile_limit=limit, retained_profile_reference_limit=len(rows),
                            visible_registry_only=True, native_checker_budget=0,
                            original_slot_max_shlex_tokens=32,
                            original_slot_bound_owned_by='unchanged theory356_intake_backlog'),
                query_executes_constructors=False, native_checker_calls=0,
                native_input_inferred_from_question=False, source_card_cast=False,
                mathematical_no_path_claimed=False,
                reopening_conditions=['Changed registry or declared receiver',
                                      'New producer or exact receiver-local evidence',
                                      'Changed indexed fields or fixed retrieval budget'])


def attach_bindings(source_result, question, *, limit=4, **intent):
    """Replace only the advisory binding field; retain all source disagreement."""
    if not isinstance(source_result, dict):
        raise ValueError('source result must be a mapping')
    result = deepcopy(source_result)
    result['current_manual_receiver_bindings'] = query(question, limit=limit, **intent)
    return result


class Source:
    """Optional integration adapter; the inherited federation call is unchanged."""
    def __init__(self, parent):
        self.parent = parent

    def __getattr__(self, name):
        return getattr(self.parent, name)

    def query(self, question, *, limit=4, **intent):
        # Evaluate binding intent separately; it never filters source cards.
        bindings = query(question, limit=limit, **intent)
        result = deepcopy(self.parent.query(question, limit=limit))
        result['current_manual_receiver_bindings'] = bindings
        return result


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('question')
    parser.add_argument('--limit', type=int, default=4)
    parser.add_argument('--input-sort')
    parser.add_argument('--output-sort')
    parser.add_argument('--interface')
    args = parser.parse_args()
    print(json.dumps(query(args.question, limit=args.limit, input_sort=args.input_sort,
                           output_sort=args.output_sort, interface=args.interface), indent=2))
