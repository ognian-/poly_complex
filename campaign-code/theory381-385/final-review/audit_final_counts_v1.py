"""Supplement the sealed chain auditor with exact final count/version guards.

--prepare and --selfcheck do not invoke the full chain auditor. --final invokes
its final mode and therefore requires all five actual documentary closures,
the complete Theory386 successor, and a clean pushed tree. Output is stdout;
redirect final output outside the repository. No authority or Git writes occur.
"""
from pathlib import Path
from hashlib import sha256
import argparse, copy, importlib.util, json, subprocess, sys

sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3]
BASE='campaign-code/theory381-385/final-audit-prep/audit_chain_v1.py'
BASE_SHA256='3c6ae572558caeb48c386b191e43bbf978bce059444b2b98331a100536b52570'
FINAL_ROLES={
    'selected_records':'selected-records-input-v2.json',
    'reviewed_mathematics':'reviewed-mathematics-freeze-v2.json',
    'record_assembly':'record-assembly-input-v2.json',
    'residual_decisions':'root-residual-decisions-v1.json',
    'residual_handoff':'residual-handoff-v1.json',
    'local_debt_lifecycle':'local-debt-lifecycle-v1.json',
    'successor_portfolio':'successor-test-portfolio-v1.json',
}

def require(ok,message):
    if not ok:raise ValueError(message)

def pin(path):
    p=(ROOT/path).resolve();require(p.is_relative_to(ROOT),'uncontained input')
    b=p.read_bytes();return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())

def read(ref):
    require(pin(ref['path'])==ref,'changed input: '+ref['path'])
    return json.loads((ROOT/ref['path']).read_bytes())

def load(path):
    return read(pin(path))

def check_roles(roles):
    require(roles.get('root_adjudicated') is True and roles.get('automatic_promotions')==0,'role-map authority')
    require(set(roles['inputs'])==set(FINAL_ROLES),'exact final role set')
    for role,name in FINAL_ROLES.items():
        require(roles['inputs'][role]['path']=='campaign-code/theory385/root/'+name,'stale final role: '+role)

def check_selected_correction(prior,current,correction_ref):
    require(current.get('source_association_correction')==correction_ref,'missing exact source correction reference')
    require({k:v for k,v in prior.items() if k!='records'}==
            {k:v for k,v in current.items() if k not in ('records','source_association_correction')},'unnarrowed top-level selected change')
    require(len(prior['records'])==len(current['records'])==37,'correction record count')
    require([r['id'] for r in prior['records']]==[r['id'] for r in current['records']],'correction changes record identities/order')
    changed=[]
    for old,new in zip(prior['records'],current['records']):
        require({k:v for k,v in old.items() if k!='source_action_results'}==
                {k:v for k,v in new.items() if k!='source_action_results'},'source correction changes mathematical data: '+old['id'])
        if old.get('source_action_results')!=new.get('source_action_results'):changed.append(old['id'])
    return changed

def check_rollup(rows):
    require([r['campaign'] for r in rows]==list(range(381,386)),'five exact campaigns381 through385')
    clauses=services=0;reviewed=604;scoped=359;total=24
    for r,expected_clauses,expected_services in zip(rows,[27,27,28,32,37],[8,9,14,15,18]):
        require(r['status']=='actual-clean-closed' and r['actual_clean_closure'] is not None,'all five actual documentary closures required')
        require(r['accepted_scoped_clauses']==expected_clauses,'campaign scoped clause count')
        require(r['new_checked_services']==expected_services,'campaign new service count')
        clauses+=expected_clauses;services+=expected_services;reviewed+=expected_clauses;scoped+=expected_clauses;total+=expected_services
        require((r['cumulative_reviewed'],r['cumulative_scoped'],r['total_checked_services'])==(reviewed,scoped,total),'cumulative count delta')
        require(r['cumulative_reviewed']-r['cumulative_scoped']==245,'retained nonscoped library record count')
        require((r['native_rules'],r['native_interfaces'],r['new_native_rules'],r['new_native_interfaces'])==(427,439,0,0),'global native runtime boundary')
    require((clauses,services,reviewed,scoped,total)==(151,64,755,510,88),'five-campaign final totals')
    return dict(scoped_clauses_added=clauses,new_checked_services=services,reviewed_library_records=reviewed,
                scoped_library_records=scoped,retained_nonscoped_library_records=245,total_checked_services=total,
                native_rules=427,native_interfaces=439,new_global_native_rules=0,new_global_native_interfaces=0)

