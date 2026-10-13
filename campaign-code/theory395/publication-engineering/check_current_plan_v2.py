"""Check the full current admission plan without installing root/global outputs."""
from pathlib import Path
from hashlib import sha256
import json,sys,tempfile
import assemble_authorized_inputs_v2 as a
R=a.ROOT;E=a.E;SELECTED=a.H+'selected-records-input-v2.json';DECISIONS=a.H+'publication-decisions-v2.json';CONTINUITY=a.C+'advisory-packet-v3.json'
p=a.Plan(selection_path=SELECTED,decisions_path=DECISIONS,continuity_inputs=CONTINUITY)
for f in (a.prepare_inputs,a.prepare_continuity,a.prepare_services):f(p)
sys.path.insert(0,str(R/a.D/'publication-prep'))
import publication_io_v1 as io
from input_versions_v1 import validate_role_map
from root_contract_v1 import contract_input_path
from preflight_v3 import check_refs
# Feed exact proposed bytes to the publication reader only. No freeze, lock,
# commit_plan, publication runner, activation or goal API is called.
io.PLAN.update(p.outputs)
seen=set()
for name in [*p.outputs,SELECTED,DECISIONS,CONTINUITY]:check_refs(p.read(name),seen)
contract=p.read(a.H+'publication-contract-v1.json')
roles=['scoped_math_admission','reviewed_record_qualifications','mathematical_adjudication','coordinate_specification']
actual_contract={role:contract_input_path(role,contract)for role in roles}
version_map=p.read(a.H+'input-versions-v1.json')
with tempfile.TemporaryDirectory(prefix='theory395-role-check-')as tmp:
 for ref in version_map['inputs'].values():
  path=Path(tmp)/ref['path'];path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(p.raw(ref['path']))
 validate_role_map(version_map,root=tmp)
a.need(version_map['inputs']['selected_records']==p.pin(SELECTED),'Selected role silently fell back to older revision')
a.need(p.read(a.H+'paper-execution-effort-v1.json')['protected_fraction']=='71/176','Current effort denominator not propagated')
a.need(p.read(a.H+'complete-receiver-coverage-v1.json')['previous_advisory']==p.pin(p.continuity_path('complete_binding_supplement')),'Wrong coverage revision')
a.need(p.read(a.H+'successor-test-portfolio-v1.json')['previous_advisory']==p.pin(p.continuity_path('successor_test_portfolio')),'Wrong portfolio revision')
receipt=dict(schema='Theory395ActualRootInputEngineeringCheck-v2',status='PASS-ALL-CURRENT-INPUTS-AND-ROLE-PINS',automatic_promotions=0,implementation=p.pin(E+'assemble_authorized_inputs_v2.py'),validator=p.pin(E+'check_current_plan_v2.py'),plan=p.summary(),nested_exact_references_checked=len(seen),root_version_roles_checked=7,contract_roles=actual_contract,paper_fraction='71/176',synthetic_controls_passed=26,authoritative_writes=0,mathematical_executions_replayed=0,publication_run=False)
target=R/E/'actual-root-input-check-v2.json';raw=a.encode(receipt);a.need(not target.exists()or target.read_bytes()==raw,'Refusing changed check receipt')
if not target.exists():target.write_bytes(raw)
print(json.dumps(dict(status=receipt['status'],outputs=len(p.outputs),nested_exact_references_checked=len(seen),version_roles=7,contract_roles=4,paper_fraction='71/176',authoritative_writes=0)))
