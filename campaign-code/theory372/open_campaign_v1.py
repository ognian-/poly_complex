"""Pin the authorized four-campaign opening; mathematical authority stays separate."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import copy
import json
import subprocess

ROOT = Path(__file__).resolve().parents[2]
BASE = '35203797723872664fd590d346b47c27f1f7eef3'
SCOPE = 'planning/after-theory371/scope-v1.json'

def pin(path):
    p = ROOT / path
    b = p.read_bytes()
    return dict(path=path, bytes=len(b), sha256=sha256(b).hexdigest())

def freeze(path, payload):
    b = (json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode()
    assert len(b) < 100_000_000, path
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.open('xb').write(b)
    return pin(path)

assert subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip() == BASE
assert pin(SCOPE)['sha256'] == '77e60be183aff84cc2e514142170cee0f996c4d24df62a19285f8344456d0338'
config = json.loads((ROOT / 'search-current.json').read_bytes())
raw = (ROOT / 'discovery-frontier/commitments-v1.jsonl').read_bytes()
assert len(raw.splitlines()) == 1155
baseline = dict(
    schema='Theory372PinnedBaseline-v1', campaign=372, repository_commit=BASE,
    clean_tree_observed_before_opening=True,
    clean_tree_observation='Root initial git status --short returned empty at pinned HEAD before fresh agents wrote opening artifacts.',
    observed_utc=datetime.now(timezone.utc).isoformat(),
    complete_inherited_scope=pin(SCOPE), ledger_prefix=pin('discovery-frontier/commitments-v1.jsonl'),
    opening_event_count=1155, atlas=config['current_written_atlas'], grammar=config['current_written_grammar'],
    coordinates=config['current_written_coordinates'], current_configuration=pin('theory371-search-current-v1.json'),
    current_manual=pin('theory371-search-manual-v1.md'),
    benchmark_registry=pin('benchmark-clients/manifest.json'),
    predecessor_chain_validation=pin('theory368-371-chain-validation-v1.json'),
    predecessor_actual_chain=pin('campaign-code/theory368-371/actual-campaign-chain-v1.json'),
    literature_manifest_pins=[pin('literature/september-2026/assignments-manifest.json'), pin('literature/october-2026-high-value/assignments-manifest.json')],
    source_versions=dict(mirrors_read_only=True, openai_math=dict(path='/home/ogi-agent/github/openai/math',
        git_commit=subprocess.check_output(['git', '-C', '/home/ogi-agent/github/openai/math', 'rev-parse', 'HEAD'], text=True).strip()),
        poly_assist=dict(path='/home/ogi-agent/github/poly-assist', ownership='read-only mirror; per-file pins accompany source investigations')),
    original_parents=63, inherited_facets=402, inherited_bindings=1609, literal_source_actions=46,
    all15hard_benchmark_gates_open=True, automatic_promotions=0)
bp = freeze('theory372-baseline.json', baseline)
scope = json.loads((ROOT / SCOPE).read_bytes())
scope['historical_operational_metadata_from372_opening'] = {k: copy.deepcopy(scope[k]) for k in ['scope_id', 'campaign_index', 'execution_status', 'primary_frontier', 'current_manual', 'current_search_configuration']}
scope.update(scope_id='theory372-complete-frontier-v1', campaign_index=372,
    baseline=bp, execution_status='Opening; substantive mathematics and publication not yet executed',
    successor_opened=True, current_manual=pin('theory371-search-manual-v1.md'),
    current_search_configuration=pin('theory371-search-current-v1.json'),
    inherited_complete_successor=pin(SCOPE),
    complete_scope_rule='All63 original questions/tests/actions,402 distinct facets,1609 receiver bindings,4525 full interpretation occurrences and46 literal source actions survive; batches sequence the whole scope.',
    campaign_baseline_requirement='Actual clean committed Theory371 chain checkpoint observed before opening Theory372.')
sp = freeze('campaign-code/theory372/execution-scope-v1.json', scope)
program = dict(schema='FourConsecutiveCampaignPlan-v1', goal=pin('theory372-375-goal-v1.json'),
    initial_baseline=BASE, initial_complete_frontier=pin(SCOPE),
    campaigns=[dict(campaign=i, index=i-371, status='opening' if i == 372 else 'not-opened',
        clean_committed_baseline_required=True,
        frontier_rule='Entire actual predecessor successor plus discoveries and changed watches; no narrowed disjoint slice') for i in range(372, 376)],
    closure_rule='Close each with actual validated synthesis commit and clean tree before successor; close goal after all four and chain synthesis.',
    automatic_promotions=0)
pp = freeze('theory372-375-program-v1.json', program)
freeze('theory372-375-progress-v1.json', dict(schema='FourConsecutiveCampaignProgress-v1',
    goal='Theory372-375', program=pp, actual_completed_campaigns=0,
    current_campaign=372, baseline=bp, complete_execution_scope=sp,
    campaigns=[dict(theory=i, opened=i == 372, closed=False) for i in range(372, 376)],
    status='Authorized opening; no completed campaign claimed', automatic_promotions=0))
print(json.dumps(dict(status='OPENING-PINNED', baseline=bp, complete_scope=sp, program=pp, completed_campaigns=0)))
