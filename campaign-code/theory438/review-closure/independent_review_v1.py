"""Read-only independent audit of the actual Theory438 closure staging.

Does not install ledger data, admit mathematics, open Theory439, or replay old
mathematical tests. The immutable canonical event semantics are used to compare
the exact before/after question state; watch changes are rebuilt independently.
"""
from pathlib import Path
from hashlib import sha256
import copy
import json
import sys

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
P = 'campaign-code/theory438/'
S = P + 'continuity/staged-v2/'
OPERATIONAL = 'search-native-policy-migration-437'
checks = []
read_pins = {}


def read(path):
    return json.loads((ROOT / path).read_bytes())


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def require(test, name, **details):
    if not test:
        raise AssertionError(name)
    checks.append(dict(check=name, status='PASS', **details))


def verify(ref):
    staged = ROOT / S / 'staged-publication' / ref['path']
    raw = staged.read_bytes() if staged.is_file() else (ROOT / ref['path']).read_bytes()
    actual = dict(path=ref['path'], bytes=len(raw), sha256=sha256(raw).hexdigest())
    assert actual == {k:ref[k] for k in ('path', 'bytes', 'sha256')}, ref['path']
    read_pins[ref['path']] = actual


def all_pins(value):
    if type(value) is dict:
        if {'path', 'bytes', 'sha256'} <= value.keys():
            verify(value)
        else:
            for child in value.values():
                all_pins(child)
    elif type(value) is list:
        for child in value:
            all_pins(child)


def strict_zeros(value):
    if type(value) is dict:
        for key, child in value.items():
            if key in ('automatic_promotions', 'deferred_execution_credit'):
                assert type(child) is int and child == 0, (key, child)
            strict_zeros(child)
    elif type(value) is list:
        for child in value:
            strict_zeros(child)


opening = read(P + 'continuity/execution-scope-v1.json')
plan = read(P + 'root/closure-plan-v2.json')
contract = read(P + 'continuity/prospective-contract-v1.json')
stage = read(S + 'staging-manifest.json')
executed = read(S + 'executed-detour-scope.json')
successor = read(S + 'successor-execution-scope.json')
conservation = read(S + 'successor-conservation-scope.json')
facets = read(P + 'root/facet-handoff-v2.json')
backlog = read('theory438-discovery-backlog-v1.json')
runtime = read(P + 'review-runtime/public-review-v2.json')
objects = [opening, plan, stage, executed, successor, conservation, facets, backlog]
for obj in objects:
    strict_zeros(obj)
    all_pins(obj)
require(True, 'literal evidence pins and exact integer-zero authority fields', pins=len(read_pins))
require(plan['approved'] is True and plan['template_only'] is False and
        plan['adjudicated_by'] == 'root', 'actual root plan, not scheduling template')

sys.path.insert(0, str(ROOT / 'campaign-code/theory424/ledger-engineering'))
from segmented_ledger_v1 import LedgerSnapshot
from research_commitments_segmented_v1 import load_canonical
canonical, cache, before_checker = load_canonical()
snapshot = LedgerSnapshot(ROOT, opening['opening_prefix']['manifest'])
before_events = list(snapshot.iter_events())
snapshot.finish()
before = canonical.project(before_events)
suffix_raw = (ROOT / (S + 'events.jsonl')).read_bytes()
suffix = [json.loads(line) for line in suffix_raw.splitlines()]
strict_zeros(suffix)
after_events = before_events + suffix
overlay_base = ROOT / S / 'staged-publication'
overlay = {str(p.relative_to(overlay_base)):p.read_bytes()
           for p in overlay_base.rglob('*') if p.is_file()}
staged_snapshot = LedgerSnapshot(ROOT, stage['proposed_manifest'], overlay=overlay)
require(list(staged_snapshot.iter_events()) == after_events,
        'staged segmented manifest represents the literal preserved prefix plus exact suffix')
staged_snapshot.verify_prefix(opening['opening_prefix'], 6060)
staged_snapshot.finish()
after = canonical.project(after_events)
require(len(before_events) == 6060 and len(before) == 492 and
        sum(v['status'] != 'closed' for v in before.values()) == 279,
        'exact opening canonical projection', events=6060, commitments=492, pending=279)
require(len(suffix) == 5 and [e['sequence'] for e in suffix] == list(range(6061,6066))
        and [e['event'] for e in suffix] == ['change'] + ['attempt'] * 4,
        'exact append-only suffix: one change and four attempts; no registrations')
require(set(after) == set(before), 'no question dropped or invented')
attempts = {e['commitment_id']:e for e in suffix if e['event'] == 'attempt'}
require(set(attempts) == set(opening['active_commitment_ids']) == set(plan['attempts']),
        'every active question receives one actual attempt')
