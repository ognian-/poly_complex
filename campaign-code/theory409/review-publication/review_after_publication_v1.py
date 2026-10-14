"""Read-only comparison of actual publication with independently reviewed input."""
from pathlib import Path
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from review_selection_v1 import R,D,O,read,pin,need,write


def main():
    before=read(O+'current-selection-review-v2.json');S=before['selected_records']['path']
    need(pin(S)==before['selected_records'],'Frozen reviewed selection changed')
    need(pin(D+'root/mathematical-adjudication-v1.md')==before['root_mathematics'],'Root adjudication changed')
    selected=read(S)['records'];pubpath='theory409-scoped-math-publication-v1.json';pub=read(pubpath)
    newpath='atlas-deltas/theory409/reviewed-records-v1.json';new=read(newpath)
    need(new['records']==selected and pub['records']==pin(newpath),'Published rows differ from reviewed selection')
    need(pub['new_native_rules']==pub['new_native_interfaces']==0 and pub['native_composition_admission'] is None,'Native scope changed')
    registry_path='atlas-deltas/theory409/checked-source-services-v1.json';registry=read(registry_path)
    priorpath='atlas-deltas/theory408/checked-source-services-v1.json';prior=read(priorpath)
    proposals=read(D+'review-runtime/candidate-service-contract-proposals-v1.json')['services']
    contract=read(D+'root/publication-contract-v1.json');decision_ref=contract['root_publication_decisions']
    need(pin(decision_ref['path'])==decision_ref,'Root service decision pin changed')
    decisions=read(decision_ref['path']);authorities=decisions['checked_service_authorities']
    need(set(authorities)=={r['id'] for r in proposals},'Unexpected service authority identity')
    expected_services=[dict(r,authority=authorities[r['id']]) for r in proposals]
    need(len(prior['services'])==237 and registry['services'][:237]==prior['services'],'Old237 service prefix changed')
    need(len(registry['services'])==241 and registry['services'][237:]==expected_services,'Four admitted services differ from review plus exact root authority')
    need(registry['receiver_qualifications']==prior['receiver_qualifications'] and registry['required_qualification_service_ids']==prior['required_qualification_service_ids'],'Historical service qualification changed')
    need(pub['new_checked_services']==4 and pub['total_checked_services']==241,'Publication service counts')
    configpath='theory409-search-current-v1.json';manualpath='theory409-search-manual-v1.md';cfg=read(configpath)
    need((R/'search-current.json').read_bytes()==(R/configpath).read_bytes(),'Live configuration alias differs')
    need((R/'search-manual.md').read_bytes()==(R/manualpath).read_bytes(),'Live manual alias differs')
    need(cfg['checked_source_services']['manifest']==pin(registry_path) and cfg['checked_source_services']['services']==241 and cfg['checked_source_services']['native_ports']==0,'Configuration service admission differs')
    qualref=cfg['reviewed_frontier']['current_receiver_qualifications'];need(pin(qualref['path'])==qualref,'Current qualification manifest changed')
    qualifications=read(qualref['path'])['qualifications'];historical=read(before['historical_qualification_manifest']['path'])['qualifications']
    need(qualifications==historical and len(qualifications)==26,'Historical26 qualification prefix changed')
    template=(R/D/'root/manual-input-v1.md').read_text()
    substitutions=dict(total=pub['cumulative_reviewed_records'],scoped=pub['cumulative_scoped'],pending=pub['cumulative_pending'],new_records=89,new_services=4,services=241)
    for key,value in substitutions.items():template=template.replace('{'+key+'}',str(value))
    need((R/manualpath).read_text()==template,'Manual differs from root reviewed template')
    final=dict(schema='Theory409IndependentAfterPublicationReview-v1',status='PASS-ADVISORY',automatic_promotions=0,independent_of_primary=True,initial_selection_review=pin(O+'current-selection-review-v2.json'),publication=pin(pubpath),published_records=pin(newpath),record_count=89,all_selected_records_exactly_preserved=True,previous_registry=pin(priorpath),current_registry=pin(registry_path),old_service_prefix_exactly_preserved=True,inherited_services=237,new_services=4,total_services=241,reviewed_service_proposals=pin(D+'review-runtime/candidate-service-contract-proposals-v1.json'),current_qualification_manifest=qualref,historical_qualification_count=26,historical_qualifications_exactly_preserved=True,new_native_rules=0,new_native_interfaces=0,new_native_ports=0,manual=pin(manualpath),configuration=pin(configpath),aliases_equal_published_snapshots=True,manual_exactly_matches_root_template=True,implementation=pin(O+'review_after_publication_v1.py'),remaining=['Actual public command and service checks are a separate root/runtime packet.','Official commitment closure, unopened successor conservation and clean pushed equality are not inferred by this structural review.'])
    final.update(root_service_decisions=decision_ref,only_added_service_field='authority',service_authority_values=authorities,all_reviewed_service_fields_preserved=True)
    out=write('after-publication-review-v1.json',final)
    print(json.dumps(dict(status='PASS-ADVISORY',review=out)))


if __name__=='__main__':main()
