#!/usr/bin/env python3
"""Conservation audit; optional current-root audit never promotes evidence."""
from collections import Counter
from pathlib import Path
import argparse,gzip,hashlib,json
R=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parent
cache={};pins={}
def raw(p):
 p=str(p);q=Path(p);q=q if q.is_absolute() else R/q
 return q.read_bytes()
def load(p):
 p=str(p)
 if p not in cache:
  b=raw(p);cache[p]=json.loads(gzip.decompress(b) if p.endswith('.gz') else b)
 return cache[p]
def pin(p):
 b=raw(p);return {'path':str(p),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
def ptr(d,p):
 for x in p.lstrip('/').split('/') if p else []:
  x=x.replace('~1','/').replace('~0','~');d=d[int(x)] if isinstance(d,list) else d[x]
 return d
def pairs(xs):return {(x['commitment_id'],x['facet_id']) for x in xs}
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--root-inputs');ap.add_argument('--published-portfolio');ap.add_argument('--seal',action='store_true');a=ap.parse_args()
 portfolio=load('campaign-code/theory387/successor-prep/advisory-successor-test-portfolio-v1.json');whole=load('campaign-code/theory387/successor-prep/whole-view-assignment-v1.json');validation=load('campaign-code/theory387/successor-prep/validation-v1.json')
 assert validation['status']=='PASS'
 assert len(portfolio['tests'])==57
 old=load('campaign-code/theory387/continuity-prep/complete-assignment-v1.json');oldwhole=load(old['whole_view']['path'])
 assert pairs(whole['operative_binding_assignments'])==pairs(oldwhole['operative_binding_assignments'])
 assert pairs(whole['completed_whole_inputs']['assignments'])==pairs(oldwhole['completed_whole_inputs']['assignments'])
 assert len(whole['completed_whole_inputs']['assignments'])==94
 assert not pairs(whole['operative_binding_assignments']) & pairs(whole['completed_whole_inputs']['assignments'])
 assert len(load(whole['all5307_historical_contexts']['path'])['contexts'])==5307
 quals=load(whole['additive_analytic_source_qualifications']['path'])['qualifications'];assert len(quals)==165 and Counter(x['retained_source_action_ordinal'] for x in quals)=={6:97,39:68}
 assert all(x['successor_test_context'] and x['successor_receiver_pass_requirement'] for x in whole['operative_binding_assignments'])
 assert {s for t in portfolio['tests'] for s in t['source_action_ordinals']}==set(range(46))
 for s,prior in zip(whole['source_action_assignments'],old['source_action_dependent_test_owners']):
  assert s['commitment_id']==prior['commitment_id'];oldlit=prior['original_literal_action']
  for key in ('original_action_ref','original_literal_next_action','original_literal_falsifier','literal_source_action_preserved'):
   assert s[key]==oldlit[key],(s['source_action_ordinal'],key)
 # Resolve newly authored pins and all old explicit file pins. Historical named
 # document refs retain their own immutable original documents; never renamespace.
 seenpins=set();seenrefs=set();unresolved=[]
 def walk(x,documents):
  if isinstance(x,dict):
   if {'path','bytes','sha256'}<=x.keys():
    key=(x['path'],x['sha256'],x['bytes'])
    if key not in seenpins:
     assert pin(x['path'])=={k:x[k] for k in ('path','bytes','sha256')},x['path'];seenpins.add(key)
   if 'json_pointer'in x and 'manifest'in x:
    mp=x['manifest'];path=mp['path'];key=(path,x['json_pointer'])
    if key not in seenrefs:ptr(load(path),x['json_pointer']);seenrefs.add(key)
   for v in x.values():walk(v,documents)
  elif isinstance(x,list):
   for v in x:walk(v,documents)
 for doc in (portfolio,whole):walk(doc,whole['reference_documents'])
 pending=['final root selected records/adjudication','current complete receiver coverage and residual handoff','completed-input lifecycle','final independent analytic review','actual published successor']
 root_checks={}
 if a.root_inputs:
  roles=load(a.root_inputs)
  selected=load(roles['selected_records']);root_checks['selected_root_adjudicated']=selected.get('root_adjudicated') is True
  sid={r['id'] for r in selected['records']};consumed={r for t in portfolio['tests'] for r in t['consumes_record_ids']};root_checks['all_current_records_consumed']=sid<=consumed
  cov=load(roles['complete_current_receiver_coverage']);rows=cov.get('rows',cov.get('bindings',[]));root_checks['all2290_current_receiver_pairs']=pairs(rows)==pairs(whole['operative_binding_assignments'])
  lifecycle=load(roles['completed_whole_inputs']);done=lifecycle.get('completed_bindings',lifecycle.get('assignments',[]));root_checks['all94_completed_inputs_preserved']=pairs(done)==pairs(whole['completed_whole_inputs']['assignments'])
  analytic=load(roles['independent_analytic_review']);root_checks['analytic_review_available']=len(analytic.get('records',[]))>=16
  admission=raw(roles['root_mathematical_adjudication']);assert admission;residual=load(roles['residual_decisions']);handoff=load(roles['residual_handoff'])
  root_checks['all_current_rows_root_adjudicated']=cov.get('root_adjudicated') is True and all(r.get('adjudicated_by')=='root' for r in rows)
  root_checks['no_broad_or_whole_closure_inferred']=all(not r['broader_parent_closed'] and not r['facet_closed'] for r in rows) and lifecycle['new_exact_local_discharges']==0 and residual['new_whole_binding_closures']==0 and handoff['all_original_parents_pending'] is True
  root_checks['all63_record_residuals_carried']=set(residual['residual_targets'])==sid and len(handoff['rows'])==len(sid)
  live=pairs(whole['operative_binding_assignments']);root_checks['residual_targets_are_literal_live_bindings']=all(pairs(r['existing_bindings'])<=live for r in residual['residual_targets'].values())
  root_checks['all46_current_source_reviews_pinned']=all('current_theory387_source_review' in r for r in whole['source_action_assignments'])
  precedence=load(roles['coverage_field_precedence']);qualification=load(roles['scoped_qualification_admission']);root_checks['current_v2_precedence_bound']=precedence['current_selected']==pin(roles['selected_records']) and precedence['current_residual_decisions']==pin(roles['residual_decisions']) and qualification['root_adjudicated'] is True
  assert all(root_checks.values()),root_checks
  pending=['actual published successor']
 if a.published_portfolio:
  published=load(a.published_portfolio);ps=published['tests'];root_checks['all57_published']=len(ps)==57 and {x['id'] for x in ps}=={x['id'] for x in portfolio['tests']}
  root_checks['published_all54_lineages']=set(range(1,55))<={x.get('inherited_original_ordinal') for x in ps}
  assert all(root_checks.values()),root_checks
  if a.root_inputs:pending=[]
 result={'schema':'Theory387SuccessorConservationAudit-v1','status':'PASS','scope':'Advisory plan conservation; current-root publication checks only when explicit final roles supplied.','tests':57,'inherited_tests':54,'parents':63,'facets':556,'bindings':2290,'completed_inputs':94,'literal_sources':46,'historical_contexts':5307,'additive_analytic_qualifications':165,'unique_file_pins_verified':len(seenpins),'explicit_manifest_pointers_resolved':len(seenrefs),'root_checks':root_checks,'pending_final_adoption_inputs':pending,'automatic_promotions':0,'successor_executed':False}
 audit_output=(R/'campaign-code/theory387/review-continuity/published-successor-audit-v1.json') if a.published_portfolio else (O/'final-audit-v1.json')
 audit_output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
 if a.seal:
  assert pending==['actual published successor'] and a.root_inputs and not a.published_portfolio, 'Advisory pre-adoption seal requires all final root roles; published audit is a separate later artifact.'
  files=[p for p in sorted(O.rglob('*')) if p.is_file() and p.name!='seal-v1.json' and '__pycache__'not in p.parts]
  assert all(p.stat().st_size<100_000_000 for p in files)
  (O/'seal-v1.json').write_text(json.dumps({'schema':'Theory387SuccessorAdvisorySeal-v1','files':[pin(p.relative_to(R)) for p in files],'authority':'Advisory successor preparation and conservation review; root alone admits.','automatic_promotions':0,'successor_executed':False,'published_successor_audit_pending':True},indent=2,sort_keys=True)+'\n')
 print(json.dumps(result,indent=2))
if __name__=='__main__':main()
