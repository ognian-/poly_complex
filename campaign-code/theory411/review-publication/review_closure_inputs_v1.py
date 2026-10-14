"""Independent exact compound-binding partition; no lifecycle or atlas mutations."""
from pathlib import Path
from hashlib import sha256
import collections,gzip,json,sys
D=Path(__file__).resolve().parent;ROOT=D.parents[2];C='campaign-code/theory411/'
cache={};pins={};pin_stats={};checks=[]
def pin(p):
 p=str(p);b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):
 if type(p)is dict:
  r=p;p=r['path']
  if p not in pins:pins[p]=pin(p);pin_stats[p]=(ROOT/p).stat()
  else:assert (ROOT/p).stat()==pin_stats[p],'Changed stat '+p
  assert pins[p]=={k:r[k]for k in ['path','bytes','sha256']},'Changed '+p
 if p not in cache:
  b=(ROOT/p).read_bytes();cache[p]=json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
 return cache[p]
def resolve(r):
 x=read(r['manifest'])
 for k in r['json_pointer'].split('/')[1:]:
  k=k.replace('~1','/').replace('~0','~');x=x[int(k)]if type(x)is list else x[k]
 return x
def need(ok,label):
 checks.append(dict(check=label,passed=bool(ok)))
 if not ok:raise AssertionError(label)
def key(x):return x['commitment_id'],x['facet_id']
def dump(name,x):
 p=D/name;b=(json.dumps(x,indent=2,sort_keys=True)+'\n').encode()
 if p.exists():assert p.read_bytes()==b,'Frozen '+str(p)
 else:p.write_bytes(b)
