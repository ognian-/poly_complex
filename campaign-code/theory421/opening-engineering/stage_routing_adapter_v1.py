"""Stage an exact read-only successor adapter, without invoking its closure gate."""
from pathlib import Path
from hashlib import sha256
import ast
import difflib
import json
import runpy

HERE = Path(__file__).resolve().parent
env = runpy.run_path(str(HERE / 'stage_opening_helpers_v1.py'))
R, pin, freeze, exact_literals = (env[k] for k in ('R', 'pin', 'freeze', 'exact_literals'))
source = R / 'campaign-code/theory419/publication-engineering/successor-prep/prepare_successor_opening_v1.py'
original = source.read_text()
literals = {
    'Read-only420 opening/role-routing proposal from actual clean closed419.\n\nNo --apply, no output files, no goal mutation, no blind/source work. Root can\nadopt the generated views after fresh420 blind and mathematical adjudication.\nNo input PASS or authority flag is recast as a new execution result.\n': 'Read-only421 opening/role-routing proposal from actual clean closed420.\n\nNo --apply, no output files, no goal mutation, no blind/source work. Root can\nadopt the generated views after fresh421 blind and mathematical adjudication.\nNo input PASS or authority flag is recast as a new execution result.\n',
    'campaign-code/theory419/publication-engineering': 'campaign-code/theory421/opening-engineering/proposed-helpers-v1',
    'campaign-code/theory419/publication-engineering/finish_campaign_v7.py': 'campaign-code/theory420/publication-engineering/finish_campaign_v7.py',
    'Theory419': 'Theory420',
    'Theory419 is not actually closed': 'Theory420 is not actually closed',
    'Exact419 final readiness required': 'Exact420 final readiness required',
    'Changed final419 census needs explicit adapter review': 'Changed exact final420 portfolio partition requires explicit adapter review',
    'Actual419 closure required': 'Actual420 closure required',
    'Root-adopted unopened420 portfolio required': 'Root-adopted unopened421 portfolio required',
    'Explicit420 prospective routing contract required': 'Explicit421 prospective routing contract required',
    'current419questions': 'current420questions',
    'Theory420OpeningRoutingAdvisory-v1': 'Theory421OpeningRoutingAdvisory-v1',
    'Fresh420 blind four-client/orthogonal packet before source work': 'Fresh421 blind four-client/orthogonal packet before source work',
    'Explicit root420 mathematical scope, success criteria, hostile controls and nonclaims': 'Explicit root421 mathematical scope, success criteria, hostile controls and nonclaims',
    'Use reviewed current419 opening publisher with explicit420 identities and historical-plus-current discussion carry; no global numeral replacement': 'Use reviewed current420 opening publisher with explicit421 identities and historical-plus-current discussion carry; no global numeral replacement',
}
result = exact_literals(original, literals)
blocks = [
    ("pointer.get('campaign_index')==2", "pointer.get('campaign_index')==3", 1),
    ("(ready.get('campaign'),ready.get('successor_campaign'))==(419,420)", "(ready.get('campaign'),ready.get('successor_campaign'))==(420,421)", 1),
    ("need(counts==dict(tests=89,literal_bindings=2272,source_identities=173,source_consumer_pairs=1131,discovery_identities=1004,discovery_consumer_pairs=5474,discussion_identities=5,discussion_consumer_pairs=54),", "need(counts['tests']==89 and counts['literal_bindings']==portfolio['counts']['bindings']==2272 and counts['source_identities']==portfolio['counts']['literal_source_actions']+portfolio['counts']['supplemental_sources'] and counts['discussion_identities']==5 and counts['discussion_consumer_pairs']==54,", 1),
    ('# Reject before subprocess or input generation if419 has not closed.', '# Reject before subprocess or input generation if420 has not closed.', 1),
    ("closure['campaign']==419", "closure['campaign']==420", 1),
    ("portfolio['successor_campaign']==420", "portfolio['successor_campaign']==421", 1),
    ("contract['campaign']==420 and contract['campaign_index']==3", "contract['campaign']==421 and contract['campaign_index']==4", 1),
    ('campaign=420,previous_campaign=419,campaign_index=3,', 'campaign=421,previous_campaign=420,campaign_index=4,', 1),
]
for before, after, count in blocks:
    assert result.count(before) == count, (before, result.count(before))
    result = result.replace(before, after)
ast.parse(result)
target = HERE / 'prepare_successor_opening_v1.py'
freeze(target, result.encode())
patch = ''.join(difflib.unified_diff(original.splitlines(keepends=True), result.splitlines(keepends=True), fromfile=str(source.relative_to(R)), tofile=str(target.relative_to(R))))
freeze(HERE / 'prepare_successor_opening_v1.py.patch', patch.encode())
manifest = dict(schema='Theory421OpeningRoutingAdapterStage-v1', root_adjudicated=False, automatic_promotions=0,
                source=pin(source), proposed=pin(target), whole_literal_edits=literals,
                explicit_block_edits=[dict(before=b, after=a, occurrences=n) for b, a, n in blocks],
                actual_baseline_captured=False, actual_closure_invoked=False, campaign_opened=False,
                mathematical_execution_credit=0, source_execution_credit=0,
                count_policy='Keep ordered 89 tests, 2272 pending bindings and five discussion identities/54 consumers exact. Derive source and discovery identity/consumer counts from the published successor without carrying predecessor census constants.')
freeze(HERE / 'routing-adapter-stage-map-v1.json', (json.dumps(manifest, sort_keys=True, indent=2, ensure_ascii=False) + '\n').encode())

# Scheduling-only proposal: root may reroute while keeping every test and peer obligation.
root_contract = R / 'campaign-code/theory420/root/prospective-research-contract-v1.json'
contract = json.loads(root_contract.read_bytes())
template = dict(schema='Theory421ProspectiveRoutingTemplate-v1', campaign=421, previous_campaign=420,
                successor_campaign=422, campaign_index=4, authorized_campaigns=[418,419,420,421,422],
                requested_campaign_count=5, automatic_promotions=0, root_adjudicated=False,
                routing_origin=pin(root_contract), role_test_ordinals=contract['role_test_ordinals'],
                historical_owner_roles=contract.get('historical_owner_roles', {}),
                role_names_are_scheduling_not_ontology=True,
                fresh_blind_packet_required_before_sources=True,
                mathematical_scope_requires_fresh_root_adjudication=True,
                planned_effort=dict(total_substantive_units=100, protected_implementation_units=40,
                                    units='prospective allocation units, not actual minutes', actual_hard_floor_percent=25,
                                    planned_range_percent=[35,40],
                                    reason='Reserve actual paper-to-execution work before independent substantive review enlarges the denominator. Administrative preparation has zero research credit.'),
                mathematical_execution_credit=0, source_execution_credit=0)
freeze(HERE / 'routing-template-v1.json', (json.dumps(template, sort_keys=True, indent=2) + '\n').encode())
print(json.dumps(dict(status='ADVISORY-STAGED', adapter=pin(target), routing_template=pin(HERE / 'routing-template-v1.json'), actual_baseline_captured=False, campaign_opened=False)))
