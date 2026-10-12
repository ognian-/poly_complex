"""Small immutable context from the actual clean predecessor capture.

This is engineering input validation, never a mathematical admission. It does
not reread the full historical scope, current mutable pointer, or full ledger.
The publication preflight separately checks the opening scope and ledger pin.
"""
from hashlib import sha256
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[3]
CAMPAIGN = 387
PREVIOUS = CAMPAIGN - 1
DESCRIPTOR = f'campaign-code/theory{CAMPAIGN}/continuity-prep/adapter-input-v2.json'


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_pinned(root, ref):
    path = (root / ref['path']).resolve()
    require(path.is_relative_to(root.resolve()), 'Capture reference escapes repository')
    raw = path.read_bytes()
    require(len(raw) == ref['bytes'] and sha256(raw).hexdigest() == ref['sha256'],
            'Captured evidence changed: ' + ref['path'])
    return json.loads(raw)


def validate_capture(capture, registry, works, frontier, search, halo):
    """Pure checks support small changed-count and hostile fixtures."""
    require(capture['campaign'] == CAMPAIGN and capture['previous_campaign'] == PREVIOUS,
            'Wrong consecutive campaign capture')
    require(capture['automatic_promotions'] == 0 and capture['goal_complete'] is False,
            'Capture may not promote mathematics or complete the enclosing goal')
    require(capture.get('successor_campaign') == CAMPAIGN + 1,
            'Wrong standalone successor campaign')
    require('five_campaign_ordinal' not in capture and 'enclosing_goal' not in capture,
            'Legacy multi-campaign scope is not the current goal')
    require(capture['campaign_goal']['path'] == f'theory{CAMPAIGN}-goal-v1.json',
            'Different standalone campaign goal')
    require(re.fullmatch(r'[0-9a-f]{40}', capture['repository_commit']) is not None,
            'Capture lacks an exact commit')
    require(len(registry['services']) == capture['previous_checked_service_count'],
            'Captured service prefix count differs')
    numbers = []
    for ref in works['works']:
        match = re.fullmatch(r'work-([0-9]+)\.md', ref['path'])
        require(match is not None, 'Unexpected predecessor work filename')
        numbers.append(int(match[1]))
    require(numbers and len(numbers) == len(set(numbers)), 'Invalid predecessor work range')
    require(capture['first_work_number'] == max(numbers) + 1, 'Stale first work number')
    match = re.fullmatch(r'discovery-frontier/manifest-v([0-9]+)\.json',
                         capture['previous_frontier_manifest']['path'])
    require(match is not None and capture['next_manifest_version'] == int(match[1]) + 1,
            'Stale opening frontier manifest number')
    require(frontier['event_count'] == capture['historical_closed_ledger_events'] and
            frontier['event_prefix'] == capture['historical_closed_ledger_prefix'] and
            frontier['successor'] == capture['complete_predecessor_scope'],
            'Captured ledger/successor differs from predecessor closure')
    extension = capture['discussion_extension']
    require(extension['historical_prefix_unchanged'] is True and
            extension['no_new_parent_or_facet'] is True and
            extension['opening_integration_required'] is True,
            'Discussion extension changed the historical scope')
    suffix = extension['exact_suffix_events']
    require(len(suffix) == 1 and
            capture['ledger_events'] == capture['historical_closed_ledger_events'] + 1 and
            suffix[0]['sequence'] == capture['ledger_events'] and
            suffix[0]['event'] == 'change' and suffix[0]['automatic_promotions'] == 0 and
            suffix[0]['scope_id'] == 'after-theory386-cayley-menger-discussion-v1' and
            suffix[0]['evidence'] == capture['accepted_discussion_supplements'] and
            extension['accepted_supplements'] == capture['accepted_discussion_supplements'],
            'Wrong authorized discussion suffix')
    require(all(type(capture['counts'][k]) is int and capture['counts'][k] >= 0
                for k in ('parents', 'facets', 'bindings', 'source_actions', 'contexts')),
            'Invalid opening conservation counts')
    native = search['runtime_revision']
    require(type(native['native_rules']) is int and type(native['native_interfaces']) is int,
            'Invalid inherited native counts')
    require(halo['hard_gates_closed'] == 0, 'Changed standing gate policy needs separate review')
    return dict(capture, native_rules=native['native_rules'],
                native_interfaces=native['native_interfaces'], hard_gates=halo['hard_gates'])


