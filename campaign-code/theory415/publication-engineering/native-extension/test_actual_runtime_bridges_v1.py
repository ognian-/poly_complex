"""Validate current candidate role bridges with nonpersisted root fixtures only."""
from pathlib import Path
import contextlib,io,json,runpy
D=Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
 f=runpy.run_path(str(D/'test_actual_native_receipt_projection_v1.py'))
read,pin,virtual=f['read'],f['pin'],f['virtual']
from publication_evidence_v2 import service_contract_bridge,native_bridge,trajectory_publication_view
rolepath='campaign-code/theory415/runtime/publication-role-map-v1.json'
roles=read(rolepath)['roles'];adoption=dict(f['adoption'],roles=dict(roles))
proposal=read(roles['reviewed_contracts']['path'])
root=dict(proposal,schema='Theory415CandidateServiceContracts-v1',root_adjudicated=True,adjudicated_by='root',selection_input=roles['reviewed_contracts'],fixture_only_no_actual_root_admission=True)
rootpath='campaign-code/theory415/root/candidate-service-contracts-v1.json'
virtual[rootpath]=(json.dumps(root,sort_keys=True)+'\n').encode();adoption['roles']['root_contracts']=pin(rootpath)
runtime=read(roles['runtime']['path']);native=read(roles['native']['path'])
service=service_contract_bridge(read,pin,adoption,runtime,pin(rootpath))
capture=dict(native_rules=427,native_interfaces=439,current_entrypoint_rule_union=430,current_entrypoint_interface_union=440,current_search=runtime['frozen_configuration'],current_manual=runtime['frozen_manual'])
counts=native_bridge(read,pin,adoption,runtime,native,capture)
trajectory,display,check=trajectory_publication_view(read,pin,adoption)
print(json.dumps(dict(schema='Theory415ActualCandidatePublicationBridgeChecks-v1',status='PASS-ADVISORY',runtime_role_map=pin(rolepath),service_contract_bridge=service,native_count_projection=counts,trajectory_projection=check,nonpersisted_root_native_and_contract_fixtures=True,independent_runtime_review_still_required=True,public_execution_inferred=False,unchanged_receipts_not_reexecuted=True,automatic_promotions=0,mathematical_execution_credit=0,source_execution_credit=0),indent=2,sort_keys=True))
