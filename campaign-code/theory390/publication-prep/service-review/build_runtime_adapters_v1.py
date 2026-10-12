"""Create root-adoptable review adapters; writes only service-review previews."""
from pathlib import Path
from collections import Counter
import argparse,copy,json,sys
from check_public_services_v1 import ROOT,OUT,pin,save,require,core

TR='campaign-code/theory390/trajectory-review/'
def read(path):return json.loads((ROOT/path).read_bytes())
def checked(ref):return json.loads(core.read_pin(ref))
def freeze(name,value):return save(name,(json.dumps(value,indent=2,sort_keys=True)+'\n').encode())

def trajectory():
    source=read(TR+'evaluation-v1.json');families=checked(source['family_grouping']);independent=read(TR+'independent-validation-v1.json')
    require(source['status']==independent['status']=='PASS' and independent['evaluation']==pin(TR+'evaluation-v1.json'),'Actual trajectory evidence differs')
    require(source['admissible_training_ESS']==families['training_ESS']==0 and all(f['all_policy_trace_companions_one_family'] is True for f in families['families']),'Trajectory family/ESS boundary differs')
    for ref in source['traces']:core.read_pin(ref)
    out=copy.deepcopy(source)
    for policy,row in out['policy_results'].items():
        counts=Counter(o['terminal_class'] for o in row['outcomes'])
        require(dict(counts)==row['terminal_classes'],'Actual terminal counts differ: '+policy)
        row['useful_partials']=counts['useful-partial']
    out.update(schema='Theory390TrajectoryPublicationAdapter-v1',actual_frozen_evaluation=pin(TR+'evaluation-v1.json'),independent_validation=pin(TR+'independent-validation-v1.json'),training_effective_sample_size=source['admissible_training_ESS'],canonical_mathematical_families=families['independent_families'],canonical_cases=families['canonical_cases'],raw_trajectory_records=families['raw_records'],useful_partial_constructions=dict(counts_by_policy={p:r['useful_partials'] for p,r in out['policy_results'].items()},companions_are_not_independent=True,source=pin(TR+'evaluation-v1.json')),bounded_no_path=dict(visible_slice=source['visible_slice'],cases=sorted({o['case'] for row in source['policy_results'].values() for o in row['outcomes'] if o['terminal_class']=='bounded-no-path'}),bound='Frozen atlas, grammar, visible typed slice, recorded policies and per-case checker budgets; no global impossibility.',reopening='Supply an actual original physical itinerary or original H1-domain producer, change its guards or enlarge the typed visible slice.'),adapter_authority='Field normalization and counts derived from exact frozen evidence; no new execution, training or mathematical promotion.',adapter_implementation=pin(Path(__file__)))
    out['leakage_audit']=dict(source['leakage_audit'],companion_receipts_grouped=True,first_origin_claim=False)
    sys.path.insert(0,str(ROOT/'campaign-code/theory390/closure-prep'))
    from finish_campaign_v3 import trajectory_check
    trajectory_check(out)
    return freeze('trajectory-evaluation-preview-v1.json',out)

def runtime(registry_path):
    registry=read(registry_path);candidate=read('campaign-code/theory390/root/proposed-service-registry-v1.json');audit=read(str((OUT/'candidate-audit-v1.json').relative_to(ROOT)))
    baseline=read('theory390-baseline.json');old=checked(baseline['checked_services']);cfg=checked(baseline['current_search']);n=len(old['services'])
    require(registry['schema']=='CheckedSourceServiceRegistry-v2' and registry['automatic_promotions']==0,'Final V2 registry required')
    require(registry['services'][:n]==old['services'] and len(registry['services'])==len(candidate['services']),'Final exact service prefix/count differs')
    require(registry['receiver_qualifications']==old['receiver_qualifications'] and registry['required_qualification_service_ids']==old['required_qualification_service_ids'],'Receiver qualification prefix changed')
    launcher=pin('campaign-code/theory358/run-python.sh')
    for before,after in zip(candidate['services'][n:],registry['services'][n:]):
        require({k:v for k,v in before.items() if k!='dependencies'}=={k:v for k,v in after.items() if k!='dependencies'},'Final service contract changed beyond reviewed launcher correction: '+before['id'])
        expected=before['dependencies']+([launcher] if before['environment']=='sage' and launcher not in before['dependencies'] else [])
        require(sorted(after['dependencies'],key=lambda r:r['path'])==sorted(expected,key=lambda r:r['path']),'Final dependency correction differs: '+before['id'])
        for ref in [after['implementation'],*after['dependencies'],*after['evidence']]:core.read_pin(ref)
    require(audit['observed_counts']['total']==len(registry['services']) and all(audit['checks'].values()),'Independent candidate audit differs')
    evaluation=trajectory();extension=cfg['native_composition_extension'];validation=read('campaign-code/theory390/root/candidate-service-validation-v1.json')
    require(validation['status']=='PASS' and validation['candidate_registry']==pin('campaign-code/theory390/root/proposed-service-registry-v1.json'),'Candidate execution evidence differs')
    out=dict(schema='Theory390FreshRuntimeReview-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,authority='Independent contract, transport and trajectory evidence adapter; root alone admits mathematics and services.',baseline=pin('theory390-baseline.json'),final_registry=pin(registry_path),candidate_registry=pin('campaign-code/theory390/root/proposed-service-registry-v1.json'),service_audit=pin(OUT/'candidate-audit-v1.json'),candidate_actual_executions=pin('campaign-code/theory390/root/candidate-service-validation-v1.json'),trajectory=evaluation,trajectory_runtime_advisory=pin(TR+'runtime-advisory-v1.json'),independent_trajectory_arithmetic=pin(TR+'independent-validation-v1.json'),geometry_wrapper_validation=pin(TR+'geometry-wrapper-validation-v1.json'),positive_wrapper_transport=pin(TR+'transport-supplement-v1.json'),inherited_prefix_exact=True,mandatory_inherited_service_qualifications_preserved=len(registry['required_qualification_service_ids']),inherited_Source_rules=cfg['runtime_revision']['native_rules'],inherited_Source_interfaces=cfg['runtime_revision']['native_interfaces'],current_entrypoint_rule_union=extension['current_entrypoint_rule_union'],current_entrypoint_interface_union=extension['current_entrypoint_interface_union'],new_native_rules=0,new_native_interfaces=0,total_services=len(registry['services']),new_services=len(registry['services'])-n,launcher_closure_correction=dict(status='VERIFIED-IN-FINAL-ROWS',dependency=launcher,mathematical_contracts_and_implementations_unchanged=True),tests=dict(actual_candidate_service_transports=validation['actual_executions'],actual_trajectory_traces=read(TR+'canonical-family-groups-v1.json')['raw_records'],new_actual_executions_by_adapter=0),residuals_and_limits=['Final admitted configuration and postactivation qualified CLI/manual checks remain required.','Core candidate transports do not establish public admission or native composition.','Trajectory evidence has singleton executable routes, ESS0, no training and no learned ranking gain; source action23 supervised/multiple-route debt remains open.','Numerical-inconclusive positive branch transport was mocked and is not an actual numerical exhaustion witness.','Written geometric and infinite analytic proofs remain separately scoped from callable finite checks.'],adapter_implementation=pin(Path(__file__)))
    return freeze('runtime-review-preview-v1.json',out)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stage',choices=['trajectory','runtime'])
    parser.add_argument('--registry',default='atlas-deltas/theory390/checked-source-services-v1.json')
    args=parser.parse_args()
    print(json.dumps(trajectory() if args.stage=='trajectory' else runtime(args.registry),indent=2))
