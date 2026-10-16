"""Bounded structural/hostile checks. No mathematical or publication authority."""
from common_v1 import *
from materialize_successor_v1 import materialize_tests
import argparse,importlib.util,tempfile

def run(report_path,version):
 s=Store();report=s.read(report_path);inp=s.checked(report['input_manifest']);scope=s.checked(inp['opening_scope']);outputs=report['outputs'];checks=[]
 def check(name,predicate):need(predicate,name);checks.append(name)
 def rejects(name,f):
  try:f()
  except (ValueError,KeyError,IndexError,TypeError,FileNotFoundError):checks.append(name);return
  raise ValueError('Did not refuse: '+name)
 old=s.checked(scope['current_execution_test_portfolio']);new=s.checked(outputs['successor-test-portfolio']);ot=materialize_tests(old,s);nt=materialize_tests(new,s)
 check('89-materialized-test-views',len(nt)==89)
 for i,(o,n,occ)in enumerate(zip(ot,nt,new['test_occurrences']),1):
  for k,v in o.items():
   if k not in occ['overrides'] and k!='source':check('test-'+str(i)+'-preserves-'+k,n[k]==v)
  check('test-'+str(i)+'-pending',n['full_parent_closed']is False)
  check('test-'+str(i)+'-exact-actual-pass',s.resolve(occ['overrides']['current_exact_test_pass'])is not None)
 c=report['counts'];selected=s.checked(inp['root_selection'])['records'];check('31-scoped-one-pending',sum(r['record_kind']=='scoped-result'for r in selected)==31 and sum(r['record_kind']=='pending-question'for r in selected)==1)
 check('all89-current-guards',all(type(t.get('current_guards'))is list and t['current_guards']and all(type(g)is str and g.strip()for g in t['current_guards'])for t in nt))
 check('all89-historical-guard-arrays-preserved',all(all(t['historical_inherited_guards'].get(k)==o[k]for k in ['guards','inherited_guards','current_guards']if k in o)for o,t in zip(ot,nt)))
 completed=s.checked(inp['current_completed_scoped_operands']);check('42-completed-local-operands',len(completed['rows'])==42);check('old11-completed-prefix',completed['rows'][:11]==s.checked(scope['completed_scoped_operand_metadata'])['rows'])
 check('32-distinct-records-not89',c['current_records']==32);check('2272-pending-bindings',c['pending_bindings']==2272);check('557-facets',c['pending_facets']==557);check('63-parents',c['parents']==63);check('158-completed-bindings',c['completed_bindings']==158);check('601-literal-variants',c['literal_variants']==601);check('5353-contexts',c['historical_contexts']==5353)
 coverage=s.checked(outputs['complete-receiver-coverage'])['rows'];oldcov=s.checked(scope['complete_current_inputs']['complete_binding_handoff'])['rows']
 check('all2272bindingidentities',len(coverage)==2272 and [pair(r)for r in coverage]==[pair(r)for r in oldcov])
 check('alloriginalquestionpins',all(r['exact_original_question']==o['exact_original_question']and r['exact_original_completion']==o['exact_original_completion']for r,o in zip(coverage,oldcov)))
 check('allcurrentownerpasses',all(s.resolve(r['actual_primary_receiver_pass']['actual_pass'])is not None for r in coverage))
 q=s.checked(outputs['complete-discovery-handoff']);check('late425projectionquestion',any(r['id']=='t425-current-view-receiver-projection'for r in q['questions']));check('1261inheriteddiscoveries',q['inherited_discoveries']==1261);check('all12geometry-residuals',sum(r['id'].startswith('t426-geometry-')and r['id'].endswith('-persistent-residual')for r in q['questions'])==12)
 check('54discussionconsumers',len(s.checked(outputs['discussion-consumer-results'])['rows'])==54)
 source=s.checked(outputs['source-consumer-probes']);check('1501inheritedsourceconsumers',source['inherited_consumer_pairs']==1501)
 check('178explicitcablewatchers',sum(len(r.get('mandatory_current_qualifications',[]))for r in source['rows'])==178)
 check('allstagedphysicalfilesunder100MB',all((ROOT/p['path']).stat().st_size<CAP for p in outputs.values()))
 p=copy.deepcopy(inp['opening_scope']);p['sha256']='0'*64;rejects('changed-digest-refuses',lambda:Store().checked(p))
 p=copy.deepcopy(inp['opening_scope']);p['bytes']+=1;rejects('changed-size-refuses',lambda:Store().checked(p))
 p=copy.deepcopy(inp['opening_scope']);p['path']='campaign-code/theory426/publication-engineering/missing-input.json';rejects('missing-file-refuses',lambda:Store().checked(p))
 rejects('duplicate-json-refuses',lambda:parse(b'{"a":1,"a":2}'))
 rejects('nonfinite-json-refuses',lambda:parse(b'{"a":NaN}'))
 rejects('external-path-refuses',lambda:location('../outside.json'))
 rejects('missing-pointer-refuses',lambda:s.resolve(ref(inp['opening_scope'],'/missing')))
 rejects('invalid-pointer-escape-refuses',lambda:s.resolve(ref(inp['opening_scope'],'/~2bad')))
 bad=copy.deepcopy(new);bad['schema']='Wrong';rejects('wrong-portfolio-schema',lambda:materialize_tests(bad,s))
 bad=copy.deepcopy(new);bad['test_occurrences'][0]['overrides']['ordinal']=2;rejects('duplicate-test-ordinal',lambda:materialize_tests(bad,s))
 import publish_admitted_v1 as pub,close_segmented_v1 as close
 rejects('unadmitted-publication-template',lambda:pub.validate_admission(Store(),OWN+'publication-admission-template-v4.json'))
 rejects('unadmitted-closure-template',lambda:close.validate_admission(Store(),OWN+'closure-admission-template-v4.json'))
 rejects('publication-install-needs-root-flag',lambda:pub.install('missing','missing',False))
 rejects('closure-install-needs-root-flag',lambda:close.install('missing','missing',False))
 check('legacy-ledger-exact',pin('discovery-frontier/commitments-v1.jsonl')==dict(path='discovery-frontier/commitments-v1.jsonl',bytes=99934546,sha256='1ab14dbb2a106f8eece427e35242680722aa476c666f87db542027995c1384c9'))
 s.finish();return write_owned(OWN+f'engineering-validation-v{version}.json',dict(schema='Theory426PublicationEngineeringValidation-v1',status='PASS-STRUCTURAL-HOSTILE-ONLY',report=pin(report_path),implementation=pin(OWN+'validate_engineering_v1.py'),checks=checks,check_count=len(checks),actual_publication_staged=False,actual_closure_staged=False,mathematical_authority=False,automatic_promotions=0))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--report',required=True);p.add_argument('--version',type=int,required=True);a=p.parse_args();print(json.dumps(run(a.report,a.version),indent=2))
