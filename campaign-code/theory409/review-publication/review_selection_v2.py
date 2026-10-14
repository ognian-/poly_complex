"""Review only the explicit versioned image-ring correction and runtime roles."""
from copy import deepcopy
from pathlib import Path
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from review_selection_v1 import R,D,O,read,pin,need,write,refs


def main():
    oldpath=D+'root/selected-records-input-v1.json';newpath=D+'root/selected-records-input-v2.json'
    old=read(oldpath);new=read(newpath);prior_review=read(O+'current-selection-review-v1.json')
    need(pin(oldpath)==prior_review['selected_records']==new['previous_revision'],'Frozen v1 selection changed')
    qualification=new['current_terminology_qualification'];term=read(O+'normalization-terminology-review-v1.json')
    actual=[]
    for before,after in zip(old['records'],new['records']):
        if before!=after:
            actual.append(before['ordinal'])
            expected=deepcopy(before)
            expected['statement']=before['statement'].replace('normalization rings','completed image rings')
            expected['guards'].append(qualification['qualified_statement'])
            need(after==expected,'Change beyond image-ring wording/guard')
    need(actual==qualification['affected_ordinals']==[21,24,32,33,51,80,81,86],'Affected records changed')
    need([new['records'][i-1]['id'] for i in actual]==term['affected_record_ids'],'Independent correction identity mismatch')
    need(len(new['records'])==len(old['records'])==89,'Selected record count changed')
    need({k:v for k,v in new.items() if k not in ['records','previous_revision','current_terminology_qualification','revision_reason']}=={k:v for k,v in old.items() if k!='records'},'Unexpected top-level authority change')
    need(qualification['new_mathematical_authority'] is False and qualification['evidence']==pin(D+'root/mathematical-adjudication-v1.md'),'Correction authority')
    revised=deepcopy(prior_review)
    revised.update(selected_records=pin(newpath),previous_review=pin(O+'current-selection-review-v1.json'),versioned_correction_review=pin(O+'normalization-terminology-review-v1.json'),changed_statement_ordinals=actual,only_changes='Eight statements replace normalization rings with completed image rings and append the explicit A_i versus B normalization-module guard. Root ancestry/qualification added; all other record fields and previous evidence unchanged.',old_review_scope_preserved=True)
    current_ref=write('current-selection-review-v2.json',revised)
    local=deepcopy(read(O+'local-binding-review-v1.json'))
    local.update(selected_records=pin(newpath),previous_review=pin(O+'local-binding-review-v1.json'),review_evidence=[current_ref,pin(O+'normalization-terminology-review-v1.json'),pin(O+'publication-input-review-v1.json')],versioned_correction_changes_no_binding_partition=True)
    local_ref=write('local-binding-review-v2.json',local)
    rolepath=D+'review-runtime/publication-role-map-v1.json';rolemap=read(rolepath)
    paths=[rolepath,rolemap['advisory']['path']]+[r['path'] for r in rolemap['roles'].values()]
    unique={};occurrences=0
    for path in paths:
        for _,ref in refs(read(path)):
            occurrences+=1;unique[tuple(ref[k] for k in ('path','bytes','sha256'))]=ref
    for ref in unique.values():need(pin(ref['path'])==ref,'Current runtime role pin mismatch: '+ref['path'])
    runtime=read(rolemap['roles']['runtime']['path']);native=read(rolemap['roles']['native']['path']);model=read(rolemap['roles']['model_card']['path'])
    need(runtime['status']=='PASS' and runtime['admitted_native_ports']==0,'Runtime authority')
    need(rolemap['validation']['trajectory_bridge']['training_ESS']==0 and rolemap['validation']['trajectory_bridge']['readiness_gate'] is False,'Trajectory authority')
    result=dict(schema='Theory409IndependentEvidenceIntegrityReview-v2',status='PASS-ADVISORY',automatic_promotions=0,independent_of_primary=True,selected_records=pin(newpath),previous_evidence_review=pin(O+'evidence-review-v1.json'),current_selection_review=current_ref,local_binding_review=local_ref,normalization_terminology_review=pin(O+'normalization-terminology-review-v1.json'),continuity_input_review=pin(O+'publication-input-review-v1.json'),runtime_role_map=pin(rolepath),runtime_roles=rolemap['roles'],runtime_advisory=rolemap['advisory'],runtime_current_direct_pins_checked=len(unique),runtime_current_pin_occurrences_checked=occurrences,current_pin_mismatches=[],effective_unique_historical_qualification_count=26,unchanged_mathematical_evidence_replayed=False,mathematical_promotion=False,scope='Versioned terminology correction and operative runtime-v2 pin audit. The initial450-pin review and full continuity/context audit remain historical inputs. Frozen v1 files are unchanged.',pending=['Current continuity-v2 projections must preserve the same exact statements/partition except the adopted terminology clarification.','Actual publication, public command/service checks, official closure and clean pushed equality remain separate root obligations.'])
    out=write('evidence-review-v2.json',result)
    print(json.dumps(dict(status='PASS-ADVISORY',selection=current_ref,local_binding=local_ref,evidence=out,runtime_pins=len(unique))))


if __name__=='__main__':main()
