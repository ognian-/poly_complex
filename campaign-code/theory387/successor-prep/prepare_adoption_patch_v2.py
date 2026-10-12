#!/usr/bin/env python3
"""Additively rebind the adopted57-test successor; never mutate sealed v1."""
from pathlib import Path
from functools import cache
import argparse,copy,gzip,hashlib,json
R=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parent
@cache
def raw(p):return (R/p).read_bytes()
@cache
def load(p):
 b=raw(p);return json.loads(gzip.decompress(b) if p.endswith('.gz') else b)
@cache
def pin(p):
 b=raw(p);return {'path':p,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def ref(p,j):return {'manifest':pin(p),'json_pointer':j,'full_record_preserved':True}
def pointer(d,p):
 for c in p.lstrip('/').split('/') if p else []:
  c=c.replace('~1','/').replace('~0','~');d=d[int(c)] if isinstance(d,list) else d[c]
 return d
def write(name,x):
 p=O/name;assert not p.exists(),f'Additive output already exists: {p}'
 p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');return pin(str(p.relative_to(R)))
def resolve(r):
 p=r['manifest']['path'];assert pin(p)==r['manifest'];return pointer(load(p),r['json_pointer'])
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--root-roles',required=True);a=ap.parse_args();roles=load(a.root_roles)
 originalseal=load('campaign-code/theory387/successor-prep/seal-v1.json')
 for f in originalseal['files']:assert pin(f['path'])==f,('sealed-v1-changed',f['path'])
 basepath='campaign-code/theory387/root/successor-test-portfolio-v1.json';base=load(basepath)
 assert base['root_adjudicated'] and len(base['tests'])==57
 selectedpath=roles['selected_records'];selected=load(selectedpath);assert selected['root_adjudicated']
 prior=load('campaign-code/theory387/root/selected-records-input-v2.json');assert {r['id'] for r in selected['records']}=={r['id'] for r in prior['records']} and len(selected['records'])==63
 wholebasepath='campaign-code/theory387/successor-prep/whole-view-assignment-v1.json';wholebase=load(wholebasepath)
 expected_sources={x['source_action_ordinal']:x for x in wholebase['source_action_assignments']}
 associations=[]
 for i,r in enumerate(selected['records']):
  for j,s in enumerate(r.get('source_action_results',[])):
   n=s['inventory_ordinal'];assert n in expected_sources
   assert s['literal_parent']==expected_sources[n]['commitment_id'],(r['id'],n,'literal-parent')
   assert s.get('automatic_promotions')==0 and s.get('source_theorem_automatically_imported') is False and s.get('whole_action_closed') is False,(r['id'],n,'authority')
   assert s.get('source_to_receiver_qualification') and s.get('remaining_operand'),(r['id'],n,'guard')
   ir=resolve(s['independent_source_review']);assert ir.get('ordinal',ir.get('inventory_ordinal'))==n and ir['commitment_id']==s['literal_parent'],(r['id'],n,'independent-receiver')
   pr=resolve(s['assignment']);assert pr.get('inventory_ordinal')==n and pr['commitment_id']==s['literal_parent'],(r['id'],n,'literal-assignment');assert s['root_adjudicated'] is True and s['new_parent_relation_inferred'] is False and s['main_record_statement_enlarged'] is False
   associations.append({'inventory_ordinal':n,'literal_parent':s['literal_parent'],'record_id':r['id'],'source_result_ref':ref(selectedpath,f'/records/{i}/source_action_results/{j}'),'independent_review':s['independent_source_review'],'application_kind':s['application_kind'],'main_record_statement_enlarged':False,'new_parent_relation_inferred':False,'qualification':s['source_to_receiver_qualification'],'remaining_operand':s['remaining_operand'],'whole_action_closed':False})
 assert {r['inventory_ordinal'] for r in associations}==set(range(46))
 portfolio=copy.deepcopy(base)
 portfolio.update({'schema':'Theory387AdvisorySuccessorTestPortfolio-v2','authority':'Advisory additive source-association and current-role rebind; root adoption required.','root_adjudicated':False,'root_adopted':False,'adjudicated_by':None,'historical_root_adopted_portfolio':pin(basepath),'historical_root_decision':base['root_decision'],'root_decision':'Pending root adoption of this additive current-role rebind; all57 experiments unchanged.','original_advisory_seal':pin('campaign-code/theory387/successor-prep/seal-v1.json'),'current_root_roles':{k:pin(v) for k,v in roles.items() if isinstance(v,str) and (R/v).exists()},'current_record_authority_pending':False,'source_association_coverage':{'literal_source_actions':46,'association_rows':len(associations),'root_selected':pin(selectedpath),'all_original_actions_remain_pending':True}})
 portfolio['historical_theory387_input_pins']=copy.deepcopy(base['inputs']);portfolio['inputs']=base['inputs']+[pin(selectedpath),pin(a.root_roles)]
 for t in portfolio['tests']:
  t['historical_prepatch_current_selected_input']=t['current_selected_input'];t['current_selected_input']=pin(selectedpath)
  t['historical_prepatch_current_record_refs']=t['current_theory387_selected_record_refs'];t['current_theory387_selected_record_refs']=[ref(selectedpath,f'/records/{i}') for i,r in enumerate(selected['records']) if r['id'] in t['consumes_record_ids']]
  t['historical_prepatch_coverage_field_precedence']=t['current_coverage_field_precedence'];t['current_coverage_field_precedence']=pin(roles['coverage_field_precedence'])
  t['current_scoped_qualification_admission']=pin(roles['scoped_qualification_admission']);t['current_searchable_source_result_refs']=[x['source_result_ref'] for x in associations if x['inventory_ordinal'] in t.get('source_action_ordinals',[])]
  t['root_adopted_experiment']=False;t['root_adoption_required']=True
 whole=copy.deepcopy(wholebase);whole.update({'schema':'Theory387AdvisorySuccessorWholeViewAssignment-v2','historical_prepatch_whole_view':pin(wholebasepath),'current_root_roles':portfolio['current_root_roles'],'current_selected':pin(selectedpath),'current_coverage_field_precedence':pin(roles['coverage_field_precedence']),'current_theory387_residual_decisions':pin(roles['residual_decisions']),'current_theory387_residual_handoff':pin(roles['residual_handoff']),'current_theory387_completed_whole_inputs':pin(roles['completed_whole_inputs']),'root_adjudicated':False,'root_adoption_required':True})
 residual=load(roles['residual_decisions'])['residual_targets']
 for b in whole['operative_binding_assignments']:
  b['historical_prepatch_precise_scoped_residual_refs']=b['current_precise_scoped_residual_refs'];pair=(b['commitment_id'],b['facet_id']);b['current_precise_scoped_residual_refs']=[ref(roles['residual_decisions'],'/residual_targets/'+rid.replace('~','~0').replace('/','~1')) for rid,r in residual.items() if pair in {(x['commitment_id'],x['facet_id']) for x in r['existing_bindings']}];b['current_coverage_field_precedence']=pin(roles['coverage_field_precedence'])
 for s in whole['source_action_assignments']:s['current_searchable_source_association_refs']=[x['source_result_ref'] for x in associations if x['inventory_ordinal']==s['source_action_ordinal']]
 # Frozen mathematical scope and original lineage are unchanged.
 keys=['id','ordinal','inherited_original_ordinal','experiment','next_exact_test','cheapest_falsifier','source_action_ordinals','consumes_record_ids','existing_bindings']
 assert all({k:t.get(k) for k in keys}=={k:o.get(k) for k in keys} for t,o in zip(portfolio['tests'],base['tests']))
 assert {(x['commitment_id'],x['facet_id']) for x in whole['operative_binding_assignments']}=={(x['commitment_id'],x['facet_id']) for x in wholebase['operative_binding_assignments']}
 assert whole['completed_whole_inputs']==wholebase['completed_whole_inputs']
 lifecycle=load(roles['completed_whole_inputs']);assert len(lifecycle['completed_bindings'])==94 and lifecycle['new_exact_local_discharges']==0
 assert len(whole['operative_binding_assignments'])==2290 and len(whole['parent_assignments'])==63 and len(whole['facet_assignments'])==556
 front=(R/'campaign-code/theory387/successor-prep/next-frontier-v1.md').read_text()+'\n## Additive publication binding\n\nAll57 experiments are unchanged. The final current selected records now expose\nall46 literal source-to-receiver applications through explicit searchable\nsource associations, with their own proofs, guards and residuals. The brane\nenergy convention retains physical unit4pi/3, so energies4pi/3 and8pi/3 remain\nthe resonant values in test20. Historical selected/coverage bytes remain\npinned; the new current-role map takes precedence. No source action closes.\n'
 assert not (O/'next-frontier-v2.md').exists();(O/'next-frontier-v2.md').write_text(front)
 sourcepin=write('searchable-source-associations-v2.json',{'schema':'Theory387SuccessorSearchableSources-v2','associations':associations,'automatic_promotions':0,'all_actions_pending':True});whole['current_searchable_source_associations']=sourcepin;wholepin=write('whole-view-assignment-v2.json',whole);portfolio['whole_view_assignments']=wholepin;portfolio['current_searchable_source_associations']=sourcepin;outs=[write('advisory-successor-test-portfolio-v2.json',portfolio),wholepin,sourcepin,pin('campaign-code/theory387/successor-prep/next-frontier-v2.md')]
 patch={'schema':'Theory387SuccessorAdoptionPatch-v2','status':'ready-for-root-adoption','root_admission':False,'automatic_promotions':0,'tests_unchanged':57,'admitted_input_record_ids_unchanged':63,'literal_source_actions':46,'searchable_source_associations':len(associations),'original_seal_unchanged':pin('campaign-code/theory387/successor-prep/seal-v1.json'),'historical_adopted_successor':pin(basepath),'current_roles':portfolio['current_root_roles'],'outputs':outs,'root_adoption_required':True,'actual_published_successor_audit_pending':True,'successor_executed':False}
 pp=write('adoption-patch-v2.json',patch)
 seal={'schema':'Theory387SuccessorAdvisorySeal-v2','files':outs+[pp,pin('campaign-code/theory387/successor-prep/prepare_adoption_patch_v2.py'),pin(a.root_roles)],'preserved_previous_seal':pin('campaign-code/theory387/successor-prep/seal-v1.json'),'authority':'Advisory additive current-role and source-association patch; root alone adopts.','automatic_promotions':0,'successor_executed':False,'published_successor_audit_pending':True}
 write('seal-v2.json',seal);print(json.dumps(patch,indent=2))
if __name__=='__main__':main()
