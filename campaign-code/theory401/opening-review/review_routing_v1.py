"""Independent pure Theory401 routing review; never stages or opens a campaign."""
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

routing_ref = pin('campaign-code/theory401/continuity-opening/routing-candidate-v1.json')
need(routing_ref['sha256'] == 'e2b571e4166ef3ed906f4c3651d4cdfb2037937ace806c5cd500acc20171eed7', 'Wrong frozen candidate')
route = read(routing_ref)
seal = read('campaign-code/theory401/continuity-opening/seal-v1.json')
for ref in seal['files']:
    need(pin(ref['path']) == ref, 'Changed continuity sealed artifact')
    INPUTS[ref['path']] = ref
manifest = read('campaign-code/theory399-402/engineering/captures-v3/theory401/capture-manifest-v1.json')
capture = read(manifest['outputs']['campaign-code/theory401/prep/predecessor-capture-v1.json']['preview'])
portfolio = read(capture['inputs']['portfolio'])
sources = read(capture['inputs']['literal_and_supplemental_sources'])
coverage = read(capture['inputs']['current_coverage'])
selected = read(route['selected_records'])
historical = read(route['historical_ownership'])
inventory = read(route['complete_inventory'])
need(route['root_adjudicated'] is False and route['root_adoption_required'] is True and route['automatic_promotions'] == 0, 'Unexpected candidate authority')
for lane in route['lanes']:
    for field in ('test_ordinals', 'literal_source_action_ordinals', 'supplemental_source_ids', 'binding_pairs'):
        old_values = historical['lanes'][lane][field]
        if field == 'supplemental_source_ids':
            need(route['lanes'][lane][field][:len(old_values)] == old_values, 'Inherited source owner prefix changed')
        else:
            need(route['lanes'][lane][field] == old_values, 'Inherited ownership changed')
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
spec = importlib.util.spec_from_file_location('t401_independent_renderer', R/implementation)
module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
assignments, counts = module.renderer.assignments(capture, route, portfolio, sources, coverage)
need(counts == dict(tests=75, literal_sources=46, supplemental_sources=29, bindings=2288), 'Renderer counts differ')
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

root = 'campaign-code/theory401/root/'
evidence = {name: pin(path) for name,path in dict(
    goal=root+'active-goal-receipt-v1.json',
    mathematical_scope=root+'mathematical-scope-v1.md',
    baseline_observation=root+'baseline-observation-v1.json',
    prospective_effort_budget=root+'prospective-effort-budget-v1.json').items()}
need(route['current_root_scope'] == evidence['mathematical_scope'] and route['prospective_effort_budget'] == evidence['prospective_effort_budget'], 'Current root scope or budget differs')
root_review=read('campaign-code/theory401/opening-review/root-inputs-review-v1.json')
need(root_review['status']=='PASS-ADVISORY' and root_review['evidence']=={k:v for k,v in evidence.items()if k!='mathematical_scope'} and root_review['mathematical_scope']==evidence['mathematical_scope'],'Current root review does not bind these inputs')
need(route['current_coverage']==capture['inputs']['current_coverage'] and route['complete_scope']==capture['complete_predecessor_scope'],'Routing changed complete inherited scope/coverage')
need(route['selected_records']==capture['predecessor_root_inputs']['selected_records'],'Routing uses stale selected records')
need(route['complete_counts']['discovery_consumer_pairs']==968 and route['complete_counts']['source_consumer_mappings']==211 and route['complete_counts']['discovery_groups']==200,'Complete consumer inventory changed')
need({x for lane in route['lanes'].values()for x in lane['supplemental_source_ids']}=={x['id']for x in sources['additional_source_followups']},'Supplemental ownership missing')
need(route['lanes']['geometry']['supplemental_source_ids'][-1]=='lipman-1969-rational-singularities' and route['lanes']['root-cantor']['supplemental_source_ids'][-1]=='puchta-2002-fabry-gap','New source owner differs')
for ref in INPUTS.values(): need(pin(ref['path']) == ref, 'Input changed during review')
report = dict(schema='Theory401IndependentOpeningRoutingReview-v1', status='PASS-ADVISORY', implementation=pin(str(Path(__file__).relative_to(R))), renderer=pin(implementation),
    routing=routing_ref, continuity_seal=pin('campaign-code/theory401/continuity-opening/seal-v1.json'), capture_manifest=pin('campaign-code/theory399-402/engineering/captures-v3/theory401/capture-manifest-v1.json'),
    counts=counts, additional_inventory_counts=route['complete_counts'], rendered_lane_counts=lane_counts, root_opening_evidence=evidence,
    all75_current_receivers_guards_residuals_and_next_tests_exact=True, historical_ownership_unchanged=True, new_source_owners_explicit=True, complete_full_test_dictionaries_exact=True,
    binding_positions_resolved_from_exact_current_pairs=True, all_assignment_artifacts_below_one_megabyte=True,
    blind_packet_frozen_and_root_adopted=False, blind_content_consumed=False, same_active_goal=True, current_budget_guard_pass=True,
    campaign_opened=False, authority_writes_performed=False, mathematical_research_credit=0, automatic_promotions=0,
    remaining=['Blind seal and root adjudication', 'Root clones/adopts exact routing candidate', 'Root runs prepared opening preview and reviews/installs actual opening'])
out = D/'routing-review-v1.json'; need(not out.exists(), 'Review already exists')
out.write_text(json.dumps(report, indent=2, sort_keys=True)+'\n')
print(json.dumps(pin(str(out.relative_to(R))))); print(json.dumps(dict(status='PASS-ADVISORY', counts=counts, lanes=lane_counts)))