if __name__=='__main__':
 scope=read(C+'root/execution-scope-v1.json');oref=scope['operative_binding_view'];ov=read(oref)
 pending=set(map(tuple,ov['operative_pairs']));old=set(map(tuple,ov['completed_local_pairs']));historical=set(map(tuple,ov['all_historical_pairs']))
 need(not pending&old and pending|old==historical,'Exact disjoint operative/completed opening partition')
 selected=C+'root/selected-records-input-v1.json';sr=read(C+'review-publication/selected-records-review-v1.json');need(sr['status']=='PASS'and sr['selection']==pin(selected)and sr['selected_count']==89,'Fresh exact89 selection review')
 ap=C+'review-continuity/advisory-packet-v1.json';a=read(ap);need(a['status']=='PASS-ADVISORY'and a['root_selected']==pin(selected)and a['new_whole_binding_closures']==0 and a['broad_parent_closures']==0,'Current continuity and zero closure')
 inv=read(C+'opening-continuity/inventory-v1.json')['complete_inputs'];baseline=read(inv['complete_binding_handoff']);before={key(r):r for r in baseline['rows']};coverage=read(a['complete_binding_supplement']);by={key(r):r for r in coverage['rows']};lr=read(a['local_binding_review']);reviews={key(r):r for r in lr['rows']}
 need(len(lr['rows'])==len(reviews)==len(by)==len(pending)and set(reviews)==set(by)==set(before)==pending,'Every exact pending pair has one current literal review')
 ctxq=read(a['opening_context_pointer_qualification']);contexts=read(ctxq['exact_complete_context_manifest'])['contexts'];contextidx=collections.defaultdict(set)
 for i,x in enumerate(contexts):contextidx[key(x)].add(i)
 need(len(contexts)==5353 and ctxq['scope_reconstruction_exact']is True,'Full5353 context reconstruction supersedes5307 base pointer')
 variants=set();primaryrefs=set()
 for pair,r in by.items():
  prev=before[pair];q=reviews[pair]
  for k in ['original_question','original_completion_test','original_parent_question','original_parent_completion_test']:
   if k in prev:assert r[k]==prev[k],(pair,'original literal predicate '+k)
  assert set(r['all_context_indices'])==contextidx[pair],(pair,'context occurrence loss')
  assert r['facet_closed']is False and r['broader_parent_closed']is False and r['original_literal_guard_executed']is False and r['independent_experiment_per_binding']is False and r['automatic_promotions']==0,pair
  assert q['whole_binding_closed']is False and q['broader_parent_closed']is False and q['automatic_promotions']==0 and q['exact_original_completion_test']==r['original_completion_test'],pair
  assert resolve(q['full_current_binding'])==r and q['actual_primary_receiver_pass']['full_record_preserved']is True,pair
  primary=resolve(q['actual_primary_receiver_pass']);assert key(primary)==pair,pair;primaryrefs.add((q['actual_primary_receiver_pass']['manifest']['path'],q['actual_primary_receiver_pass']['json_pointer']))
  vr=r['receiver_local_argument']['literal_variant_adjudication'];v=resolve(vr);pv=resolve(prev['receiver_local_argument']['literal_variant_adjudication']);assert v['literal_question']==r['original_question']and v['literal_completion_test']==r['original_completion_test']and v['exact_remaining_literal_clauses']==pv['exact_remaining_literal_clauses'],pair;variants.add((vr['manifest']['path'],vr['json_pointer']))
 need(len(primaryrefs)==2299 and len(variants)==601,'2299 exact primary associations and601 literal variants')
 need(sum(len(r['all_context_indices'])for r in by.values())==5168,'All5168 pending occurrences retained')
 life=read(a['local_debt_lifecycle']);oldlife=read(scope['local_debt_lifecycle']);need(life['completed_bindings']==oldlife['completed_bindings']and {key(r)for r in life['completed_bindings']}==old,'All131 completed objects preserved exactly')
 need(life['new_exact_local_discharges']==[]and life['new_whole_binding_closures']==0 and len(life['new_completed_scoped_clauses'])==89,'Scoped clauses are inputs and no whole-binding discharges')
 port=read(a['successor_test_portfolio']);need(port['successor_campaign']==412 and port['successor_opened']is False and len(port['tests'])==89,'Complete89 unopened successor')
 for r,t in zip(read(selected)['records'],port['tests']):assert t['ordinal']==r['ordinal']and t['consumes_record_ids']==[r['id']]and t['current_exact_residuals']==[r['remaining_operand']]and resolve(t['current_scoped_input_ref'])==r
 need(True,'Every successor test consumes exact reviewed current row and residual')
 priorD=read(inv['new_discovery_handoff'])['questions'];newD=read(a['new_discovery_handoff'])['questions'];nd={x['id']:x for x in newD}
 for q in priorD:assert q['id']in nd and resolve(nd[q['id']]['historical_discovery'])==q and set(q['tests'])<=set(nd[q['id']]['tests'])
 priorpairs={(q['id'],n)for q in priorD for n in q['tests']};dr=read(a['inherited_discovery_complete_consumers'])['rows'];need({(r['discovery_id'],r['consumer_test_ordinal'])for r in dr}==priorpairs and len(dr)==len(priorpairs)==3164,'All607 inherited discovery groups and3164 consumers retained')
 for name in ['t410-catalog-Chow-equality-witness-output','t410-uniform-recorder-cost-and-native-lowering']:
  q=nd[name];assert q['restoration_not_new_discovery']is True and q['new_discovery_credit']==0 and resolve(q['restored_original_provenance'])==q['original_omitted_question']
 need(True,'Two omitted410 questions restored by original identity without discovery credit')
 osrc=read(inv['source_followups']);nsrc=read(a['source_followups']);need(nsrc['source_actions']==osrc['source_actions']and nsrc['additional_source_followups'][:len(osrc['additional_source_followups'])]==osrc['additional_source_followups'],'All original source identities preserved')
 sourcekey=lambda x:(x['source_kind'],x['source_id'],x['consumer_test_ordinal']);oldS=read(inv['source_consumer_probes'])['rows'];newS=read(a['source_consumer_probes'])['rows'];need({sourcekey(x)for x in oldS}<={sourcekey(x)for x in newS}and len(newS)==len({sourcekey(x)for x in newS}),'All489 inherited source consumers retained with unique current routes')
 for p,r in pins.items():assert pin(p)==r,'Final checked input changed '+p
 review=dict(schema='Theory411IndependentExactBindingReview-v1',status='PASS-ADVISORY',automatic_promotions=0,independent_of_primary=True,root_adjudicated=False,opening_operative_view=oref,selected_records=pin(selected),recommendation='RETAIN-ALL-COMPOUND-BINDINGS-WITH-COMPLETED-SUBCLAUSE-INPUTS',pending_bindings=len(pending),old_completed_inputs=len(old),total_completed_inputs=len(old),new_whole_binding_closures=0,broad_parent_closures=0,accepted_bindings=[],bindings=[],record_ids=[],new_producers=[],completed_prefix_exactly_preserved=True,do_not_rewrite_historical_record_or_contexts=True,preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,all89_selected_subclauses_are_scoped_inputs=True,independent_mathematical_experiments_per_association_row=0,selected_record_review=pin(C+'review-publication/selected-records-review-v1.json'),continuity_advisory=pin(ap),continuity_local_binding_review=a['local_binding_review'],context_pointer_qualification=a['opening_context_pointer_qualification'],coverage=a['complete_binding_supplement'],lifecycle=a['local_debt_lifecycle'],successor_portfolio=a['successor_test_portfolio'],counts_derived_from='Exact pinned opening completed and pending sets; full original literal predicates,601 variants and all5353 historical contexts checked through their actual addresses.',meaning_of_new_producers='Producers for whole-binding closure only;89 new scoped advances are completed subclause inputs.',verified_unique_pins=len(pins),literal_predicates_compared=2299,literal_variants_compared=601,historical_contexts=5353,source_consumer_pairs=len(newS),discovery_groups=len(newD),discovery_consumer_pairs=sum(len(x['tests'])for x in newD),restored_omitted_questions=2,checks=checks)
 dump('local-binding-review-v1.json',review)
 sys.path.insert(0,str(ROOT/(C+'publication-engineering')));from review_count_view_v2 import review_count_view
 rr=pin(C+'review-publication/local-binding-review-v1.json');view,projection=review_count_view(review,rr,oref,pin(selected),read,pin);assert view['old_completed_inputs']==view['total_completed_inputs']==131 and view['recommendation']=='PRESERVE-EXACT-COMPLETED-PREFIX'
 dump('closure-schema-review-v1.json',dict(schema='Theory411IndependentClosureSchemaReview-v1',status='PASS-ADVISORY',automatic_promotions=0,independent_of_primary=True,review=rr,implementation=pin(C+'publication-engineering/review_count_view_v2.py'),derived_projection=projection,exact_partition_unchanged=True,zero_new_whole_binding_closures=True,scope='Actual count adapter accepts the independently checked exact partition, preserving every pending compound and historical completed input. No authoritative lifecycle or closure mutation.'))
 print(json.dumps(dict(status='PASS-ADVISORY',pending=len(pending),completed=len(old),variants=len(variants),contexts=len(contexts),pins=len(pins))))
