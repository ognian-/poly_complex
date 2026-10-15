"""Actual successor input-selection checks; no root publication or claim promotion."""
from pathlib import Path
from hashlib import sha256
import json,gzip,sys
D=Path(__file__).resolve().parent
R=D.parents[2]
sys.path.insert(0,str(D))
import prepare_opening_scope_v1 as opening
cap=opening.read('campaign-code/theory415/publication-engineering/predecessor-input-pins-v1.json');roles=cap['roles']
scope=opening.checked(roles['complete_successor']);portfolio=opening.checked(roles['successor_portfolio']);continuity=opening.checked(roles['continuity_advisory'])
refs={k:portfolio[k] for k in ['complete_binding_handoff','complete_receiver_routing','new_discovery_handoff','source_followups','source_consumer_probes']}
values={k:opening.checked(v) for k,v in refs.items()}
variants=opening.checked(continuity['literal_variant_adjudications']);quals=opening.checked(roles['qualifications'])
counts=opening.derive_inventory(scope,portfolio,quals,values['source_followups'],values['source_consumer_probes'],values['new_discovery_handoff'],values['complete_receiver_routing'],variants)
routing={k:v['ordinal_list'] for k,v in scope['assignments'].items()}
opening.validate_routing(routing,portfolio['tests'])
literal=opening.literal_role_views(routing,portfolio['tests'],values['complete_binding_handoff']['rows'],values['complete_receiver_routing']['rows'],refs['complete_binding_handoff'],refs['complete_receiver_routing'],roles['successor_portfolio'])
discovery=opening.discovery_role_views(routing,portfolio['tests'],values['new_discovery_handoff'],refs['new_discovery_handoff'])
context=opening.exact_complete_contexts(scope,cap,opening.checked,opening.context_inventory)
assert counts['pending_pairs']==2275 and counts['completed_input_pairs']==155 and counts['pending_contexts']==5070 and counts['completed_contexts']==283
assert counts['discovery_groups']==767 and counts['discovery_consumer_pairs']==4022 and counts['active_sources']==144 and counts['source_consumer_pairs']==761
assert sum(len(v) for v in discovery.values())==4022
print(json.dumps(dict(schema='Theory415OpeningActualInventoryChecks-v1',status='PASS-ADVISORY',counts=counts,exact_context_inventory=context,role_counts={role:dict(tests=len(routing[role]),owned_literal=len(v['owned_literal_binding_indices']),watched_literal=len(v['watched_literal_binding_indices']),peer_only_owned=len(v['peer_only_owned_bindings']),discovery_consumers=len(discovery[role]))for role,v in literal.items()},raw_literal_rows_are_historical=True,source_execution_credit=0,mathematical_execution_credit=0,automatic_promotions=0),sort_keys=True,indent=2))
