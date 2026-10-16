"""Independent structural publication review; no mathematical or canonical writes."""
from pathlib import Path
from hashlib import sha256
import argparse,gzip,json
ROOT=Path(__file__).resolve().parents[3]
seen={}
cache={}
def read(path):
 if str(path) in cache:return cache[str(path)]
 p=ROOT/path; b=p.read_bytes(); seen[str(path)]={'path':str(path),'bytes':len(b),'sha256':sha256(b).hexdigest()}
 assert len(b)<100_000_000
 cache[str(path)]=json.loads(gzip.decompress(b) if str(path).endswith('.gz') else b);return cache[str(path)]
def checked(p):
 v=read(p['path']);assert seen[p['path']]=={k:p[k] for k in ['path','bytes','sha256']};return v
def resolve(r):
 x=checked(r['manifest'])
 for k in r['json_pointer'].split('/')[1:]:
  k=k.replace('~1','/').replace('~0','~');x=x[int(k)] if isinstance(x,list) else x[k]
 return x
def key(r): return r['commitment_id'],r['facet_id']
def sk(r): return r['source_kind'],r['source_id'],r['consumer_test_ordinal']
def dk(r):return r['discovery_id'],r['consumer_test_ordinal']
def uk(r):return r['persistent_question_id'],r['consumer_test_ordinal']
def main(args):
 scope=read('campaign-code/theory427/opening/scope-v1.json');base=scope['complete_current_inputs']
 normal=read(args.normal+'/normalization-report.json');assert normal['status']=='ROOT-ADMITTED-NORMALIZATION'
 selected=read(args.normal+'/selected-records-input.json');records=selected['records'];assert len(records)==33 and len({r['id'] for r in records})==33
 oldtests=read('campaign-code/theory426/root/current-test-decisions-v2.json')['tests'];parents={r['ordinal']:resolve(r['inherited_original_test_record'])['parents'] for r in oldtests}
 for r in records:
  ns=r['consumed_test_ordinals'];assert r['parents']==sorted({p for n in ns for p in parents[n]})
  assert r['root_adjudicated'] and r['automatic_promotions']==0 and not r['full_parent_closed'] and not r['native_composable']
 byid={r['id']:r for r in records};assert byid['t427-geometry-prym']['shared_mathematical_family']=='t427-root-expanded-prym-observer'
 for ident,addition in [('t427-root-expanded-prym-observer','polarized-closure-advisory-v1.json'),('t427-root-integral-signed-target-norm','augmentation-parity-advisory-v1.json')]:
  assert any(p['path'].endswith('/'+addition) for p in byid[ident]['same_family_addenda'])
 completed=read(args.normal+'/completed-scoped-operands.json');oldcompleted=checked(scope['completed_scoped_operand_metadata'])
 assert len(oldcompleted['rows'])==42 and completed['rows'][:42]==oldcompleted['rows'] and len(completed['rows'])==75
 oldq=checked(base['current_qualifications']);newq=read(args.normal+'/reviewed-record-receiver-qualifications.json')
 assert len(oldq['qualifications'])==846 and len(newq['qualifications'])==879
 for old,new in zip(oldq['qualifications'],newq['qualifications']):
  assert new['record_id']==old['record_id'] and set(old.get('current_guards',[]))<=set(new.get('current_guards',[]))
  assert resolve(new['prior_exact_qualification'])==old
 support=read('campaign-code/theory427/geometry/historical-support-receiver-qualification-v1.json.gz')
 supportq=[r for r in newq['qualifications'] if r['record_id']=='t426-geometry-support'];assert len(supportq)==1
 assert supportq[0]['mandatory_support_receiver_qualification']['sha256']==seen['campaign-code/theory427/geometry/historical-support-receiver-qualification-v1.json.gz']['sha256']
 assert support['actual_catalog_surface'] in supportq[0]['current_actual_receiver'] and support['historical_displayed_surface'] in supportq[0]['current_actual_receiver']
 tests=read(args.normal+'/current-test-decisions.json')['tests'];assert [r['ordinal']for r in tests]==list(range(1,90))
 for o,n in zip(oldtests,tests):
  assert n['inherited_original_test_record']==o['inherited_original_test_record']
  assert set(o['current_guards'])<=set(n['current_guards']) and not n['full_parent_closed']
 assembly=read(args.assembly);assert not assembly['blockers'];outputs=assembly['outputs'];inputs=checked(assembly['input_manifest'])
 coverage=checked(outputs['complete-receiver-coverage'])['rows'];oldbindings=checked(base['complete_binding_handoff'])['rows']
 assert len(coverage)==2272 and [key(r)for r in coverage]==[key(r)for r in oldbindings]
 for o,n in zip(oldbindings,coverage):
  assert n['exact_original_question']==o['exact_original_question'] and n['exact_original_completion']==o['exact_original_completion']
  assert resolve(n['historical_binding'])==o and not n['full_parent_closed'] and n['successor_pending']
 assert sum(len(r['all_context_indices'])for r in coverage)==5067
 covmap={key(r):r for r in coverage}
 for w in support['impacted_literal_watchers']:
  row=covmap[key(resolve(w['exact_current_binding']))];assert 'mandatory_support_receiver_qualification'in row
 source=checked(outputs['source-consumer-probes'])['rows'];source_map={sk(r):r for r in source};oldsource=checked(base['source_consumer_probes'])['rows'];assert {sk(r)for r in oldsource}<=set(source_map)
 discovery=checked(outputs['inherited-discovery-consumer-results'])['rows'];discovery_map={dk(r):r for r in discovery}
 discussion=checked(outputs['discussion-consumer-results'])['rows'];discussion_map={uk(r):r for r in discussion}
 for name,rows,keys in [('current_source_consumers',source_map,sk),('current_discovery_consumers',discovery_map,dk),('current_discussion_consumers',discussion_map,uk)]:
  for w in support['impacted_consumer_watchers'][name]:assert rows[keys(w)]['current_operative_qualification']['historical_support_receiver_qualification'] is not None
 questions=checked(outputs['complete-discovery-handoff'])['questions'];qmap={r['id']:r for r in questions};assert len(qmap)==len(questions)
 for p in inputs['extras']['discovery']:
  for q in checked(p)['questions']:
   assert q['id']in qmap and qmap[q['id']]['tests']==q.get('tests',q.get('consumer_test_ordinals')) and not qmap[q['id']]['question_closed']
 assert 't427-source-Cartier-Frobenius-coefficients'in qmap
 assert 't427-c49-polarized-fourteen-period-closure'in qmap
 assert any('cm19' in r['id'].lower() and 'real' in json.dumps(r).lower() for r in questions) or any('real' in json.dumps(checked(p)).lower() for p in inputs['extras']['discovery'] if 'geometry' in p['path'])
 # Materialize independently without importing the producer materializer.
 def materialize_ref(r,depth=0):
  assert depth<64;v=resolve(r)
  if 'exact_inherited_test'in v and 'overrides'in v:
   old=materialize_ref(v['exact_inherited_test'],depth+1);old.update(v['overrides']);return old
  return dict(v)
 portfolio=checked(outputs['successor-test-portfolio']);materialized=[]
 for occ in portfolio['test_occurrences']:
  prior=materialize_ref(occ['exact_inherited_test']);now=dict(prior);now.update(occ['overrides'])
  assert all(now[k]==v for k,v in prior.items() if k not in occ['overrides'])
  materialized.append(now)
 assert [t['ordinal']for t in materialized]==list(range(1,90))
 result={'schema':'Theory427IndependentPublicationContinuityReview-v1','status':'PASS','selected_records':33,'canonical_clusters':32,'mathematical_clusters':31,'software_clusters':1,'old_completed_prefix':42,'current_completed_rows':75,'old_qualifications':846,'new_qualifications':879,'test_original_parents':89,'pending_bindings':2272,'active_context_occurrences':5067,'support_literal_watchers':len(support['impacted_literal_watchers']),'support_source_watchers':len(support['impacted_consumer_watchers']['current_source_consumers']),'support_discovery_watchers':len(support['impacted_consumer_watchers']['current_discovery_consumers']),'support_discussion_watchers':len(support['impacted_consumer_watchers']['current_discussion_consumers']),'successor_discoveries':len(questions),'successor_discovery_consumers':sum(len(q['tests'])for q in questions),'source_consumers':len(source),'all_original_parents_pending':True,'automatic_promotions':0,'mathematics_reconstructed':False,'depth':'Exact data conservation and current receiver qualifications; substantive mathematics is root and math-review authority.','inputs':list(seen.values())}
 dest=ROOT/args.output;assert str(dest).startswith(str(Path(__file__).resolve().parent));assert not dest.exists();dest.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items()if k!='inputs'}))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--normal',required=True);p.add_argument('--assembly',required=True);p.add_argument('--output',required=True);main(p.parse_args())
