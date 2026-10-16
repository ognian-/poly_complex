"""Rebind unchanged callable metadata to an exact later root selection revision."""
from pathlib import Path
import argparse,copy,importlib.util,json,re,sys
R=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file() and (p/'apoly').is_dir())
sys.path.insert(0,str(Path(__file__).resolve().parent))
from prepare_support_templates_v1 import D,E,read,pin,put,wrapper,proposed_pin

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--selected',required=True);ap.add_argument('--revision',required=True,type=int);args=ap.parse_args()
    assert re.fullmatch(re.escape(D)+r'root/selected-records-input-v[1-9][0-9]*\.json',args.selected)
    old=read(E+'callable-metadata-root-qualification-proposal-v1.json');payload=copy.deepcopy(old['proposed_root_payload'])
    selected=read(args.selected);assert selected['root_adjudicated']is True and selected['automatic_promotions']==0
    declarations=[];links=[]
    for row in selected['records']:
        for index,value in enumerate(row.get('callable_services',[])):
            sid=value if type(value)is str else value.get('id',value.get('service_id'))
            if sid is None:declarations.append(dict(ordinal=row['ordinal'],record_id=row['id'],declaration_index=index,declaration=value))
            else:links.append(dict(record_id=row['id'],service_id=sid))
    assert declarations==payload['allowed_declarations'] and links==payload['registered_service_links'],'A metadata change requires fresh qualification review'
    payload['selected_records']=pin(args.selected)
    path=D+'publication-staging/callable-occurrences-v1/callable_metadata_qualification_v1.py'
    spec=importlib.util.spec_from_file_location('current_callable_occurrences',R/path);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    pref=proposed_pin(module.QUALIFICATION,payload)
    ids={r['id']for r in read(payload['candidate_service_registry_input']['path'])['services']}
    result=module.validate(selected['records'],ids,pin(args.selected),lambda p:payload if p==module.QUALIFICATION else read(p),lambda p:pref if p==module.QUALIFICATION else pin(p))
    proposal=put('callable-metadata-root-qualification-proposal-v'+str(args.revision)+'.json',wrapper(module.QUALIFICATION,payload,helper_adoption=old['helper_adoption'],virtual_root_qualification_only=True,previous_proposal=pin(E+'callable-metadata-root-qualification-proposal-v1.json'),only_selected_pin_rebound=True))
    receipt=put('callable-selection-rebinding-validation-v'+str(args.revision)+'.json',dict(schema='Theory423CallableSelectionRebindingValidation-v1',status='PASS-ADVISORY',root_adjudicated=False,automatic_promotions=0,proposal=proposal,selected_records=pin(args.selected),metadata_occurrences_unchanged=True,candidate_declarations=result['nonregistered_candidate_declarations'],registered_links=len(result['registered_links']),authoritative_paths_written=[],mathematical_execution_credit=0,source_execution_credit=0))
    print(json.dumps(dict(proposal=proposal,validation=receipt),indent=2))

if __name__=='__main__':main()
