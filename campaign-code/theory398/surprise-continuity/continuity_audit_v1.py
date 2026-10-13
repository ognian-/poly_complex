"""Identity-based continuity inventory. Counts and presence do not adjudicate mathematics."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import json,gzip
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent;P=R/'campaign-code/theory398'
inputs={}
def load(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();inputs[str(p.relative_to(R))]={'path':str(p.relative_to(R)),'bytes':len(b),'sha256':sha256(b).hexdigest()};return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def read(p):return load(P/p)
def pair(r):return r['commitment_id'],r['facet_id']
scope=read('execution-scope-v1.json');op=load(scope['operative_view']['path']);expected=set(map(tuple,op['operative_pairs']));completed=set(map(tuple,op['completed_local_pairs']))
coverage=load('campaign-code/theory395-398/engineering/captures-v1/theory398/operative-receiver-coverage-v1.json')['rows'];original={pair(r):r for r in coverage};indices={pair(r):i for i,r in enumerate(coverage)}
assert expected==set(original) and expected.isdisjoint(completed)
assignments={l:read('root/assignment-'+l+'-v1.json') for l in ['analytic','geometry','integral-history','root-cantor']}
paths={'analytic':('analytic/binding-handoff-v1.json','rows'),'geometry':('geometry/binding-followups-v1.json','rows'),'integral-history':('integral-history/complete-binding-handoff-v1.json.gz','rows')}
allpairs=[];literal_mismatch=[];index_mismatch=[];blank=[];lane_counts={};whole_closures=[]
for lane,(path,key) in paths.items():
 rows=read(path)[key];seen=[pair(r) for r in rows];assert len(seen)==len(set(seen));assert set(seen)==set(map(tuple,assignments[lane]['binding_pairs']));allpairs+=seen
 for r in rows:
  pp=pair(r);o=original[pp]
  for field,alt in [('original_question',None),('original_completion_test','literal_completion_test'),('original_parent_question',None),('original_parent_completion_test',None)]:
   actual=r.get(field,r.get(alt)if alt else None)
   if actual!=o[field]:literal_mismatch.append({'pair':pp,'field':field,'lane':lane})
  actualindex=r.get('current_assignment_row_index',r.get('current_array_index'))
  if actualindex is not None and actualindex!=indices[pp]:index_mismatch.append({'pair':pp,'index':actualindex,'expected':indices[pp]})
  ref=r.get('full_current_binding_ref',r.get('inherited_coverage_ref'))
  if ref and 'json_pointer'in ref:
   a=int(ref['json_pointer'].split('/')[-1]);
   if pair(coverage[a])!=pp:index_mismatch.append({'pair':pp,'reference':ref})
  arg=r.get('receiver_local_argument',r.get('new_substantive_producer_argument'))
  if not arg:blank.append({'pair':pp,'missing':'new receiver-local argument'})
  if not r.get('next_exact_test',r.get('changed_receiver_followups')):blank.append({'pair':pp,'missing':'successor comparison'})
  for k in ['facet_closed','broader_parent_closed','whole_binding_closed','original_parent_closed','original_predicate_satisfied']:
   if r.get(k) is True:whole_closures.append({'pair':pp,'flag':k})
 lane_counts[lane]=len(rows)
assert len(allpairs)==len(set(allpairs))==2288 and set(allpairs)==expected
facets=set();facetcounts={}
for lane,path,key in [('analytic','analytic/facet-results-v1.json','facets'),('geometry','geometry/facet-followups-v1.json','records'),('integral-history','integral-history/facet-producer-guard-passes-v1.json','profiles')]:
 rows=read(path)[key];ff={r['facet_id']for r in rows};assert len(ff)==len(rows);facets|=ff;facetcounts[lane]=len(ff)
assert facets=={p[1]for p in expected} and len(facets)==555
alltests=[];test_receipts=[]
for lane,path in [('analytic','analytic/per-test-results-v1.json'),('geometry','geometry/per-test-results-v1.json'),('integral-history','integral-history/proposed-records-v1.json'),('root-cantor','root/cantor-candidate-results-v1.json')]:
 rows=read(path)['records'];tt=[r.get('ordinal',r.get('test_ordinal'))for r in rows];assert set(tt)=={r['ordinal'] for r in assignments[lane]['tests']};alltests+=tt
 for r in rows:test_receipts.append({'ordinal':r.get('ordinal',r.get('test_ordinal')),'id':r['id'],'lane':lane,'nonempty_changed_statement':bool(r.get('statement')),'nonempty_evidence':bool(r.get('evidence')),'nonempty_next_test':bool(r.get('next_exact_test')),'full_parent_completion_inferred':False})
assert Counter(alltests)==Counter(range(1,75)) and all(all(r[k]for k in ['nonempty_changed_statement','nonempty_evidence','nonempty_next_test'])for r in test_receipts)
sources=read('opening-review/source-obligations-v1.json');literal=[];supp=[]
for lane,path,key in [('analytic','analytic/source-action-results-v1.json','rows'),('geometry','geometry/source-actions-v1.json','source_actions'),('integral-history','integral-history/literal-source-coverage-v1.json','source_actions')]:
 rr=read(path)[key];oo=[r['source_action_ordinal']for r in rr];assert set(oo)==set(assignments[lane]['literal_source_action_ordinals']);literal+=oo
for lane,path,key in [('analytic','analytic/supplemental-source-results-v1.json','rows'),('geometry','geometry/source-actions-v1.json','supplemental_sources'),('integral-history','integral-history/supplemental-source-coverage-v1.json','sources'),('root-cantor','root/cantor-source-results-v1.json','rows')]:
 rr=read(path)[key];ids=[r['id']for r in rr];assert set(ids)==set(assignments[lane]['supplemental_source_ids']);supp+=ids
assert Counter(literal)==Counter(range(46));assert len(supp)==len(set(supp))==25 and set(supp)=={r['id']for r in sources['additional_sources']}
disc=read('opening-review/discovery-consumers-v1.json');dp={(r['discovery_id'],r['consumer_test_ordinal'])for r in disc['consumer_pairs']};all_dp=[];disc_receipts=[]
for lane,path,key in [('analytic','analytic/discovery-consumer-results-v1.json','rows'),('geometry','geometry/discovery-consumer-passes-v1.json','records'),('integral-history','integral-history/discovery-consumer-results-v1.json','rows'),('root-cantor','root/cantor-discovery-consumer-results-v1.json','rows')]:
 rows=read(path)[key];ids=[(r['discovery_id'],r['consumer_test_ordinal'])for r in rows];expected_lane={(r['discovery_id'],r['consumer_test_ordinal'])for r in assignments[lane]['additional_accepted_scope']['mandatory_current_discovery_pairs']};assert set(ids)==expected_lane;all_dp+=ids
 for r in rows:disc_receipts.append({'discovery_id':r['discovery_id'],'consumer_test_ordinal':r['consumer_test_ordinal'],'lane':lane,'record_file':path,'original_context_preserved':bool(r.get('full_original_question_ref',r.get('original_assignment_ref',r.get('original_question_refs',r.get('current_question_references'))))),'current_result_present':bool(r.get('actual_current_consumer_argument',r.get('mathematical_pass',r.get('actual_changed_consumer_result',r.get('current_probe_result'))))),'evidence_present':bool(r.get('evidence'))})
assert set(all_dp)==dp and len(all_dp)==len(dp)==287
assert all(all(r[k]for k in ['original_context_preserved','current_result_present','evidence_present'])for r in disc_receipts)
new=[]
for lane,path,key in [('analytic','analytic/discovery-handoff-v1.json','discoveries'),('geometry','geometry/discovery-feedback-v1.json','new_relations'),('integral-history','integral-history/new-discoveries-and-consumers-v1.json','rows'),('root-cantor','root/cantor-new-discoveries-v1.json','rows')]:
 rows=read(path)[key]
 for i,r in enumerate(rows):
  if lane=='analytic':cons=sorted(set(r['owned_consumers']+r['cross_lineage_consumers']))
  elif lane=='geometry':cons=r['test_ordinals']
  elif lane=='integral-history':cons=sorted(set(t['test_ordinal']for t in r['next_consumers']))
  else:cons=r['consumer_test_ordinals']
  assert cons and all(1<=x<=74 for x in cons)
  new.append({'id':r['id'],'lane':lane,'consumer_test_ordinals':cons,'full_record':{'manifest':inputs[str((P/path).relative_to(R))],'json_pointer':'/'+key+'/'+str(i)},'successor_must_conserve_full_row':True,'group_is_not_independent_training_example_per_consumer':True})
assert len(new)==len({r['id']for r in new})==50
out={'schema':'Theory398IndependentContinuityAudit-v1','authority':'Structural identity/provenance audit and selective receiver-local continuity reading. Does not promote or certify all inherited original mathematics.','automatic_promotions':0,'counts':{'parents':len({p[0]for p in expected}),'facets':len(facets),'exact_pending_binding_pairs':len(expected),'completed_pairs_retained_as_inputs':len(completed),'current_tests':74,'literal_source_actions':46,'supplemental_source_actions':25,'inherited_discovery_groups':len(disc['discoveries']),'inherited_discovery_consumer_pairs':len(dp),'new_primary_discovery_groups':len(new),'new_primary_discovery_consumer_pairs':sum(len(r['consumer_test_ordinals'])for r in new)},'binding_lane_counts':lane_counts,'facet_lane_counts_overlapping':facetcounts,'literal_field_mismatches':literal_mismatch,'current_index_or_reference_mismatches':index_mismatch,'missing_substantive_argument_or_successor_fields':blank,'whole_closure_flags':whole_closures,'all_current_tests':sorted(test_receipts,key=lambda r:r['ordinal']),'inherited_discovery_consumers':disc_receipts,'new_primary_discoveries':new,'original_index_guard':{'historical_indices_omitted_from_current_projection':sorted(set(range(2290))-{r['binding_index']for r in coverage}),'current_array_index_mapping_verified':True,'exact_pair_is_authoritative':True},'successor_publication_pending':True,'complete_Theory399_verification_done':False,'required_successor_conditions':['Conserve all2288 current exact pairs unless separately root-adjudicated whole predicate closure with residual handoff.','Conserve all555 facets and63 broader parents, all historical original predicates,96 completed input pairs and5307 contexts.','Keep all74 complete receiver families,46 literal and25 supplemental source obligations,287 inherited consumer pairs and all50 new primary discovery groups with every listed consumer.','Add the fresh projection-memory source application and new cross-line discovery; do not substitute it for existing Cantor-Haar/Work2/Gamma/compiler obligations.','Apply current review qualifications to inherited wording; old rho18-or20/K3-donor guards are historical inputs, not current uncertainty; keep original18-row target distinct from changed17-row target.','Preserve five-scale requested-fibre versus exact original-fibre distinction, uniform tail topology, and state conjugation qualifications.','Root must adjudicate every published statement and conserved producer relation; pointer/count coverage is not74 independent proofs or2288 independent experiments.'],'direct_inputs':list(inputs.values())}
(D/'continuity-audit-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps({'counts':out['counts'],'literal_mismatches':len(literal_mismatch),'index_mismatches':len(index_mismatch),'missing_fields':len(blank),'whole_closure_flags':len(whole_closures)},sort_keys=True))
