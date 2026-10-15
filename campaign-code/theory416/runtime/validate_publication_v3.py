"""Read-only checks of real v3 publication evidence; root admission is separate."""
from common_v1 import *
import sys,ast
sys.path.insert(0,str(ROOT/'campaign-code/theory416/publication-prep'))
import publication_evidence_v2 as bridge
from native_receipt_projection_v1 import validate_component_probe_receipts

def main():
    T=ROOT/'campaign-code/theory416/trajectory'
    old=read(D/'seal-v1.json')
    for ref in old['files']:checked(ref)
    mapping=read(D/'publication-role-map-v3.json');roles=mapping['roles']
    for ref in roles.values():checked(ref);bridge.pin_tree(read(ref['path']),pin)
    proposal=read(roles['reviewed_contracts']['path']);runtime=read(roles['runtime']['path'])
    assert proposal['schema']=='Theory416CandidateServiceContractProposals-v1'
    assert proposal['root_admission_pending']is True and proposal['mathematics_changed']is False and proposal['root_adjudicated']is False
    assert runtime['reviewed_contracts']==roles['reviewed_contracts']and runtime['new_services']==6
    reg=read(runtime['proposed_service_registry']['path']);capture=read('campaign-code/theory416/publication-engineering/opening-capture-advisory-v1.json')
    prefix=read(capture['checked_service_prefix']['path'])['services']
    assert runtime['proposed_service_count']==runtime['total_services']==276
    assert reg['services'][:270]==prefix and reg['services'][270:]==proposal['services']
    assert proposal['services'][:5]==read(D/'candidate-service-contract-proposals-v2.json')['services']
    assert all(s['native_source_port']is False and s['native_composable']is False and s['automatic_promotions']==0 for s in proposal['services'])
    native=read(roles['native']['path'])
    for packet in [runtime,native]:
        assert packet['frozen_configuration']==capture['current_search']and packet['frozen_manual']==capture['current_manual']
    # This only supplies real existing evidence to pure readers. It is not a
    # synthetic root adoption, service decision, execution receipt or admission.
    real_inputs=dict(roles=roles,native_composition_admission=pin('campaign-code/theory416/root/native-composition-admission-v1.json'))
    native_checked=validate_component_probe_receipts(native,read,pin,real_inputs)
    _,_,trajectory_checked=bridge.trajectory_publication_view(read,pin,real_inputs)
    qual=read('campaign-code/theory416/review-runtime/terminal-authority-qualification-v1.json')
    old_index=read(T/'canonical-trajectories-v2.json.gz')
    old_by={}
    for group in old_index['records']:
        for p in group['policy_companions']:
            tr=read(p['path']);old_by[(group['canonical_id'],tr['policy'])]=tr
    for row in read(roles['canonical']['path'])['records']:
        tr=read(row['trace']['path']);prior=old_by[(row['case'],row['policy'])]
        assert tr['authority_after']==qual['mapping'][tr['terminal_class']]
        for k in ['checker_calls','decoding_budget','action_steps','primitive_costs','state_before','state_after','state_before_sha256','state_after_sha256','execution']:
            assert tr[k]==prior[k],(row['case'],k)
    for stem,count in [('runtime-literal-coverage',23),('literal-variant-passes',10),('source-consumer-passes',4),('discovery-consumer-passes',8)]:
        doc=read(D/(stem+'-v3.json'));assert len(doc['rows'])==count
        bridge.pin_tree(doc,pin)
    scripts=[D/'add_witt_service_v3.py',D/'check_witt_service_v3.py',D/'project_publication_v3.py',D/'validate_publication_v3.py',D/'witt_fvr_service_v3.py']
    for p in scripts:ast.parse(p.read_text(),filename=str(p))
    validation=put('publication-validation-v3.json',dict(schema='Theory416RuntimePublicationValidation-v1',status='PASS',automatic_promotions=0,
        exact_role_map=pin(D/'publication-role-map-v3.json'),old_seal=pin(D/'seal-v1.json'),old_sealed_files_unchanged=len(old['files']),
        producer_seal=pin('campaign-code/theory416/witt-execution/seal-v1.json'),Witt_actual_checks=pin(D/'witt-runtime-audit-v3.json'),
        publication_helper=pin('campaign-code/theory416/publication-prep/publication_evidence_v2.py'),native_receipt_helper=pin('campaign-code/theory416/publication-prep/native_receipt_projection_v1.py'),
        real_native_receipt_check=native_checked,real_trajectory_publication_check=trajectory_checked,
        exact270_prefix_preserved=True,exact_five_prior416_contracts_preserved=True,sixth_service_count=1,proposed_total=276,
        original72_execution_fields_identical=True,terminal_authority_mapping_applied_to72=True,original_native_callbacks_repeated=False,
        root_contract_bridge='Exact proposal/runtime prerequisites passed; full root-contract/evidence adoption checks await actual root decisions and final independent role-map review.',
        no_synthetic_root_admission=True,no_synthetic_execution_receipts=True,global_or_apoly_edits=False,independent_final_role_map_review_required=True))
    files=[]
    for directory in [D,T]:
        for p in sorted(directory.rglob('*')):
            if p.is_file()and '__pycache__'not in p.parts and ('-v3.'in p.name or '_v3.'in p.name)and p.name!='seal-v3.json':files.append(pin(p))
    put('seal-v3.json',dict(schema='Theory416RuntimeAppendOnlySeal-v1',status='PASS',prior_seal=pin(D/'seal-v1.json'),validation=validation,
        files=files,root_adjudicated=False,automatic_promotions=0,new_native_rules=0,new_native_interfaces=0,old_arithmetic_reexecuted=False,
        scope='Sixth strict Witt service and exact v3 publication/terminal-authority projections only.'))
    print('PASS',len(old['files']),'sealed prior files unchanged;',len(files),'new v3 artifacts; actual helper native18 and trajectory42 callbacks verified')

if __name__=='__main__':main()