require(all(suffix[0][k] == plan['change'][k] for k in ('reason','changes','evidence')),
        'staged change equals the actual root plan')
for cid, event in attempts.items():
    require(all(event[k] == plan['attempts'][cid][k] for k in
            ('outcome','result','next_action','evidence','atlas_disposition','revisit_triggers')),
            'staged attempt equals the actual root plan: ' + cid)
closed = {cid for cid,e in attempts.items() if e['outcome'] == 'closed'}
require(closed == {OPERATIONAL} and all(e['outcome'] == 'partial'
        for cid,e in attempts.items() if cid != OPERATIONAL),
        'only bounded operational dependency closes; all three broad mathematics parents remain pending')
require(attempts[OPERATIONAL]['completion_test_addressed'] ==
        before[OPERATIONAL]['completion_test'] ==
        contract['active_commitments'][OPERATIONAL]['completion_test'],
        'closed operational question addresses its unchanged original completion predicate')
for cid in attempts:
    require(attempts[cid]['question_addressed'] == before[cid]['question'],
            'unchanged registered question: ' + cid)
    require(attempts[cid]['sequence'] > after[cid]['revisit_after'],
            'attempt follows all watched changes: ' + cid)
deferred = set(opening['deferred_commitment_ids'])
require(len(deferred) == 275 and set(successor['deferred_commitment_ids']) == deferred,
        'all 275 original deferred IDs retained exactly')
for cid in deferred:
    assert {k:v for k,v in before[cid].items() if k != 'revisit_after'} == {
        k:v for k,v in after[cid].items() if k != 'revisit_after'}, cid
require(True, 'all original deferred question/completion/facet/status/attempt state unchanged')

# Rebuild watch matching here, without the campaign gate or stager helper.
fresh = {}
for event in suffix:
    change = event['changes']
    for cid in sorted(deferred):
        item = after[cid]
        hits = (
            bool(set(item['watch_lines']) & set(change['lines'])) or
            ('all-lines' in item['watch_lines'] and bool(change['lines'] or change['inputs'])) or
            bool(set(item['watch_inputs']) & set(change['inputs'])) or
            bool(set(item['dependencies']) & set(change['commitment_ids'])) or
            cid in change['commitment_ids'])
        if hits:
            fresh.setdefault(cid, []).append(event['sequence'])
handoff = copy.deepcopy(opening['inherited_deferred_watch_changes'])
for cid, sequences in fresh.items():
    handoff.setdefault(cid, []).extend(sequences)
require(executed['closure']['new_deferred_watch_changes'] == fresh and
        executed['closure']['deferred_watch_changes'] == handoff and
        successor['inherited_deferred_watch_changes'] == handoff,
        'independently rebuilt inherited and new watched-change handoff',
        inherited=len(opening['inherited_deferred_watch_changes']), newly_watched=len(fresh),
        conserved=len(handoff))
require(successor['activated_from_deferred_watch_changes'] ==
        opening['activated_from_deferred_watch_changes'],
        'activated operational historical watch retained separately')

pending = {cid for cid,item in after.items() if item['status'] != 'closed'}
require(len(after) == 492 and len(pending) == 278 and
        sum(item['status'] == 'closed' for item in after.values()) == 214,
        'final canonical counts', events=6065, commitments=492, closed=214, pending=278)
require(set(conservation['carried_commitment_ids']) == pending and
        set(conservation['must_attempt_commitment_ids']) == pending and
        set(successor['active_commitment_ids']) == set(attempts) - {OPERATIONAL} and
        pending == deferred | set(successor['active_commitment_ids']),
        'complete successor partition with three active and 275 deferred')
for key in ('inherited_complete_scope', 'authorized_detour', 'return_condition'):
    require(successor[key] == opening[key], 'successor preserves ' + key)
require(successor['continuation_gate_required'] is True and successor['closure'] is None and
        successor['user_acceptance_recorded'] is False and
        successor['full_frontier_execution_claimed'] is False,
        'successor remains unopened; no paper acceptance or full-frontier execution')

for cid in set(attempts) - {OPERATIONAL}:
    current = facets['facets'][cid]
    expected = contract['active_commitments'][cid].get('facets', [])
    require(set(expected) <= {f['facet'] for f in current},
            'all registered named facets retained: ' + cid)
    require(all(f['result'] and f['next_test'] for f in current),
            'each mathematical facet has result and concrete next test: ' + cid)
require(facets['full_parent_closed'] is False and backlog['user_acceptance'] is False,
        'scoped facet results do not close broader parents or accept paper')

