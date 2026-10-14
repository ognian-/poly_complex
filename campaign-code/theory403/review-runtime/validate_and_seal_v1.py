"""Read-only evidence verification followed by an advisory seal in this directory."""
from support_v1 import *

def H(value):return sha256(core.canonical(value)).hexdigest()

def main():
    runtime=read('review-v1.json');results=read('runtime-results-v1.json');evaluation=read('trajectory/evaluation-v1.json')
    old=json.loads(core.read_pin(json.loads((R/CFG).read_bytes())['checked_source_services']['manifest']))['services']
    proposed=read('proposed-service-registry-v1.json')['services'];contracts=read('candidate-service-contract-proposals-v1.json')['services']
    need(proposed[:len(old)]==old and proposed[len(old):]==contracts,'Service prefix or exact new suffix changed')
    need(runtime['inherited_service_count']==len(old)==213 and len(proposed)==216,'Service counts')
    need(results['status']=='PASS' and len(results['cases'])==57 and len(results['direct_geometry_wrapper'])==7,'Actual runtime case coverage')
    index=read('trajectory/canonical-trajectories-v1.json.gz');bykey={(r['case'],r['policy']):r for r in index['records']};actual_calls=0
    for name,policy in evaluation['policy_results'].items():
        for outcome in policy['outcomes']:
            row=bykey[outcome['case'],name];trace=json.loads(core.read_pin(row['trace']))
            need(trace['terminal_class']==trace['state_after']['terminal_class']==outcome['terminal_class'],'Trace/outcome terminal disagreement')
            need(H(trace['state_before'])==trace['state_before_sha256'] and H(trace['state_after'])==trace['state_after_sha256'],'Canonical state hash mismatch')
            need(trace['checker_calls']==outcome['checker_calls']==len(trace['actions']),'Trace checker/action mismatch')
            need(trace['state_before']['remaining_checker_budget']-trace['state_after']['remaining_checker_budget']==trace['checker_calls'],'State budget transition mismatch')
            for field in ('schema','trajectory_id','frozen_commit','origin_class','atlas','grammar','coordinates','benchmark','environment','source_interface','target_interface','initially_visible_action_contract_hashes','construction_ast','dependency_partial_order','state_before','state_after','actions','terminal_class','authority_before','authority_after','blind','retrieval','model','decoding_budget','manual_decision','question','proposal','probe','feedback'):
                need(field in trace,'Canonical missing metadata '+field)
            actual_calls+=trace['checker_calls']
    need(actual_calls==evaluation['actual_checker_calls']==30,'Actual checker calls')
    # The public runtime test fixture is deliberately isolated and not root adoption.
    actual_rows,_,_,_=qualified.load(D/'fixture-search-config-v1.json')
    need(actual_rows==proposed,'Actual qualified load differs')
    bridge=loadmodule('campaign-code/theory403/publication-prep/publication_evidence_v1.py','bridge403')
    def readrepo(path):
        raw=(R/path).read_bytes();return json.loads(gzip.decompress(raw)if path.endswith('.gz')else raw)
    roles={name:pin(path)for name,path in bridge.ROLES.items()if name!='root_contracts'}
    _,nativecounts,check=bridge.trajectory_publication_view(readrepo,pin,dict(roles=roles))
    refs={}
    def walk(value):
        if type(value)is dict:
            if {'path','bytes','sha256'}<=value.keys() and type(value['path'])is str and type(value['bytes'])is int:
                ref={k:value[k]for k in ('path','bytes','sha256')};refs[(ref['path'],ref['sha256'],ref['bytes'])]=ref
            for val in value.values():walk(val)
        elif type(value)is list:
            for val in value:walk(val)
    # Known authority packets, rather than arbitrary raw hostile input bytes.
    for path in ['review-v1.json','runtime-results-v1.json','candidate-service-contract-proposals-v1.json','proposed-service-registry-v1.json','native-api-review-v1.json','trajectory/evaluation-v1.json','trajectory/canonical-trajectories-v1.json.gz','trajectory/publication-qualification-v1.json','trajectory/scope-qualification-v1.json','trajectory/model-card-v1.json']:
        walk(read(path))
    external_source_refs=0
    for ref in refs.values():
        if Path(ref['path']).is_absolute():
            # Inherited contract provenance includes read-only external source pins.
            # They are not new dispatcher implementation/dependency references.
            raw=Path(ref['path']).read_bytes();actual=dict(path=ref['path'],bytes=len(raw),sha256=sha256(raw).hexdigest());external_source_refs+=1
        else:actual=pin(ref['path'])
        need(actual==ref,'Changed evidence pin: '+ref['path'])
    review=save('independent-review-v1.json',dict(schema='Theory403IndependentRuntimeReview-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,root_adoption_required=True,public_admission_performed=False,registry_inherited_prefix_preserved=len(old),new_candidate_services=len(contracts),runtime_case_count=57,direct_geometry_wrapper_cases=7,independent_finite_reconstructions=results['independent_positive_reconstructions'],service_review=pin(D/'review-v1.json'),native_api_review=pin(D/'native-api-review-v1.json'),trajectory_evaluation=pin(D/'trajectory/evaluation-v1.json'),publication_bridge=pin('campaign-code/theory403/publication-prep/publication_evidence_v1.py'),trajectory_interface_result=check,canonical_trace_terminal_and_state_hash_consistency=True,exact_dependency_pins_verified=len(refs),guard_scope='All57 public-dispatch outcomes and7 direct wrapper outcomes match their frozen expected statuses/exits. Geometry full134 coordinates independently rebuilt; integer filter independently checked through rational normalized recurrences; both signed-cycle alternatives independently reduced in full sector.',limitations=['Supplied marking truth, geometric comparison and cycle/K distinction remain mathematical root-review obligations.','One schema-eligible action per current family; no learned or symbolic ranking gain or unseen mathematical generalization claimed.','Separately callable operations have unequal uninstrumented primitive costs.','Current packet pins v1 runtime; preflight historically hardcodes v1 despite versioned adoption allowing later revisions.']))
    files=[pin(p)for p in sorted(D.rglob('*'))if p.is_file()and p.name not in ('advisory-v1.json','seal-runtime-v1.json')and '__pycache__'not in p.parts]
    seal=save('seal-runtime-v1.json',dict(schema='Theory403RuntimeSeal-v1',status='SEALED-ADVISORY',automatic_promotions=0,root_adoption_required=True,files=files,files_count=len(files),total_bytes=sum(p['bytes']for p in files),max_file_bytes=max(p['bytes']for p in files),all_exact_references_verified=len(refs),independent_review=review))
    save('advisory-v1.json',dict(schema='Theory403RuntimeAdvisory-v1',status='SEALED-ADVISORY',automatic_promotions=0,root_adjudicated=False,root_adoption_required=True,public_admission_performed=False,seal=seal,review=pin(D/'review-v1.json'),contracts=pin(D/'candidate-service-contract-proposals-v1.json'),proposed_registry=pin(D/'proposed-service-registry-v1.json'),native_api_review=pin(D/'native-api-review-v1.json'),trajectory_evaluation=pin(D/'trajectory/evaluation-v1.json'),trajectory_publication_qualification=pin(D/'trajectory/publication-qualification-v1.json'),trajectory_scope=pin(D/'trajectory/scope-qualification-v1.json'),trajectory_model_card=pin(D/'trajectory/model-card-v1.json'),canonical_trajectories=pin(D/'trajectory/canonical-trajectories-v1.json.gz'),independent_review=review,manual_suggestions=pin(D/'manual-suggestions-v1.md'),lane_semantics=dict(runtime='57 actual public-dispatch +7 direct wrapper cases;213 inherited +3 proposed services.',native='Fresh current native positive/changed/partial/hostile observations with Source policy-view qualification.',trajectory='Evaluation-only,56 traces/28states,3 executed families,30 calls, two equal-budget symbolic orders; training ESS0.'),later_required='Root-adopt exact roles/contracts, publish, then run fresh current retrieval and manual/public service/native checks.'))
    print('SEALED',len(files),'files',len(refs),'pinned references',flush=True)

if __name__=='__main__':main()
