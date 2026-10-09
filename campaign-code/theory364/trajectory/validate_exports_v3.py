"""Exact byte/projection/state audit. No query, guard replay or promotion."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import gzip,json
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent

def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)
def digest(x):return sha256(canonical(x).encode()).hexdigest()
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
CACHE={}
def read(p):
 if p not in CACHE:
  q=ROOT/p;b=q.read_bytes();CACHE[p]=json.loads(gzip.decompress(b)if q.suffix=='.gz'else b)
 return CACHE[p]
def resolve(view):
 actual=read(view['manifest']['path'])
 for token in view['json_pointer'].split('/')[1:]:
  token=token.replace('~1','/').replace('~0','~');actual=actual[int(token)]if isinstance(actual,list)else actual[token]
 assert digest(actual)==view['record_canonical_sha256']
 return actual

def main():
 manifest=read('campaign-code/theory364/trajectory/manifest-v1.json');dataset=ROOT/manifest['dataset']['path']
 assert pin(dataset)==manifest['dataset']
 records=[json.loads(line)for line in dataset.read_text().splitlines()]
 assert len(records)==manifest['records']==len({r['trajectory_id']for r in records})
 references={}
 def collect(x):
  if isinstance(x,dict):
   if {'path','bytes','sha256'}<=x.keys():
    r={k:x[k]for k in ('path','bytes','sha256')};references[(r['path'],r['sha256'])]=r
   for k,v in x.items():
    # Root mathematical tables retain historical references as quotations,
    # not newly asserted live dependencies. Explicit lossless view pins apply.
    if k!='root_labels_preserved_verbatim':collect(v)
  elif isinstance(x,list):
   for v in x:collect(v)
 collect(manifest)
 for name in ['execution-freeze-v5.json','questions-actions-freeze-v5.json','finite-checker-transcripts-v1.json','model-card-v1.json','evaluation-v1.json','family-groups-v1.json']:
  collect(read('campaign-code/theory364/trajectory/'+name))
 origins=Counter();branches=Counter();resolved=parents=0;root_label_views=0;whole_context_pins=0
 pre=read('campaign-code/theory364/discovery-prep/runs/prospective-v1/receipt.json');post=read('campaign-code/theory364/postchange/receipt.json')
 pre_portfolio=read('campaign-code/theory364/discovery-prep/prospective-portfolio-v1.json');post_freeze=read('campaign-code/theory364/postchange/freeze.json')
 expected={'prospective':{p['request_id']:p for p in pre_portfolio['requests']},'postchange':{p['id']:p for p in post_freeze['requests']}}
 receipt_rows={'prospective':{p['request_id']:p for p in pre['requests']},'postchange':{p['id']:p for p in post['requests']}}
 exported={'prospective':set(),'postchange':set()}
 assert pin(pre_portfolio['baseline_configuration']['path'])==pre_portfolio['baseline_configuration']
 assert read(pre['freeze']['path'])['current_configuration']==pre_portfolio['baseline_configuration']
 for r in records:
  collect(r);origins[r['origin_class']]+=1
  assert r['automatic_promotions']==0 and r['training_eligible']is False
  for e in r['steps']:
   before,after=e['state_before'],e['state_after'];assert digest(before)==e['state_before_sha256']and digest(after)==e['state_after_sha256']
   assert before['derivation_digest']==digest(before['current_ast'])and after['derivation_digest']==digest(after['current_ast'])
   assert after['feedback_digest']==digest(e['feedback'])and after['remaining_checker_budget']==0
   assert e['action']==r['canonical_construction_ast']
   if 'root_labels_lossless_reference'in e['feedback']:resolve(e['feedback']['root_labels_lossless_reference']);root_label_views+=1
  if not r['origin_class'].startswith('actual-captured-source-'):continue
  raw=read(r['provenance']['actual_output']['path']);p=raw.get('frozen_proposal',raw.get('request',{}));result=raw.get('actual_query',raw.get('result'))
  origin=r['actual_source_origin'];rid=r['request_id'];row=receipt_rows[origin][rid]
  assert p==expected[origin][rid]and row['query']==p['query']and row['raw']['path']==r['provenance']['actual_output']['path']
  exported[origin].add(rid)
  assert r['provenance']['proposal']==p and r['parent_families']==p.get('target_parent_ids',p.get('parents',[]))
  assert r['canonical_construction_ast']['question']==p['query']and r['request_id']==p.get('request_id',p.get('id'))
  assert r['steps'][0]['feedback']['result_sha256']==digest(result)
  assert r['steps'][0]['feedback']['captured_error']==raw.get('error')
  assert r['full_source_branch_captured']is True
  branches[r['actual_source_origin']+':'+r['source_branch_status']]+=1
  if origin=='postchange':assert row['status']==r['source_branch_status']and row['source_query_branch_captured']is True and raw['source_query_branch_captured']is True
  context=r['full_context']
  assert context==raw.get('full_context',p.get('full_context')) and isinstance(context,dict) and context
  if isinstance(context,dict)and {'manifest','json_pointer','record_canonical_sha256'}<=context.keys():
   full=resolve(context);resolved+=1
   if r['actual_source_origin']=='postchange'and p['kind']=='parent':
    assert p['exact_original_question']is True and p['query']==full['question'];parents+=1
  elif {'path','bytes','sha256'}<=context.keys():
   assert pin(context['path'])=={k:context[k]for k in ('path','bytes','sha256')};whole_context_pins+=1
   whole=read(context['path'])
   if p['kind']=='new-facet':assert p['id'][10:]in {f['facet_id']for f in whole['facets']}
   elif p['kind']=='external-source':assert any(c['paper_id']==p['id'][9:]for c in whole['cards'])
   else:raise AssertionError('unexpected whole-document context branch')
  else:raise AssertionError('missing exact complete context view')
  if result is None:
   assert raw['error']['reason']in ('declared-intent-not-visible','conflicting-declared-intent')
   assert r['terminal_class']=='conditional'
  else:
   assert result['automatic_promotions']==0
   if r['actual_source_origin']=='postchange':assert result['current_root_adjudication']=='theory364-commitment-adjudication-v1.json'
 assert all(exported[k]==set(expected[k])==set(receipt_rows[k])for k in exported)
 groups=read('campaign-code/theory364/trajectory/family-groups-v1.json');crosswalk=groups['trajectory_to_family_crosswalk']
 flat=[rid for rs in crosswalk.values()for rid in rs]
 assert len(flat)==len(set(flat))==len(records)and set(flat)=={r['trajectory_id']for r in records}
 assert all(r['trajectory_id']in crosswalk[r['canonical_family_group']]for r in records)
 assert all(r.get('independent_mathematical_family_increment',0)==0 for r in records)
 assert origins['actual-captured-source-prospective']==146
 assert origins['actual-captured-source-postchange']==manifest['postchange_actual_events']
 assert origins['root-published-written-family']==11 and origins['fresh-bounded-guard-shadow']==40
 assert parents==63 and root_label_views==11
 assert resolved+whole_context_pins==origins['actual-captured-source-prospective']+origins['actual-captured-source-postchange']
 for ref in references.values():assert pin(ref['path'])==ref,ref['path']
 plan=read('campaign-code/theory364/trajectory/questions-actions-freeze-v5.json')
 v1=read('campaign-code/theory364/trajectory/questions-actions-freeze-v1.json')
 assert [r['action_id']for r in plan['actions']]==[r['action_id']for r in v1['actions']]
 assert [r['canonical_action_ast']for r in plan['actions']]==[r['canonical_action_ast']for r in v1['actions']]
 assert all(r['action_id']==digest(r['canonical_action_ast'])for r in plan['actions']+v1['actions'])
 assert plan['orders']==v1['orders']and plan['checker_calls_before_freeze']==0
 card=read('campaign-code/theory364/trajectory/model-card-v1.json')
 assert card['effective_independent_training_samples']==0 and card['training_performed']is False and card['weights_created']is False
 receipt=dict(schema='Theory364TrajectoryValidation-v1',status='PASS',dataset=pin(dataset),manifest=pin(OUT/'manifest-v1.json'),validator=pin(Path(__file__)),
  canonical_records=len(records),origin_counts=dict(origins),branch_counts=dict(branches),source_projection_exact=True,all_frozen_requests_raws_and_receipt_rows_equal=True,all_records_grouped_exactly_once=True,independent_family_increment=0,full_context_record_digests_resolved=resolved,whole_document_context_pins=whole_context_pins,all_source_contexts_preserved=True,
  exact_original_postchange_parents=parents,root_label_views_lossless=root_label_views,state_action_feedback_hashes_valid=True,
  frozen_action_ASTs_and_orders_unchanged_from_v1=True,references_checked=len(references),source_queries=0,new_local_guard_checks=0,native_checker_calls=0,
  effective_independent_training_samples=0,automatic_promotions=0)
 target=OUT/'validation-v1.json';assert not target.exists();target.write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n')
 refs=[pin(p)for p in sorted(OUT.glob('*'))if p.is_file()]
 freeze=OUT/'freeze-manifest.json';assert not freeze.exists();freeze.write_text(json.dumps(dict(schema='Theory364TrajectoryFreezeManifest-v1',
  campaign='Theory364',manifest=pin(OUT/'manifest-v1.json'),validation=pin(target),artifact_refs=refs,all_reference_hashes_valid=True,source_queries=0,
  native_checker_calls=0,automatic_promotions=0,effective_independent_training_samples=0,readiness='closed'),sort_keys=True,indent=2)+'\n')
 print(canonical(dict(status='PASS',freeze=pin(freeze),validation=pin(target),records=len(records),references_checked=len(references))))
if __name__=='__main__':main()