initial_effort = read(P + 'root/effort-reconciliation-v1.json')
final_effort = read(P + 'root/effort-final-v1.json')
require(sum(t['units'] for t in initial_effort['tasks']) == 40 and
        sum(t['implementation'] for t in initial_effort['tasks']) == 14 and
        sum(t['units'] for t in final_effort['added_units']) == 4 and
        final_effort['actual_units'] == 44 and final_effort['implementation_units'] == 14 and
        4 * final_effort['implementation_units'] >= final_effort['actual_units'],
        'once-counted estimated paper-to-execution allocation exceeds 25 percent',
        implementation_units=14, total_units=44)
require(final_effort['administration_and_writing_excluded'] is True and
        plan['paper_to_execution']['administration_and_writing_excluded'] is True,
        'reading, administrative writing, companion receipts and review earn no implementation numerator')
halo = read(P + 'blind-halo/advisory-v1.json')
require(len(halo['sentinels']) >= 4 and halo['bounds']['queries'] == 5 and
        all(halo['blinding'][k] is False for k in (
        'campaign438_proposals_read', 'campaign438_successor_narratives_read',
        'new_literature_suggestions_read')), 'fresh blind benchmark pass with orthogonal surprise')
source = read(P + 'root/source-context-v1.json')
require(len(source['fresh_roles']) >= 3 and source['mirrors_read_only'] is True and
        source['source_mirror_downloads'] == 0, 'fresh source/adaptor roles and read-only corpus mirror')
trajectory = read(P + 'root/trajectory-evaluation-v1.json')
require(trajectory['training'] is False and trajectory['independent_new_training_families'] == 0 and
        trajectory['companion_receipts_not_independent_samples'] is True and
        trajectory['effective_lineages'] == 3,
        'trajectory lane evaluated with honest sample, leakage and no-training boundaries')
type_review = read(P + 'review-runtime/independent-closure-review-v2.json')
require(type_review['status'] == 'PASS-ADVISORY' and
        type_review['gate'] == pin(P+'continuity/detour_closure_gate_v2.py') and
        type_review['stager'] == pin(P+'continuity/stage_closure_v2.py') and
        len(type_review['tests']) == 21, 'independent type-guard review applies to exact staged implementation')
require(str(runtime['status']).startswith('PASS'), 'actual final public runtime receipt exists and passes')
require(runtime['configuration'] == pin('theory438-search-current-v2.json'),
        'final runtime receipt binds the exact final v2 configuration')
all_pins({k:v for k,v in runtime.items() if k != 'aliases_before_and_after'})
for alias, frozen in [('search-current.json', 'theory437-search-current-v2.json'),
                      ('search-manual.md', 'theory437-search-manual-v2.md')]:
    historical = runtime['aliases_before_and_after'][alias]
    target = pin(frozen)
    require(historical['bytes'] == target['bytes'] and historical['sha256'] == target['sha256'],
            'historical runtime alias snapshot matches immutable pre-activation version: ' + alias)
require(cache.trail(cache.CHECKER) == before_checker,
        'canonical checker unchanged during independent projection')

result = dict(schema='Theory438IndependentClosureCoverage-v1', status='PASS-ADVISORY',
    role='fresh independent closure and complete commitment coverage reviewer',
    checks=checks, mathematical_proofs_replayed=False, historical_evidence_replayed=False,
    ledger_installed=False, successor_opened=False, root_adjudicated=False,
    runtime_receipt=pin(P+'review-runtime/public-review-v2.json'),
    reviewed_inputs=[pin(p) for p in [P+'root/prepare_closure_v2.py',
        P+'root/normalize_closure_dispositions_v2.py',
        P+'root/closure-plan-v2.json', P+'continuity/stage_closure_v2.py',
        P+'continuity/detour_closure_gate_v2.py', S+'staging-manifest.json',
        S+'events.jsonl', S+'executed-detour-scope.json',
        S+'successor-conservation-scope.json', S+'successor-execution-scope.json',
        P+'root/facet-handoff-v2.json', P+'root/effort-final-v1.json',
        'theory438-discovery-backlog-v1.json']],
    evidence_pin_count=len(read_pins), automatic_promotions=0)
target = HERE / 'coverage-review-v1.json'
raw = (json.dumps(result, indent=2, sort_keys=True)+'\n').encode()
assert not target.exists() or target.read_bytes() == raw
target.write_bytes(raw)
print(json.dumps({k:result[k] for k in ('status','evidence_pin_count','ledger_installed',
    'successor_opened','automatic_promotions')}, indent=2))
