"""Audit actual root inputs when ready; never select/admit or publish them."""
from pathlib import Path
from hashlib import sha256
import copy
import json
import sys

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
D='campaign-code/theory389/'
sys.path.insert(0,str(ROOT/D/'publication-prep'))
from input_versions_v1 import validate_input_versions
from root_contract_v1 import contract_input_path
from native_admission_v1 import validate_native

def read(p):return json.loads((ROOT/p).read_bytes())
def pin(p):
    raw=(ROOT/p).read_bytes()
    return dict(path=p,bytes=len(raw),sha256=sha256(raw).hexdigest())
def require(ok,message):
    if not ok:raise ValueError(message)
def exact(ref):
    require(pin(ref['path'])=={k:ref[k] for k in ('path','bytes','sha256')},'Changed input: '+ref['path'])
def check_selected(selected, catalogue, contract):
    require(selected['root_adjudicated'] is True and selected['automatic_promotions']==0,'Root admission missing')
    rows=selected['records']
    require(len(rows)==len({r['id'] for r in rows})==contract['record_count']==74,'Record count or duplicate')
    require({r['id'] for r in rows}=={r['id'] for r in catalogue['records']},'Catalogue selection mismatch')
    require(all(r['root_adjudicated'] is True and r['automatic_promotions']==0 and r['full_parent_closed'] is False and r['semantic_executable'] is False and r['native_ports']==0 for r in rows),'Promoted broad closure or executable written record')
    require(all(r['authority_class']!='root-review-pending' for r in rows),'Stale authority')
    require(all(r['guards'] and all(type(g)is str and g.strip() for g in r['guards']) for r in rows),'Malformed or empty guard')
    require({t for r in rows for t in r['test_ordinals']}==set(range(1,68)),'Original tests missing')
    require({i for r in rows for i in r['consumes_record_ids']}=={i for r in catalogue['records'] for i in r['consumes_record_ids']},'Predecessor input omitted')
def check_qualifications(qdoc, roles, proposed, inherited):
    require(qdoc['root_adjudicated'] is True and qdoc['adjudicated_by']=='root' and qdoc['automatic_promotions']==0,'Qualification admission missing')
    require(qdoc['current_selection']==roles['inputs']['selected_records'],'Stale current selection role')
    source=qdoc['current_source_roles']
    require(source['path'].startswith(D+'root/'),'Stale current source role')
    exact(source)
    source_doc=read(source['path'])
    require(source_doc['selected']==roles['inputs']['selected_records'],'Source classification pins stale current selection')
    require(qdoc['previous_qualifications']==pin('campaign-code/theory388/root/reviewed-record-receiver-qualifications-v3.json'),'Qualification predecessor is not the actual previous current version')
    require(qdoc['previous_current_selection']==pin('campaign-code/theory388/root/selected-records-input-v2.json'),'Selection predecessor is not the actual previous current version')
    rows={r['record_id']:r for r in qdoc['qualifications']}
    require(len(rows)==len(qdoc['qualifications']),'Duplicate qualified record')
    for r in inherited['qualifications']+proposed['qualifications']:
        require(r['record_id'] in rows,'Required receiver qualification missing: '+r['record_id'])
        require(rows[r['record_id']]['historical_record_sha256']==r['historical_record_sha256'],'Historical hash changed')
    require(all(r['native_execution'] is False and r['automatic_promotions']==0 and r['current_statement'] and r['current_guards'] for r in rows.values()),'Invalid qualification authority')

def check_binding_lifecycle(lifecycle, prior, residuals):
    require(lifecycle['completed_bindings']==prior['completed_bindings'],'Unadmitted whole-binding closure or changed completed history')
    require(residuals['new_whole_binding_closures']==0,'Unexpected closure claim')
    require(all(r['full_parent_closed'] is False and not r['new_pending_records'] for r in residuals['residual_targets'].values()),'Original-parent closure or implicit new pending facet')