def load_capture(root=ROOT):
    root = Path(root)
    descriptor = json.loads((root / DESCRIPTOR).read_bytes())
    require(descriptor['campaign'] == CAMPAIGN and descriptor['previous_campaign'] == PREVIOUS
            and descriptor['automatic_promotions'] == 0, 'Wrong inventory adapter')
    capture = read_pinned(root, descriptor['capture'])
    goal = read_pinned(root, capture['campaign_goal'])
    require(goal.get('goal', {}).get('status') == 'active' and isinstance(goal['goal'].get('objective'), str) and goal['goal']['objective'], 'Captured standalone tool goal was not active')
    registry = read_pinned(root, capture['checked_service_prefix'])
    works = read_pinned(root, capture['previous_work_manifest'])
    frontier = read_pinned(root, capture['previous_frontier_manifest'])
    search = read_pinned(root, capture['current_search'])
    closure = read_pinned(root, capture['actual_predecessor_closure'])
    validation = read_pinned(root, closure['validation'])
    halo = read_pinned(root, validation['halo'])
    # Check both exact prefixes and the actual suffix bytes. The old closure
    # remains immutable; the new baseline includes one authorized discussion.
    historical = capture['historical_closed_ledger_prefix']
    current = capture['ledger_prefix']
    require(historical['path'] == current['path'] == 'discovery-frontier/commitments-v1.jsonl',
            'Unexpected ledger path')
    raw = (root / current['path']).read_bytes()
    for ref, events in [(historical, capture['historical_closed_ledger_events']),
                        (current, capture['ledger_events'])]:
        prefix = raw[:ref['bytes']]
        require(len(prefix) == ref['bytes'] and sha256(prefix).hexdigest() == ref['sha256']
                and len(prefix.splitlines()) == events, 'Historical ledger prefix changed')
    actual_suffix = [json.loads(line) for line in raw[historical['bytes']:current['bytes']].splitlines()]
    require(actual_suffix == capture['discussion_extension']['exact_suffix_events'],
            'Captured discussion does not equal the actual ledger suffix')
    for ref in capture['accepted_discussion_supplements']:
        read_pinned(root, ref)
    return validate_capture(capture, registry, works, frontier, search, halo)


def predecessor_input_path(role, root=ROOT):
    """Follow immutable published predecessor pins, never guess old versions."""
    from input_versions_v1 import ROLE_STEMS, validate_role_map
    root = Path(root)
    descriptor = json.loads((root / DESCRIPTOR).read_bytes())
    capture = read_pinned(root, descriptor['capture'])
    publication = read_pinned(root, capture['previous_publication'])
    reference = publication['root_input_versions']
    require(reference['path'] == f'campaign-code/theory{PREVIOUS}/root/input-versions-v1.json',
            'Predecessor input map is outside its historical namespace')
    version_map = read_pinned(root, reference)
    validate_role_map(version_map, root, campaign=PREVIOUS,
                      minimum_versions={key: 1 for key in ROLE_STEMS})
    return version_map['inputs'][role]['path']


def validate_baseline(baseline, capture):
    require(baseline['campaign'] == CAMPAIGN, 'Wrong campaign baseline')
    for key in ('repository_commit', 'ledger_events', 'ledger_prefix', 'complete_predecessor_scope'):
        require(baseline[key] == capture[key], 'Baseline differs from actual capture: ' + key)
    for key in ('parents', 'facets', 'bindings', 'source_actions', 'contexts'):
        require(baseline['counts'][key] == capture['counts'][key],
                'Baseline conservation differs from actual capture: ' + key)
    for key, captured in [('checked_services', 'checked_service_prefix'),
                           ('current_search', 'current_search'), ('current_manual', 'current_manual')]:
        require(baseline[key] == capture[captured], 'Baseline input differs from capture: ' + key)
    return True