def prepare():
    require(pin(BASE)['sha256']==BASE_SHA256,'sealed base auditor changed')
    rows=[]
    for n in range(381,385):
        p=f'theory{n}-validation-v1.json';d=load(p)
        rows.append(dict(campaign=n,validation=pin(p),clauses=d['scoped_records'],new_services=d['new_checked_services']))
    selected=pin('campaign-code/theory385/root/selected-records-input-v2.json')
    mathematics=pin('campaign-code/theory385/root/reviewed-mathematics-freeze-v2.json')
    require(read(mathematics)['selected']==selected,'current mathematics selected version')
    new_count=len(read(selected)['records']);require(new_count==37,'current37clauses')
    registry=load('atlas-deltas/theory385/checked-source-services-v1.json')
    previous=load('atlas-deltas/theory384/checked-source-services-v1.json')
    require(registry['services'][:70]==previous['services'],'inherited service records')
    require(len(registry['services'])==88 and len(registry['services'])-len(previous['services'])==18,'new18services')
    require(sum(r['clauses'] for r in rows)+new_count==151,'expected151clauses')
    require(sum(r['new_services'] for r in rows)+18==64,'expected64newservices')
    return dict(schema='FiveCampaignFinalAuditPreparationReview-v1',status='PREPARED-NOT-FINAL',
        base_auditor=pin(BASE),prior_completed_campaign_counts=rows,current_selected=selected,current_mathematics=mathematics,
        source_association_correction=pin('campaign-code/theory385/root/source-association-correction-v1.json'),
        expected_totals={'clauses':151,'new_services':64,'cumulative_reviewed':755,'cumulative_scoped':510,'retained_nonscoped':245,'services':88},
        required_final_roles=FINAL_ROLES,all_five_actual_closures_checked_now=False,full_chain_auditor_executed=False,
        full_final_execution_deferred_until='Theory385 actual-clean documentary closure, complete Theory386 successor, chain synthesis and clean pushed final HEAD',
        mathematical_replays=0,authoritative_mutations=0,automatic_promotions=0)

def final():
    require(pin(BASE)['sha256']==BASE_SHA256,'sealed base auditor changed')
    spec=importlib.util.spec_from_file_location('sealed_five_campaign_auditor',ROOT/BASE)
    base=importlib.util.module_from_spec(spec);spec.loader.exec_module(base)
    summary=base.run(final=True)
    require(summary['status']=='PASS' and summary['goal_complete'] is False,'base final authority boundary')
    totals=check_rollup(summary['campaigns'])
    last=summary['campaigns'][-1];validation=read(last['validation']);roles=read(validation['root_input_versions']);check_roles(roles)
    for ref in roles['inputs'].values():read(ref)
    math=read(roles['inputs']['reviewed_mathematics'])
    require(math['selected']==roles['inputs']['selected_records'],'current selected mathematical routing')
    require(math['source_association_correction']==pin('campaign-code/theory385/root/source-association-correction-v1.json'),'current source correction')
    correction_ref=math['source_association_correction'];correction=read(correction_ref)
    residuals=read(roles['inputs']['residual_decisions'])
    require(residuals['selected']==correction['prior_selected'],'residual historical selected source is not explained by the correction')
    corrected_records=check_selected_correction(read(residuals['selected']),read(roles['inputs']['selected_records']),correction_ref)
    runtime=load('campaign-code/theory385/review-runtime/review-v1.json')
    require(runtime['current_root_selected']==roles['inputs']['selected_records'],'runtime current selected version')
    require(runtime['root_assembly']==roles['inputs']['record_assembly'],'runtime assembly version')
    require(runtime['status']=='PASS' and runtime['actual_public_invocations']==199,'final runtime evidence')
    for row in summary['campaigns']:
        v=read(row['validation']);registry=read(v['checked_services']);baseline=read(row['baseline']);inherited=read(baseline['checked_services'])
        require(len(registry['services'])-len(inherited['services'])==row['new_checked_services'],'actual registry service delta')
    cfg=load('theory385-search-current-v1.json');current=(ROOT/'search-current.json').read_bytes()
    require(current==(ROOT/'theory385-search-current-v1.json').read_bytes(),'current config alias differs from frozen385')
    require((ROOT/'search-manual.md').read_bytes()==(ROOT/'theory385-search-manual-v1.md').read_bytes(),'current manual alias differs from frozen385')
    require(cfg['checked_source_services']['manifest']==validation['checked_services'],'current checked registry routing')
    require(base.git('rev-parse','HEAD')==summary['final_git']['head'] and not base.git('status','--porcelain','--untracked-files=all'),'tree changed during supplement')
    return dict(schema='FiveCampaignFinalCountAndVersionAudit-v1',status='PASS',base_auditor=pin(BASE),base_final_audit=summary,
        exact_totals=totals,current_roles=validation['root_input_versions'],mathematical_replays=0,automatic_promotions=0,
        source_association_correction=correction_ref,historical_residual_selected_preserved=residuals['selected'],corrected_source_association_records=corrected_records,
        authoritative_mutations=0,goal_complete=False,authority='Read-only advisory; root alone closes the user goal')

