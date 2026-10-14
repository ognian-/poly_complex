"""Independent, read-only publication count audit; writes only its advisory folder."""
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
import gzip
import json
import re
import sys

R = Path(__file__).resolve().parents[3]
O = Path(__file__).parent
D = 'campaign-code/theory413/'
H = D + 'root/'
checked = {}
cache = {}

def canonical(x):
    return (json.dumps(x, sort_keys=True, separators=(',', ':'), ensure_ascii=False) + '\n').encode()

def pin(path):
    raw = (R / path).read_bytes()
    value = dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())
    if path in checked:
        assert checked[path] == value, ('Changed audit input', path)
    checked[path] = value
    return value

def read(value):
    path = value['path'] if isinstance(value, dict) else value
    actual = pin(path)
    if isinstance(value, dict):
        assert actual == {k: value[k] for k in actual}
    if path not in cache:
        raw = (R / path).read_bytes()
        cache[path] = json.loads(gzip.decompress(raw) if path.endswith('.gz') else raw)
    return cache[path]

def pair(row):
    return row['commitment_id'], row['facet_id']

scope = read(H + 'execution-scope-v1.json')
qualification = read(H + 'count-semantics-qualification-v1.json')
coverage = read(qualification['coverage'])
qualified = read(qualification['qualified_coverage'])
opening = read(scope['operative_binding_view'])
admission = read(qualification['binding_completion_admission'])
lifecycle = read(qualification['local_debt_lifecycle'])
prior_lifecycle = read(scope['local_debt_lifecycle'])
inventory = read(D + 'opening-continuity/inventory-v1.json')
full_inventory = read(inventory['complete_inputs']['complete_context_inventory'])

# Reconstruct any append-only discussion occurrences from their exact provenance.
# The old local occurrence_index is never used as a global array position.
historical = read(scope['complete_inputs']['historical_contexts'])
contexts = list(historical['contexts'])
existing = {(r.get('manifest', {}).get('path'), r.get('json_pointer')): r
            for r in contexts if r.get('manifest') and r.get('json_pointer')}
extension_refs = []
new_context_refs = []
seen = set()
for ref in scope.get('question_addenda', []):
    addendum = read(ref)
    has_contexts = False
    for qi, row in enumerate(addendum['rows']):
        for name, additions in row['additions'].items():
            match = re.fullmatch(r'root_theory([1-9][0-9]*)_discussion_contexts', name)
            if match is None:
                continue
            has_contexts = True
            campaign = int(match[1])
            assert campaign <= 413
            for j, item in enumerate(additions):
                pointer = '/rows/' + str(qi) + '/additions/' + name + '/' + str(j)
                identity = ref['path'], pointer
                assert identity not in seen
                seen.add(identity)
                record = dict(commitment_id=row['commitment_id'], facet_id=item['facet_id'],
                              document='theory' + str(campaign) + '-discussion-context-addendum',
                              manifest=ref, json_pointer=pointer, full_record_preserved=True,
                              canonical_bytes=len(canonical(item)), canonical_sha256=sha256(canonical(item)).hexdigest())
                if identity in existing:
                    assert all(existing[identity].get(k) == v for k, v in record.items())
                else:
                    record['occurrence_index'] = len(contexts)
                    contexts.append(record)
    if has_contexts:
        extension_refs.append(ref)
        if addendum['campaign'] == 413:
            new_context_refs.append(ref)
assert contexts == full_inventory['contexts']
assert len(new_context_refs) <= 1
assert qualification['discussion_context_addendum'] == (new_context_refs[0] if new_context_refs else None)

grouped = defaultdict(list)
for position, row in enumerate(contexts):
    grouped[pair(row)].append(position)
historical_pairs = set(grouped)
opening_pairs = {tuple(p) for p in opening['operative_pairs']}
old_completed = {pair(r) for r in prior_lifecycle['completed_bindings']}
assert old_completed == {tuple(p) for p in opening['completed_local_pairs']}
assert historical_pairs == {tuple(p) for p in opening['all_historical_pairs']}
assert not opening_pairs & old_completed
assert historical_pairs == opening_pairs | old_completed
accepted = admission['completed_bindings']
closed = {pair(r) for r in accepted}
assert len(closed) == len(accepted) and closed <= opening_pairs
assert lifecycle['completed_bindings'] == prior_lifecycle['completed_bindings'] + accepted
assert all(r['full_literal_predicate_proved'] and not r['full_parent_closed'] for r in accepted)
assert all(r['new_mathematical_proof_credit'] == r['new_execution_credit'] == 0 for r in accepted)
pending = opening_pairs - closed
now_completed = old_completed | closed
assert {pair(r) for r in lifecycle['completed_bindings']} == now_completed
assert len(coverage['rows']) == len(opening_pairs)
assert {pair(r) for r in coverage['rows']} == opening_pairs
for row in coverage['rows']:
    assert row['all_context_indices'] == grouped[pair(row)]
    assert row['facet_closed'] is (pair(row) in closed)
    assert row['broader_parent_closed'] is False
for row in accepted:
    assert row['all_context_indices'] == grouped[pair(row)]

def positions(pairs):
    values = [i for p in pairs for i in grouped[p]]
    assert len(values) == len(set(values))
    return set(values)

