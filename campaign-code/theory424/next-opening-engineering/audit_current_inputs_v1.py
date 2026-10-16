"""Read the actual424 root inventory; never capture/open425 or copy evidence."""
import json
from hashlib import sha256
from pathlib import Path
from prepare_next_opening_v1 import HERE,ROOT,Inputs,derive_inventory,execution_view,materialize_tests,canonical,need

def main():
    template=json.loads((HERE/'inputs-template-v1.json').read_bytes());store=Inputs()
    refs={k:template['refs'][k]for k in ['root_input_versions','complete_context_inventory','qualifications']}
    inventory=derive_inventory(store,refs,template['role_test_ordinals'])
    portfolio=store.checked(inventory['successor_portfolio']);view=execution_view(inventory['successor_portfolio'],portfolio)
    resolved=materialize_tests(view,store)
    need(all({k:v for k,v in r.items()if k!='source'}==t for r,t in zip(resolved,portfolio['tests'])),'Original test fields changed')
    output=dict(schema='Theory425OpeningEngineeringActual424ReadOnlyAudit-v1',status='PASS',counts=inventory['counts'],
        inputs=inventory['complete_inputs'],successor_portfolio=inventory['successor_portfolio'],
        exact_test_view_bytes=len(canonical(view)),exact_test_values_preserved=89,
        roles={role:dict(tests=len(template['role_test_ordinals'][role]),owned=len(row['owned_literal_binding_indices']),watched=len(row['watched_literal_binding_indices']),peer_only=len(row['peer_only_owned_bindings']),discovery_consumers=len(inventory['discovery_role_views'][role]))for role,row in inventory['literal_role_views'].items()},
        qualified_manifest_bytes=refs['qualifications']['bytes'],physical_cap_exclusive=100_000_000,
        actual_clean_baseline_observed=False,actual_opening=False,ledger_mutated=False,source_payloads_copied=False,
        mathematical_execution_credit=0,source_execution_credit=0,automatic_promotions=0)
    path=HERE/'actual-readonly-validation-v1.json';need(not path.exists(),'Refuse to overwrite audit');path.write_bytes(canonical(output))
    print(json.dumps(dict(status='PASS',counts=inventory['counts'],test_view_bytes=output['exact_test_view_bytes'])))
if __name__=='__main__':main()