def main():
    roles=validate_input_versions(ROOT)
    contract=read(D+'root/publication-contract-v1.json')
    native=validate_native(contract)
    selected=read(roles['inputs']['selected_records']['path'])
    catalogue=read(D+'root/candidate-catalogue-v2.json')
    check_selected(selected,catalogue,contract)
    qpath=contract_input_path('reviewed_record_qualifications',contract)
    qdoc=read(qpath)
    proposed=read(D+'review-publication/receiver-qualification-proposals-v1.json')
    inherited=read('campaign-code/theory388/root/reviewed-record-receiver-qualifications-v3.json')
    check_qualifications(qdoc,roles,proposed,inherited)
    for role in ('mathematical_adjudication','coordinate_specification'):
        exact(contract[role])
    require(qdoc['current_qualification_admission']==contract['mathematical_adjudication'],'Stale active mathematical-adjudication role')
    require(contract['mathematical_adjudication']['path']==D+'root/mathematical-adjudication-v2.md','Unexpected final adjudication version')
    require(contract['coordinate_specification']['path']==D+'root/coordinate-specs-v3.json','Unexpected final coordinate version')
    coords=read(contract['coordinate_specification']['path'])['coordinates']
    require(len(coords)==contract['coordinate_count']==44,'Coordinate count differs')
    by_carrier={r[1]:r[2] for r in coords}
    require(by_carrier['t389-flat-rees-integral-fibre-and-supported-nearby-map']['central_multiplicities']==[2,1,1],'Rees central multiplicities changed')
    require(by_carrier['t389-k3-explicit-section-matrix-and-full-mukai-target']['D_square']==-6,'Mixed-object coordinates on wrong receiver')
    require(by_carrier['t389-equivariant-loss-stabilizer-transition-and-module-choice']['fibers']==[4,2048,4],'Work2 stabilizer coordinates on wrong receiver')
    require(by_carrier['t389-tag-inverse-history-to-native-recorder-map']['initialized_sweep_halting'] is False,'False initialized M1 halt')
    require(by_carrier['t389-k3-trace-ext2-map-and-marked-deformation']['literal_extension_Ext2_computed'] is False,'Source-p Ext gap applied to literal rank2 object')
    prior_lifecycle=read('campaign-code/theory388/root/local-debt-lifecycle-v1.json')
    lifecycle=read(roles['inputs']['local_debt_lifecycle']['path'])
    residuals=read(roles['inputs']['residual_decisions']['path'])
    check_binding_lifecycle(lifecycle,prior_lifecycle,residuals)
    require(lifecycle['root_mathematical_adjudication']==contract['mathematical_adjudication'],'Stale lifecycle mathematical-adjudication role')
    require(set(residuals['residual_targets'])=={r['id'] for r in selected['records']},'Residual record conservation failed')
    sources=read(qdoc['current_source_roles']['path'])
    source_expected={r['source_action_ordinal']:r for r in read(D+'review-publication/source-association-proposal-v1.json')['rows']}
    require({r['source_action_ordinal'] for r in sources['rows']}==set(range(46)),'Source action missing')
    for r in sources['rows']:
        expected=source_expected[r['source_action_ordinal']]
        require(r['source_association_class']==expected['class'] and r['receiver_local_source_mechanism_execution']==expected['source_mechanism_executed'],'Inflated source role')
        require(r['literal_source_action_closed'] is False and r['parent_pending'] is True and r['counts_as_new_independent_experiment'] is False,'Source closure or duplicate experiment credit')
    direct_pin_checks=0
    for r in selected['records']:
        for ref in r['evidence']+[r['written_proof']]:exact(ref);direct_pin_checks+=1
    old=read('atlas-deltas/theory388/checked-source-services-v1.json')
    new=read('atlas-deltas/theory389/checked-source-services-v1.json')
    require(new['services'][:155]==old['services'],'Inherited service prefix changed')
    require(len(new['services'])==165 and contract['new_checked_services']==10,'Service counts differ')
    require(contract['new_native_rules']==3 and contract['new_native_interfaces']==1,'Native component counts differ')
    checks=[]
    def rejection(name,call):
        try:call()
        except (ValueError,KeyError):checks.append(dict(name=name,rejected=True))
        else:raise ValueError('Hostile accepted: '+name)
    forged=copy.deepcopy(selected);forged['records'][0]['full_parent_closed']=True
    rejection('forged-original-parent-close',lambda:check_selected(forged,catalogue,contract))
    forged=copy.deepcopy(selected);forged['records'][0]['semantic_executable']=True
    rejection('forged-native-written-row',lambda:check_selected(forged,catalogue,contract))
    forged=copy.deepcopy(selected);forged['records'][0]['authority_class']='root-review-pending'
    rejection('stale-active-authority',lambda:check_selected(forged,catalogue,contract))
    forged=copy.deepcopy(qdoc);forged['current_selection']=inherited['current_selection']
    rejection('stale-selection-role',lambda:check_qualifications(forged,roles,proposed,inherited))
    forged=copy.deepcopy(qdoc);forged['current_source_roles']=inherited['current_source_roles']
    rejection('stale-source-role',lambda:check_qualifications(forged,roles,proposed,inherited))
    forged=copy.deepcopy(qdoc);forged['qualifications']=[r for r in forged['qualifications'] if r['record_id']!=proposed['qualifications'][0]['record_id']]
    rejection('missing-mandatory-current-qualification',lambda:check_qualifications(forged,roles,proposed,inherited))
    forged=copy.deepcopy(lifecycle);forged['completed_bindings'].append(dict(commitment_id='compiler-global-retained-choice',facet_id='unadmitted-forged-close'))
    rejection('forged-whole-binding-completion',lambda:check_binding_lifecycle(forged,prior_lifecycle,residuals))
    forged=copy.deepcopy(residuals);next(iter(forged['residual_targets'].values()))['full_parent_closed']=True
    rejection('forged-residual-parent-close',lambda:check_binding_lifecycle(lifecycle,prior_lifecycle,forged))
    result=dict(schema='Theory389ActualPublicationInputsAudit-v1',status='PASS',automatic_promotions=0,
                root_adjudicated=False,root_input_roles=pin(D+'root/input-versions-v1.json'),
                contract=pin(D+'root/publication-contract-v1.json'),qualification=pin(qpath),
                current_mathematical_adjudication=contract['mathematical_adjudication'],current_coordinate_specification=contract['coordinate_specification'],
                selected_records=roles['inputs']['selected_records'],source_roles=qdoc['current_source_roles'],
                registry=pin('atlas-deltas/theory389/checked-source-services-v1.json'),
                reviewed_records=74,source_actions=46,original_tests=67,consumed_predecessors=62,
                source_association_rows=len(sources['rows']),direct_evidence_pin_checks=direct_pin_checks,
                historical_whole_bindings_retained=len(lifecycle['completed_bindings']),new_whole_binding_closures=0,
                new_native_rules=3,new_native_interfaces=1,new_services=10,total_services=165,
                hostile_checks=checks,full_publication_and_closure_still_required=True)
    (OUT/'actual-inputs-review-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(status='PASS',hostile_checks=len(checks))))
if __name__=='__main__':main()
