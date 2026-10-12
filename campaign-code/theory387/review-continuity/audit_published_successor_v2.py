#!/usr/bin/env python3
"""Audit root adoption of the sealed additive57-test successor patch."""
import argparse,hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parent
def load(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return {'path':p,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def main():
 p=argparse.ArgumentParser();p.add_argument('--published-portfolio',required=True);p.add_argument('--input-versions');p.add_argument('--phase',choices=['adoption','published'],default='published');a=p.parse_args()
 advisory=load('campaign-code/theory387/successor-prep/advisory-successor-test-portfolio-v2.json');actual=load(a.published_portfolio)
 checks={'root_adopted':actual.get('root_adjudicated') is True and actual.get('root_adopted') is True,'all57_tests':len(actual['tests'])==57 and {x['id'] for x in actual['tests']}=={x['id'] for x in advisory['tests']},'all63_records':{r for t in actual['tests'] for r in t['consumes_record_ids']}=={r for t in advisory['tests'] for r in t['consumes_record_ids']},'complete_whole_view_pinned':actual['whole_view_assignments']==advisory['whole_view_assignments'],'source_associations_pinned':actual['current_searchable_source_associations']==advisory['current_searchable_source_associations'],'automatic_promotions_zero':actual['automatic_promotions']==0}
 checkkeys=['id','ordinal','inherited_original_ordinal','experiment','next_exact_test','cheapest_falsifier','source_action_ordinals','consumes_record_ids','existing_bindings','current_selected_input','current_theory387_selected_record_refs','current_coverage_field_precedence','current_searchable_source_result_refs']
 checks['all_math_and_current_refs_preserved']=all({k:x.get(k) for k in checkkeys}=={k:y.get(k) for k in checkkeys} for x,y in zip(actual['tests'],advisory['tests']))
 for version in (1,2):
  seal=load(f'campaign-code/theory387/successor-prep/seal-v{version}.json');checks[f'seal_v{version}_unchanged']=all(pin(f['path'])==f for f in seal['files'])
 whole=load(actual['whole_view_assignments']['path']);source=load(actual['current_searchable_source_associations']['path'])
 checks['all2290_and94_conserved']=len(whole['operative_binding_assignments'])==2290 and len(whole['completed_whole_inputs']['assignments'])==94
 checks['all46_source_actions']=len(whole['source_action_assignments'])==46 and {x['inventory_ordinal'] for x in source['associations']}==set(range(46))
 checks['all63_parents556_facets']=len(whole['parent_assignments'])==63 and len(whole['facet_assignments'])==556
 admission=load('campaign-code/theory387/root/successor-whole-view-admission-v1.json');checks['whole_view_explicitly_root_adopted']=admission['root_adjudicated'] is True and admission['whole_view']==actual['whole_view_assignments'] and admission['source_associations']==actual['current_searchable_source_associations']
 if a.input_versions:
  roles=load(a.input_versions)['inputs'];checks['published_role_map_selects_current_successor']=roles['successor_portfolio']==pin(a.published_portfolio);checks['published_role_map_selects_current_records']=roles['selected_records']==actual['tests'][0]['current_selected_input']
 result={'schema':'Theory387PublishedSuccessorAudit-v2','status':'PASS' if all(checks.values()) else 'FAIL','phase':a.phase,'global_successor_publication_audited':a.phase=='published','checks':checks,'published_portfolio':pin(a.published_portfolio),'advisory_v2_seal':pin('campaign-code/theory387/successor-prep/seal-v2.json'),'automatic_promotions':0,'successor_executed':False}
 out=O/('adopted-successor-audit-v2.json' if a.phase=='adoption' else 'published-successor-audit-v2.json');assert not out.exists(),'Additive output exists';out.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(result,indent=2));assert all(checks.values())
if __name__=='__main__':main()
