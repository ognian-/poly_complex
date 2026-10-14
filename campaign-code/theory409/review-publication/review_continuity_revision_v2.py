"""Independent reverse comparison of every terminology-only continuity revision."""
from pathlib import Path
import gzip
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from review_selection_v1 import R,D,O,pin,need,write


def read(path):
    raw=(R/path).read_bytes()
    return json.loads(gzip.decompress(raw) if path.endswith('.gz') else raw)


def main():
    base=D+'review-continuity/';path=base+'revision-validation-v2.json';revision=read(path)
    old=read(revision['selection_previous']['path']);new=read(revision['selection_current']['path'])
    mapping={(r['current']['path'],r['current']['bytes'],r['current']['sha256']):r['previous'] for r in revision['changed_role_files']}
    ref=revision['selection_current'];mapping[(ref['path'],ref['bytes'],ref['sha256'])]=revision['selection_previous']
    statements={b['statement']:a['statement'] for a,b in zip(old['records'],new['records']) if a['statement']!=b['statement']}
    guard=new['current_terminology_qualification']['qualified_statement']
    def reverse(value):
        if isinstance(value,dict):
            if set(value)=={'path','bytes','sha256'}:
                key=(value['path'],value['bytes'],value['sha256'])
                if key in mapping:return mapping[key]
            return {k:reverse(v) for k,v in value.items()}
        if isinstance(value,list):return [reverse(v) for v in value if v!=guard]
        if isinstance(value,str):return statements.get(value,value)
        return value
    results=[]
    for item in revision['changed_role_files']:
        need(pin(item['previous']['path'])==item['previous'] and pin(item['current']['path'])==item['current'],'Changed revision pin')
        before=read(item['previous']['path']);after=read(item['current']['path']);restored=reverse(after)
        if item['current']['path']==base+'advisory-packet-v2.json':
            need(after['previous_revision']==item['previous'],'Advisory exact prior pin')
            need(after['selection_terminology_qualification']==new['current_terminology_qualification'],'Advisory exact qualification')
            need(after['schema']==before['schema'].replace('-v1','-v2'),'Advisory schema version')
            restored.pop('previous_revision');restored.pop('selection_terminology_qualification');restored['schema']=before['schema']
        need(restored==before,'Unexpected substantive change: '+item['current']['path'])
        results.append(dict(previous=item['previous'],current=item['current'],exact_reverse_comparison=True))
    result=dict(schema='Theory409IndependentPublicationInputRevisionReview-v2',status='PASS-ADVISORY',automatic_promotions=0,independent_of_primary=True,previous_input_review=pin(O+'publication-input-review-v1.json'),current_selection_review=pin(O+'current-selection-review-v2.json'),revision_receipt=pin(path),current_continuity_advisory=pin(base+'advisory-packet-v2.json'),current_coverage=pin(base+'complete-binding-supplement-v2.json.gz'),current_successor=pin(base+'successor-test-portfolio-v2.json'),reviewed_role_count=len(results),roles=results,method='Reverse only the exact declared current-to-previous file pins, eight complete statement strings and the one appended normalization-module guard. The advisory alone also adds its previous_revision/qualification and changes its schema suffix. Every restored document equals its pinned v1 object.',all_other_contexts_predicates_sources_consumers_residuals_and_completed_inputs_exactly_preserved=True,mathematical_replay=False,new_independent_execution_credit=0,whole_binding_closures=0,implementation=pin(O+'review_continuity_revision_v2.py'))
    out=write('publication-input-review-v2.json',result)
    print(json.dumps(dict(status='PASS-ADVISORY',review=out,roles=len(results))))


if __name__=='__main__':main()