all_positions = set(range(len(contexts)))
opening_positions, old_positions = positions(opening_pairs), positions(old_completed)
active_positions, completed_positions = positions(pending), positions(now_completed)
recovered_positions = positions(closed)
assert not opening_positions & old_positions and opening_positions | old_positions == all_positions
assert not active_positions & completed_positions and active_positions | completed_positions == all_positions
assert recovered_positions == opening_positions - active_positions == completed_positions - old_positions
counts = dict(historical_bindings=len(historical_pairs), historical_contexts=len(contexts),
              opening_investigated_bindings=len(opening_pairs), opening_investigated_contexts=len(opening_positions),
              inherited_completed_bindings=len(old_completed), inherited_completed_contexts=len(old_positions),
              new_completed_bindings=len(closed), new_completed_contexts=len(recovered_positions),
              successor_pending_bindings=len(pending), successor_pending_facets=len({f for c, f in pending}),
              successor_active_contexts=len(active_positions), successor_completed_bindings=len(now_completed),
              successor_completed_contexts=len(completed_positions))
assert qualification['derived_counts'] == counts
assert qualified['rows'] == coverage['rows']
allowed = {'active_contexts', 'completed_input_contexts', 'root_adoption_required', 'original_coverage',
           'count_header_semantics', 'inherited_completed_contexts', 'newly_completed_contexts',
           'opening_investigation_bindings', 'opening_investigation_contexts', 'completed_local_bindings',
           'successor_completed_contexts', 'successor_pending_bindings', 'successor_pending_contexts'}
changed = {k for k in set(coverage) | set(qualified) if coverage.get(k) != qualified.get(k)}
assert changed <= allowed
assert qualified['active_contexts'] == len(opening_positions)
assert qualified['completed_input_contexts'] == len(old_positions)
assert qualified['successor_pending_contexts'] == len(active_positions)
assert qualified['successor_completed_contexts'] == len(completed_positions)

# Source identities and source-consumer links are different cardinalities.
portfolio = read(H + 'successor-test-portfolio-v1.json')
sources = read(portfolio['source_consumer_probes'])
prior_sources = read(inventory['complete_inputs']['source_consumer_probes'])
source_followups = read(portfolio['source_followups'])
source_manifest = read('theory413-source-context-manifest-v1.json')
def source_pair(row):
    return row['source_kind'], row['source_id'], row['consumer_test_ordinal']
source_pairs = {source_pair(r) for r in sources['rows']}
prior_source_pairs = {source_pair(r) for r in prior_sources['rows']}
assert len(source_pairs) == len(sources['rows'])
assert len(prior_source_pairs) == len(prior_sources['rows'])
assert prior_source_pairs <= source_pairs
assert sources['inherited_consumer_pairs'] == len(prior_source_pairs)
assert sources['current_consumer_pairs'] == source_manifest['source_consumer_pairs'] == len(source_pairs)
assert qualification['source_consumer_count_semantics']['actual_current_view'] == portfolio['source_consumer_probes']
assert qualification['source_consumer_count_semantics']['inherited'] == len(prior_source_pairs)
assert qualification['source_consumer_count_semantics']['new'] == len(source_pairs - prior_source_pairs)
assert qualification['source_consumer_count_semantics']['current_total'] == len(source_pairs)
source_counts = dict(inherited=len(prior_source_pairs), current=len(source_pairs),
                     appended=len(source_pairs - prior_source_pairs),
                     source_identities=len(source_followups['source_actions']) + len(source_followups['additional_source_followups']))

# Exercise only the official finalizer's pure check function. No finalizer main,
# publication serialization, official commitment checker or authority writes.
for path in [D + 'publication-engineering/finish_campaign_v5.py',
             D + 'publication-engineering/derive_context_counts_v1.py', H + 'qualify_counts_v1.py']:
    pin(path)
sys.path[:0] = [str(R / D / 'publication-engineering'), str(R / D / 'publication-prep')]
from finish_campaign_v5 import qualified_coverage_counts
history_view = dict(contexts=contexts)
assert qualified_coverage_counts(qualification, coverage, qualified, history_view, opening, lifecycle, admission) == counts
rejected = []
def hostile(label, q=qualification, cov=coverage, view=qualified, life=lifecycle):
    try:
        qualified_coverage_counts(q, cov, view, history_view, opening, life, admission)
    except (AssertionError, ValueError, KeyError):
        rejected.append(label)
    else:
        raise AssertionError(('Accepted hostile count projection', label))
hostile('successor counts substituted for opening header', view={**qualified, 'active_contexts': len(active_positions)})
hostile('one mathematical row removed', view={**qualified, 'rows': qualified['rows'][:-1]})
hostile('one recovered context falsely omitted', q={**qualification, 'newly_completed_contexts': len(recovered_positions) - 1})
hostile('one inherited completion removed', life={**lifecycle, 'completed_bindings': lifecycle['completed_bindings'][1:]})

for path in list(checked):
    pin(path)
report = dict(schema='Theory413IndependentCountQualificationAudit-v1', status='PASS-ADVISORY',
              count_qualification=pin(H + 'count-semantics-qualification-v1.json'), derived_counts=counts,
              source_counts=source_counts, exact_admission_rows=len(accepted), all_context_positions_preserved=True,
              mathematical_rows_unchanged=True, changed_metadata_fields=sorted(changed),
              full_lifecycle_prefix_and_admission_verbatim=True, source_consumer_set_inclusion_verified=True,
              official_finalizer_pure_count_function='PASS', hostile_projection_rejections=rejected,
              input_pins=list(checked.values()), input_pins_stable=True, root_adjudicated=False,
              new_research_credit=0, new_proof_credit=0, new_execution_credit=0, automatic_promotions=0,
              scope='Publication count semantics only; no historical mathematics rerun or authoritative mutation.')
path = O / 'advisory-packet-v1.json'
raw = canonical(report)
assert not path.exists() or path.read_bytes() == raw
path.write_bytes(raw)
print(json.dumps(dict(status=report['status'], counts=counts, source_counts=source_counts,
                     hostile_rejections=len(rejected), input_pins=len(checked), advisory=pin(str(path.relative_to(R)))), indent=2))
