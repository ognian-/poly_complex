"""Independent pure Theory400 routing review; never stages or opens a campaign."""
from pathlib import Path
from hashlib import sha256
import gzip, importlib.util, json, sys
sys.dont_write_bytecode = True
R = Path(__file__).resolve().parents[3]
D = Path(__file__).parent
INPUTS = {}
def need(ok, why):
    if not ok: raise ValueError(why)
def pin(path):
    raw = (R/path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())
def read(ref):
    if isinstance(ref, str): ref = pin(ref)
    need(pin(ref['path']) == ref, 'Changed input: '+ref['path'])
    INPUTS[ref['path']] = ref
    raw = (R/ref['path']).read_bytes()
    return json.loads(gzip.decompress(raw) if ref['path'].endswith('.gz') else raw)

routing_ref = pin('campaign-code/theory400/continuity-opening/routing-candidate-v1.json')
need(routing_ref['sha256'] == '653b63c241163abf1ca7f468730bbde9abfc82a80fcbe44329d7ff0083a936ea', 'Wrong frozen candidate')
route = read(routing_ref)
seal = read('campaign-code/theory400/continuity-opening/seal-v1.json')
for ref in seal['files']:
    need(pin(ref['path']) == ref, 'Changed continuity sealed artifact')
    INPUTS[ref['path']] = ref
manifest = read('campaign-code/theory399-402/engineering/captures-v3/theory400/capture-manifest-v1.json')
capture = read(manifest['outputs']['campaign-code/theory400/prep/predecessor-capture-v1.json']['preview'])
portfolio = read(capture['inputs']['portfolio'])
sources = read(capture['inputs']['literal_and_supplemental_sources'])
coverage = read(capture['inputs']['current_coverage'])
selected = read(route['selected_records'])
historical = read(route['historical_ownership'])
inventory = read(route['complete_inventory'])
need(route['root_adjudicated'] is False and route['root_adoption_required'] is True and route['automatic_promotions'] == 0, 'Unexpected candidate authority')
for lane in route['lanes']:
    for field in ('test_ordinals', 'literal_source_action_ordinals', 'supplemental_source_ids', 'binding_pairs'):
        need(route['lanes'][lane][field] == historical['lanes'][lane][field], 'Inherited ownership changed')
for test, record, row in zip(portfolio['tests'], selected['records'], inventory['tests'], strict=True):
    need(test['ordinal'] == record['ordinal'] == row['ordinal'], 'Current ordinal changed')
    need(test['actual_receiver'] == record['actual_receiver'] == row['actual_receiver'], 'Current receiver changed')
    need(test['current_qualified_guards'] == record['guards'] == row['current_guards'], 'Current guard changed')
    need(test['current_exact_residuals'] == [record['remaining_operand']] == row['current_exact_residuals'], 'Current residual changed')
    need(test['next_exact_test'] == record['next_exact_test'] == row['next_exact_test'], 'Current next test changed')
    need(record['id'] in test['consumes_record_ids'], 'Current result identity missing')
need(len(portfolio['tests']) == len(selected['records']) == len(inventory['tests']) == 75, 'Incomplete current portfolio')

implementation = 'campaign-code/theory399-402/engineering/prepare_opening_v3.py'
sys.path.insert(0, str((R/implementation).parent))
spec = importlib.util.spec_from_file_location('t400_independent_renderer', R/implementation)
module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
assignments, counts = module.renderer.assignments(capture, route, portfolio, sources, coverage)
need(counts == dict(tests=75, literal_sources=46, supplemental_sources=27, bindings=2288), 'Renderer counts differ')
lane_counts = {}
for lane, assignment in assignments.items():
    ordinals = route['lanes'][lane]['test_ordinals']
    need(assignment['tests'] == [t for t in portfolio['tests'] if t['ordinal'] in ordinals], 'Changed full current test')
    need(assignment['root_adopted'] is False and assignment['root_adoption_required'] is True, 'Advisory promoted')
    exact_pairs = [[coverage['rows'][i]['commitment_id'], coverage['rows'][i]['facet_id']] for i in assignment['binding_row_indices']]
    need(exact_pairs == assignment['binding_pairs'], 'Wrong compact row positions')
    size = len(module.adapter.base.encode(assignment))
    need(size < 1_000_000, 'Renderer compact artifact limit exceeded')
    lane_counts[lane] = dict(tests=len(assignment['tests']), bindings=len(exact_pairs), rendered_bytes=size)
del coverage

root = 'campaign-code/theory400/root/'
evidence = {name: pin(path) for name,path in dict(
    goal=root+'active-goal-receipt-v1.json',
    blind_seal='campaign-code/theory400/blind/manifest-v1.json',
    blind_adjudication=root+'blind-adjudication-v1.json',
    mathematical_scope=root+'mathematical-scope-v1.md',
    baseline_observation=root+'baseline-observation-v1.json',
    prospective_effort_budget=root+'prospective-effort-budget-v1.json').items()}
need(route['current_root_scope'] == evidence['mathematical_scope'] and route['prospective_effort_budget'] == evidence['prospective_effort_budget'], 'Current root scope or budget differs')
blind = read(evidence['blind_seal']); adopted = read(evidence['blind_adjudication'])
need(blind['campaign'] == 400 and blind['complete_blind_packet'] is True and adopted['seal'] == evidence['blind_seal'] and adopted['root_adjudicated'] is True, 'Blind packet not exact and root adopted')
budget = read(evidence['prospective_effort_budget'])
module.adapter.base.current_budget(400, evidence)
old = read(capture['predecessor_pointer'])
goal = read(evidence['goal'])['goal']; old_goal = read(old['campaign_goal'])['goal']
module.adapter.base.goal_gate(400, goal, old_goal, dict(evidence, requested_campaign_count=4, authorized_campaigns=[399,400,401,402]), old)
observation = read(evidence['baseline_observation'])
need(observation['baseline_commit'] == capture['repository_commit'] and observation['clean_tree_observed_before_campaign_writes'] is True, 'Wrong actual baseline observation')
for ref in INPUTS.values(): need(pin(ref['path']) == ref, 'Input changed during review')
report = dict(schema='Theory400IndependentOpeningRoutingReview-v1', status='PASS-ADVISORY', implementation=pin(str(Path(__file__).relative_to(R))), renderer=pin(implementation),
    routing=routing_ref, continuity_seal=pin('campaign-code/theory400/continuity-opening/seal-v1.json'), capture_manifest=pin('campaign-code/theory399-402/engineering/captures-v3/theory400/capture-manifest-v1.json'),
    counts=counts, additional_inventory_counts=route['complete_counts'], rendered_lane_counts=lane_counts, root_opening_evidence=evidence,
    all75_current_receivers_guards_residuals_and_next_tests_exact=True, historical_ownership_unchanged=True, complete_full_test_dictionaries_exact=True,
    binding_positions_resolved_from_exact_current_pairs=True, all_assignment_artifacts_below_one_megabyte=True,
    blind_packet_frozen_and_root_adopted=True, same_active_goal=True, current_budget_guard_pass=True,
    campaign_opened=False, authority_writes_performed=False, mathematical_research_credit=0, automatic_promotions=0,
    remaining=['Root clones/adopts exact routing candidate', 'Root runs prepared opening preview and reviews/installs actual opening'])
out = D/'routing-review-v1.json'; need(not out.exists(), 'Review already exists')
out.write_text(json.dumps(report, indent=2, sort_keys=True)+'\n')
print(json.dumps(pin(str(out.relative_to(R))))); print(json.dumps(dict(status='PASS-ADVISORY', counts=counts, lanes=lane_counts)))