def selfcheck():
    rows=[];reviewed=604;scoped=359;services=24
    for n,c,s in zip(range(381,386),[27,27,28,32,37],[8,9,14,15,18]):
        reviewed+=c;scoped+=c;services+=s
        rows.append(dict(campaign=n,status='actual-clean-closed',actual_clean_closure={'synthetic':True},accepted_scoped_clauses=c,new_checked_services=s,
                         cumulative_reviewed=reviewed,cumulative_scoped=scoped,total_checked_services=services,native_rules=427,native_interfaces=439,new_native_rules=0,new_native_interfaces=0))
    checks=['correct synthetic final count chain'];check_rollup(rows)
    def rejects(label,f):
        try:f()
        except ValueError:checks.append(label)
        else:raise AssertionError(label)
    for label,mutate in [
        ('missing fifth documentary closure',lambda x:x[-1].update(actual_clean_closure=None)),
        ('stale387campaign',lambda x:x[-1].update(campaign=387)),
        ('stale32clause count',lambda x:x[-1].update(accepted_scoped_clauses=32)),
        ('stale70service count',lambda x:x[-1].update(total_checked_services=70)),
        ('wrong cumulative245boundary',lambda x:x[-1].update(cumulative_reviewed=756)),
        ('silent native port promotion',lambda x:x[-1].update(new_native_rules=2))]:
        bad=copy.deepcopy(rows);mutate(bad);rejects(label,lambda bad=bad:check_rollup(bad))
    roles=dict(root_adjudicated=True,automatic_promotions=0,inputs={r:{'path':'campaign-code/theory385/root/'+p} for r,p in FINAL_ROLES.items()})
    check_roles(roles);checks.append('current selectedv2 mathv2 assemblyv2 role map')
    for role in ('selected_records','reviewed_mathematics','record_assembly'):
        bad=copy.deepcopy(roles);bad['inputs'][role]['path']=bad['inputs'][role]['path'].replace('-v2.json','-v1.json')
        rejects('stale '+role,lambda bad=bad:check_roles(bad))
    prior=dict(root_adjudicated=True,automatic_promotions=0,records=[dict(id=str(i),statement='unchanged mathematics',guards=['Q'],source_action_results=['prior']) for i in range(37)])
    current=copy.deepcopy(prior);correction_ref={'synthetic':'source-only-correction'};current['source_association_correction']=correction_ref
    current['records'][0]['source_action_results']=['corrected']
    require(check_selected_correction(prior,current,correction_ref)==['0'],'narrow source correction')
    checks.append('historical selectedv1 accepted under exact narrowed currentv2 correction')
    bad=copy.deepcopy(current);bad['records'][0]['statement']='changed mathematics'
    rejects('mathematical change disguised as source correction',lambda:check_selected_correction(prior,bad,correction_ref))
    return dict(schema='FiveCampaignFinalSupplementSyntheticChecks-v1',status='PASS',checks=checks,
                synthetic_only=True,actual_final_audit_executed=False,mathematical_replays=0,automatic_promotions=0)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);m=p.add_mutually_exclusive_group(required=True)
    m.add_argument('--prepare',action='store_true');m.add_argument('--selfcheck',action='store_true');m.add_argument('--final',action='store_true');a=p.parse_args()
    try:result=final() if a.final else selfcheck() if a.selfcheck else prepare()
    except (ValueError,OSError,KeyError,IndexError,subprocess.SubprocessError) as error:
        print(json.dumps(dict(status='FAIL',error=str(error),goal_complete=False,automatic_promotions=0)));sys.exit(1)
    print(json.dumps(result,indent=2,sort_keys=True))
