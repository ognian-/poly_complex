#!/usr/bin/env python3
"""Advisory opening inventory; no mathematical execution or authority mutation."""
import collections, gzip, hashlib, json, re
from pathlib import Path

OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[2]
assert ROOT.name=='poly_complex'
PATHS={
 'scope':'planning/after-theory395/scope-v1.json',
 'portfolio':'campaign-code/theory395/root/successor-test-portfolio-v1.json',
 'input_versions':'campaign-code/theory395/root/input-versions-v1.json',
 'coverage':'campaign-code/theory395/root/complete-receiver-coverage-v1.json',
 'operative':'campaign-code/theory395/root/operative-successor-view-v1.json',
 'lifecycle':'campaign-code/theory395/root/local-debt-lifecycle-v1.json',
 'residuals':'campaign-code/theory395/root/residual-handoff-v1.json',
 'sources':'campaign-code/theory395/continuity-review/source-followups-v3.json',
 'literal_sources':'campaign-code/theory386/continuity-prep/generated/all-literal-source-actions-v1.json',
 'source_review':'campaign-code/theory389/continuity-review/source-action-supplement-v3.json',
 'parents':'campaign-code/theory395/continuity-review/parent-substantive-passes-v4.json',
 'selected':'campaign-code/theory395/root/selected-records-input-v2.json',
 'protocol':'research-continuity-protocol.md',
 'routing':'campaign-code/theory395/root/reviewed-routing-input-v1.json',
 'discoveries':'campaign-code/theory395/continuity-review/new-discovery-handoff-v3.json',
 'source_addenda':'campaign-code/theory395/continuity-review/source-action-addenda-v3.json',
 'capture':'campaign-code/theory395-398/engineering/staging-v1/theory396/campaign-code/theory396/prep/predecessor-capture-v1.json',
 'capture_manifest':'campaign-code/theory395-398/engineering/captures-v1/theory396/capture-manifest-v1.json',
 'contexts':'campaign-code/theory386/continuity-prep/generated/all-context-occurrences-v1.json',
}
cache={}; pins={}; checks=[]
def raw(path): return (ROOT/path).read_bytes()
def load(path):
 if path not in cache:
  b=raw(path);cache[path]=json.loads(gzip.decompress(b) if path.endswith('.gz') else b)
 return cache[path]
def pin(path):
 if path not in pins:
  b=raw(path);pins[path]={'path':path,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
 return pins[path]
def check(condition, label):
 assert condition,label
 checks.append(label)
def checked_pin(p):
 a=pin(p['path']);check(a['bytes']==p['bytes'] and a['sha256']==p['sha256'],'pin:'+p['path']);return a

def check_all_refs(obj):
 if isinstance(obj,dict):
  if 'manifest' in obj and 'json_pointer' in obj: resolve(obj)
  elif set(['path','bytes','sha256'])<=set(obj): checked_pin(obj)
  for value in obj.values(): check_all_refs(value)
 elif isinstance(obj,list):
  for value in obj: check_all_refs(value)

def resolve(ref):
 checked_pin(ref['manifest']);obj=load(ref['manifest']['path'])
 for part in ref['json_pointer'].split('/')[1:]:
  part=part.replace('~1','/').replace('~0','~');obj=obj[int(part)] if isinstance(obj,list) else obj[part]
 if ref.get('canonical_sha256'):
  b=json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
  check(hashlib.sha256(b).hexdigest()==ref['canonical_sha256'],'canonical:'+ref['json_pointer'])
 return obj

def pointer(name,path): return {'input':name,'manifest':pin(PATHS[name]),'json_pointer':path,'full_record_preserved':True}
def intervals(values):
 vals=sorted(set(values));out=[]
 for n in vals:
  if out and n==out[-1][1]+1:out[-1][1]=n
  else:out.append([n,n])
 return out

def write(name,obj):
 check_all_refs(obj)
 (OUT/name).write_text(json.dumps(obj,indent=2,ensure_ascii=False,sort_keys=True)+'\n')

D={k:load(p) for k,p in PATHS.items() if k!='protocol'}
scope,portfolio,cov,op,life,res,sources,parents=[D[k]for k in ['scope','portfolio','coverage','operative','lifecycle','residuals','sources','parents']]
for p in PATHS.values():pin(p)
for p in scope['complete_current_inputs'].values():checked_pin(p)
for p in D['input_versions']['inputs'].values():checked_pin(p)
checked_pin(scope['operative_binding_view'])
check(len(portfolio['tests'])==74,'74 actual current tests')
check(len(sources['source_actions'])==46 and len(sources['additional_source_followups'])==20,'46 literal sources plus20 supplements')
check(len(cov['rows'])==2290 and len(op['operative_pairs'])==2290,'2290 operative bindings')
check(len(life['completed_bindings'])==94 and len(op['completed_local_pairs'])==94,'94 completed inputs')
check(len(scope['questions'])==63 and len(parents['parents'])==63,'63 inherited parent questions')
check(life['all_broad_original_parents_pending'] is True and all(x['status']=='pending' for x in life['parent_lifecycle']),'all63 parent obligations pending')
check(cov['new_whole_binding_closures']==0 and all(not r['facet_closed'] and not r['broader_parent_closed'] for r in cov['rows']),'no whole active binding or parent closures')
check(len({r['facet_id']for r in cov['rows']})==556,'556 distinct active facets')
check(set(map(tuple,op['operative_pairs'])).isdisjoint(map(tuple,op['completed_local_pairs'])),'active/completed exact pair disjointness')
check(set(map(tuple,op['all_historical_pairs']))==set(map(tuple,op['operative_pairs']))|set(map(tuple,op['completed_local_pairs'])),'2384 historical pairs exactly conserved')
check({(x['commitment_id'],x['facet_id'])for x in life['completed_bindings']}==set(map(tuple,op['completed_local_pairs'])),'completed lifecycle exact pair equality')
check({(x['commitment_id'],x['facet_id'])for x in cov['rows']}==set(map(tuple,op['operative_pairs'])),'coverage exact operative pair equality')
for i,r in enumerate(cov['rows']):check(r['binding_index']==i,'row index:'+str(i))

BASELINE='70ebc7bde2de8a7aacf0ea66dffbcc302c32c838'
check(D['capture']['repository_commit']==D['capture_manifest']['repository_commit']==BASELINE,'captured actual395 baseline')
for key in ['complete_predecessor_scope','actual_predecessor_closure','actual_predecessor_final_verification','predecessor_pointer','current_manual','current_search']:
 checked_pin(D['capture'][key])
check(D['capture']['counts']['mandatory_tests']==74 and D['capture']['counts']['additional_source_followups']==20,'captured current counts')
check(cov['historical_contexts']==5307 and cov['active_contexts']==5213 and cov['completed_input_contexts']==94,'5307 context conservation')
active_context_indices={n for r in cov['rows'] for n in r['all_context_indices']}
check(len(active_context_indices)==5213,'5213 exact active context indices')
context_rows=D['contexts']['contexts']
check(len(context_rows)==5307,'5307 exact pinned context occurrences')
for row in cov['rows']:
 for index in row['all_context_indices']:
  context=context_rows[index]
  check((context['commitment_id'],context['facet_id'])==(row['commitment_id'],row['facet_id']),'exact context binding:'+str(index))
completed_context_indices=set(range(5307))-active_context_indices
check(len(completed_context_indices)==94,'94 exact completed context occurrences')
check({(context_rows[i]['commitment_id'],context_rows[i]['facet_id'])for i in completed_context_indices}==set(map(tuple,op['completed_local_pairs'])),'completed context exact pair equality')

historical=D['routing'];lanes={};test_owner={};literal_owner={};supp_owner={}
for lane in ['analytic','geometry','integral-history','root-cantor']:
 a=historical['lanes'][lane]
 tests=list(a['test_ordinals'])
 if lane=='root-cantor':tests.append(74)
 for n in tests:check(n not in test_owner,'disjoint test '+str(n));test_owner[n]=lane
 for n in a['literal_source_action_ordinals']:check(n not in literal_owner,'disjoint source '+str(n));literal_owner[n]=lane
 for n in a['supplemental_source_ids']:check(n not in supp_owner,'disjoint supplement '+n);supp_owner[n]=lane
 indices=[r['binding_index'] for r in cov['rows'] if r['lane']==lane]
 current_pairs=[[r['commitment_id'],r['facet_id']] for r in cov['rows'] if r['lane']==lane]
 check(a['binding_pairs']==current_pairs,'exact inherited binding ownership:'+lane)
 assignment=f'campaign-code/theory395/root/assignment-{lane}-v1.json'
 lanes[lane]={'test_ordinals':tests,'binding_row_intervals_inclusive':intervals(indices),'binding_count':len(indices),
              'literal_source_action_ordinals':list(a['literal_source_action_ordinals']),'supplemental_source_ids':list(a['supplemental_source_ids']),
              'prior_assignment':pin(assignment),'historical_ownership_ref':pointer('routing',f'/lanes/{lane}')}
for source_id,lane in [('oai290-modular-spectral-localization','root-cantor'),('artebani-sarti-2008-order3-fixed-lattice','geometry')]:
 supp_owner[source_id]=lane;lanes[lane]['supplemental_source_ids'].append(source_id)
check(set(test_owner)==set(range(1,75)),'complete disjoint74 test routing')
check(set(literal_owner)==set(range(46)),'complete disjoint46 source routing')
check(set(supp_owner)=={x['id']for x in sources['additional_source_followups']},'complete disjoint20 supplemental routing')
check(sum(x['binding_count']for x in lanes.values())==2290,'complete disjoint2290 binding routing')
check(len({pair for lane in historical['lanes'].values() for pair in map(tuple,lane['binding_pairs'])})==2290,'no duplicate inherited binding ownership')
check(all(test_owner[n]==lane for lane,a in historical['lanes'].items() for n in a['test_ordinals']),'all73 inherited test owners unchanged')
check(sources['source_actions']==load(historical['literal_and_supplemental_sources']['path'])['source_actions'],'46 literal source identities unchanged')
check(sources['additional_source_followups'][:18]==load(historical['literal_and_supplemental_sources']['path'])['additional_source_followups'],'18 inherited supplement identities unchanged')

source_rows=[];source_ids={}
for i,x in enumerate(sources['source_actions']):
 check(x['source_action_ordinal']==i,'source ordinal '+str(i))
 original=D['literal_sources']['source_actions'][i]['literal_action'];ms=[]
 for ref in original.get('selected_candidate_refs',[]):
  match=resolve(ref)
  ms.append({'paper_id':match.get('paper_id'),'mechanism_id':match.get('mechanism_id',match.get('id')),'original_match_ref':ref})
 source_ids[i]=sorted({m['paper_id']for m in ms if m['paper_id']})
 review=D['source_review']['source_actions'][i].get('current_review',{})
 txt=json.dumps(review)
 currentids=sorted(set(re.findall(r'(?:arxiv/|arxiv\.org/(?:abs|pdf)/)(\d{4}\.\d{4,5}(?:v\d+)?)',txt)))
 currenttitles=sorted(set(re.findall(r'preprints/([^/]+)/',txt)))
 ns=sorted(set(x['candidate_successor_test_ordinals']) | {t['ordinal'] for t in portfolio['tests'] if i in t['source_action_ordinals']})
 source_rows.append({'source_action_ordinal':i,'primary_owner':literal_owner[i],'registered_parent':x['registered_commitment_id'],
   'inherited_paper_ids':source_ids[i],'inherited_mechanisms':ms,'subsequent_pinned_review_arxiv_ids':currentids,
   'subsequent_pinned_review_openai_preprint_names':currenttitles,'current_followup_ref':pointer('sources',f'/source_actions/{i}'),
   'current_test_ordinals':ns,'literal_registered_test_ordinals':x['candidate_successor_test_ordinals'],'current_source_addendum_ref':pointer('source_addenda',f'/rows/{i}'),'consumer_lanes':sorted({test_owner[n]for n in ns}),
   'literal_question_remains_pending':True,'original_next_action_is_historical_literal':True,
   'next_action_reading_rule':'Use each current test and required input below; a saved literal source action can name an already completed prerequisite. Preserve its original predicate instead of replaying the completed calculation.',
   'original_source_version_not_merged_with_subsequent_sources':True})

supp_rows=[]
for i,x in enumerate(sources['additional_source_followups']):
 ns=sorted(set(x['candidate_successor_test_ordinals']) | {t['ordinal'] for t in portfolio['tests'] if x['id'] in t.get('new_source_co_consumers',[])})
 if x['id']=='oai290-modular-spectral-localization':ns=sorted(set(ns)|{74})
 supp_rows.append({'id':x['id'],'primary_owner':supp_owner[x['id']],
  'source_mechanism':x.get('source_mechanism'),'current_test_ordinals':ns,
  'consumer_lanes':sorted({test_owner[n]for n in ns}), 'literal_registered_test_ordinals':x['candidate_successor_test_ordinals'], 'co_consumer_lanes':sorted({test_owner[n]for n in ns}-{supp_owner[x['id']]}), 'next_application':x['next_source_application'],
  'cheapest_falsifier':x.get('cheapest_falsifier',x.get('original_literal_falsifier')),
  'full_record_ref':pointer('sources',f'/additional_source_followups/{i}'),'status':'pending-not-executed-by-inventory'})

test_rows=[]
for i,t in enumerate(portfolio['tests']):
 n=i+1;check(t['ordinal']==n,'test ordinal '+str(n));r=res['rows'][i]
 check(r['record_id'] in t['consumes_record_ids'],'test consumes corresponding395 result '+str(n))
 links={}
 for key in ['existing_bindings','cross_line_guard_bindings']:
  bs=[]
  for b in r[key]:
   row=cov['rows'][b['binding_index']]
   check((row['commitment_id'],row['facet_id'])==(b['commitment_id'],b['facet_id']),'binding link:'+str(n)+':'+str(b['binding_index']))
   bs.append(b['binding_index'])
  links[key+'_intervals_inclusive']=intervals(bs);links[key+'_count']=len(bs)
 sa=t['source_action_ordinals'];sx=[x['id']for x in supp_rows if n in x['current_test_ordinals']]
 test_rows.append({'ordinal':n,'id':t['id'],'primary_owner':test_owner[n],
  'actual_receiver':t['actual_receiver'],'required_producer':t['missing_registered_producer'],
  'mathematical_next_test':t['next_exact_test'],'bounded_success':t['bounded_success'],
  'cheapest_falsifier':t['cheapest_falsifier'],'current_guards':t['current_qualified_guards'],
  'literal_source_action_ordinals':sa,'inherited_paper_ids':sorted({y for x in sa for y in source_ids[x]}),
  'supplemental_source_ids':sx,
  'source_crosslinks':[{'source_action_ordinal':x,'primary_owner':literal_owner[x]}for x in sa if literal_owner[x]!=test_owner[n]],
  'supplement_crosslinks':[{'id':x,'primary_owner':supp_owner[x]}for x in sx if supp_owner[x]!=test_owner[n]],
  'active_binding_links':links,'full_test_ref':pointer('portfolio',f'/tests/{i}'),
  'full_binding_links_ref':pointer('residuals',f'/rows/{i}'),'full_new395_result_ref':pointer('selected',f'/records/{i}'),
  'current_exact_residuals':t['current_exact_residuals'],'additional_discovery_questions':t.get('additional_discovery_questions',[]),'cross_test_consumers':t.get('cross_test_consumers',[]),'inventory_is_substantive_attempt':False,'whole_binding_coverage_from_test':False})

registered={k for t in portfolio['tests'] for k in t['missing_registered_producer']['registered_commitment_ids']}
parent_rows=[];unrepresented=[]
for i,q in enumerate(scope['questions']):
 p=next(x for x in parents['parents'] if x['commitment_id']==q['commitment_id']);pi=parents['parents'].index(p)
 full=resolve(q['full_question_ref'])
 check(full['commitment_id']==q['commitment_id'],'full original question identity:'+q['commitment_id'])
 # Repository compact-question hashes canonically include one terminal LF.
 b=json.dumps(full,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()+b'\n'
 check(hashlib.sha256(b).hexdigest()==q['full_question_canonical_sha256'],'full original question hash:'+q['commitment_id'])
 indices=p['all_binding_indices'];owner={cov['rows'][j]['lane']for j in indices};check(len(owner)==1,'unique parent owner:'+q['commitment_id'])
 row={'commitment_id':q['commitment_id'],'primary_owner':next(iter(owner)),
      'original_question':q['question'],'original_completion_test':q['completion_test'],
      'full_original_question_ref':q['full_question_ref'],'full_question_canonical_sha256':q['full_question_canonical_sha256'],
      'binding_row_intervals_inclusive':intervals(indices),'binding_count':len(indices),
      'watched_current_test_ordinals':p['reviewed_changed_candidate_ordinals'],
      'qualified395_parent_argument_ref':pointer('parents',f'/parents/{pi}'),
      'directly_registered_by_74_tests':q['commitment_id']in registered,
      'current_pass_required':True,'required_substantive_pass':'Investigate the full original question and each exact pending binding on changed395 producers; perform a new construction, source-mechanism attempt or prospective probe, or identify the exact missing input under its registered producer. Routing and prior395 passes do not count.','changed_producer_guards_ref':pointer('parents',f'/parents/{pi}/final_receiver_qualifications'),'inventory_is_substantive_attempt':False,'status':'pending'}
 parent_rows.append(row)
 if q['commitment_id']not in registered:
  unrepresented.append(dict(row,precise_current_input_and_missing_comparison=p['receiver_local_argument']))
check(len(unrepresented)==7,'seven parents outside direct74 registration explicitly routed')
check(sum(x['binding_count']for x in parent_rows)==2290,'all63 parent binding rows retained')

for ai,ref in enumerate(scope.get('question_addenda',[])):
 checked_pin(ref);addon=load(ref['path'])
 check(addon['root_adjudicated'] is True and addon['automatic_promotions']==0,'question addendum authority:'+str(ai))
 check(addon['prior_addenda']==scope['question_addenda'][:ai],'question addendum ancestry:'+str(ai))
 check(len(addon['rows'])==63,'question addendum all63:'+str(ai))
 check([r['commitment_id']for r in addon['rows']]==[q['commitment_id']for q in scope['questions']],'question addendum original identities:'+str(ai))

inputs={k:pin(p)for k,p in PATHS.items()}
discovery_owners={
 'actual-interleaved-AF-checker-and-original-core':'root-cantor',
 'rees-haar-extension-full-nearby-cycles':'geometry',
 'original-secondary-period-relative-carrier':'integral-history',
 'ordered-AF-shifted-geometric-Mellin-service':'root-cantor',
}
discovery_rows=[]
for i,q in enumerate(D['discoveries']['questions']):
 consumers=[t['ordinal'] for t in portfolio['tests'] if any(a['id']==q['id'] for a in t.get('additional_discovery_questions',[]))]
 check(bool(consumers),'new discovery has explicit consumers:'+q['id'])
 owner=discovery_owners[q['id']]
 discovery_rows.append({'id':q['id'],'primary_owner':owner,'consumer_test_ordinals':consumers,
  'consumer_lanes':sorted({test_owner[n]for n in consumers}),'co_consumer_lanes':sorted({test_owner[n]for n in consumers}-{owner}),
  'registered_parents':q['parents'],'actual_producer':q['actual_producer'],'next_exact_test':q['next_exact_test'],
  'remaining':q['remaining'],'full_record_ref':pointer('discoveries',f'/questions/{i}'),
  'consumer_rule':'Preserve the original test-specific guards; each consumer must compare the actual changed producer with its own receiver. A shared discovery is not an independent experiment per association.',
  'ownership_change_is_research':False,'root_adjudicated':False,'automatic_promotions':0})
write('discovery-consumers-v1.json',{'schema':'Theory396AdvisoryDiscoveryConsumerRouting-v1','inputs':inputs,
 'root_adjudicated':False,'root_adoption_required':True,'automatic_promotions':0,'discoveries':discovery_rows,
 'changes_to_existing73_test_or2290_binding_ownership':0,'mathematical_or_paper_execution_credit':0})
write('routing-inventory-v1.json',{'schema':'Theory396AdvisoryOpeningRoutingInventory-v1','authority':'advisory-only',
 'root_adjudicated':False,'root_adoption_required':True,'automatic_promotions':0,'inputs':inputs,'lanes':lanes,
 'binding_index_semantics':'Zero-based rows of pinned coverage; intervals inclusive. Each row retains exact parent/facet identity, literal guards, all historical contexts, original completion predicate and current qualified residual. Test-to-binding links are association only.',
 'tests':test_rows,'parents':parent_rows,'parents_not_directly_registered_by_tests':unrepresented,
 'current_counts':portfolio['counts'], 'stale_historical_scope_counts':scope['counts'],
 'count_correction':'Current successor has74 tests and20 supplements. Frozen scope top-level73/18 are inherited opening395 metadata; use complete_current_inputs and do not edit historical scope.',
 'research_completed_by_inventory':False,'new_source_reading_performed':False,'mirror_content_read':False,
 'original_scope_and_evidence_mutated':False,'all_current_questions_remain_pending':True,'discovery_consumer_routing':pin(str((OUT/'discovery-consumers-v1.json').relative_to(ROOT)))})
write('source-obligations-v1.json',{'schema':'Theory396AdvisorySourceObligations-v1','authority':'advisory-only','root_adjudicated':False,'automatic_promotions':0,'inputs':inputs,
 'literal_source_actions':source_rows,'additional_sources':supp_rows,'source_proximity_is_not_application':True,
 'inherited_source_ids_from_pinned_search_metadata':True,'new_paper_reads':0,'implementation_effort_credited':0,
 'source13_primary_owner':'integral-history','source23_primary_owner':'integral-history',
 'source23_root_consumers':'Root trajectory-policy/discovery evaluation co-consumes source23 under the actual395 policy-view comparison and runtime receipt; use current backend, equal checker budgets, grouped families and strict holdouts without duplicated effort credit.',
 'source13_consumers':'Analytic original Ainf section/domain; geometry/root coefficient and metric comparisons. The nonidentity analytic chain-map consumer and integral-history source owner remain separately pinned; original full Roos-to-c0 map remains missing.'})
write('routing-advisory-v1.json',{'schema':'Theory396OpeningRoutingAdvisory-v1','campaign':396,
 'root_adjudicated':False,'root_adoption_required':True,'automatic_promotions':0,'baseline_commit':BASELINE,
 'historical_ownership':inputs['routing'],'complete_scope':inputs['scope'],'selected_records':inputs['selected'],'local_debt_lifecycle':inputs['lifecycle'],
 'portfolio':inputs['portfolio'],'literal_and_supplemental_sources':inputs['sources'],
 'current_coverage':inputs['coverage'],'current_root_roles':inputs['input_versions'],
 'expected_counts':{'tests':74,'literal_sources':46,'supplemental_sources':20,'bindings':2290},
 'lanes':{lane:dict(v,binding_pairs=[[r['commitment_id'],r['facet_id']]for r in cov['rows']if r['lane']==lane])for lane,v in lanes.items()},
 'reason':'Preserve exact inherited73 test,2290 binding and46 literal-source ownership; add actual labelled interleaved AF test74 and OAI290 supplement to root-cantor, Artebani-Sarti supplement to geometry. Current74 receiver guards and395 producer qualifications govern. Explicit source13/source23 and source-AF consumers retain one primary owner without duplicate credit. All63 original parent questions remain mandatory; seven lack direct test registration, while new74 now registers t356-source-filtration. This inventory earns no mathematical or paper-to-execution credit.',
 'inventory_is_substantive_research':False})
write('validation-v1.json',{'schema':'Theory396OpeningInventoryValidation-v1','status':'PASS-ADVISORY',
 'checks':len(checks),'pin_checks':sum(x.startswith('pin:')for x in checks),'canonical_metadata_checks':sum(x.startswith('canonical:')for x in checks),
 'full_original_questions_resolved_and_hash_checked':63,'tests':74,'literal_sources':46,'supplements':20,'active_bindings':2290,
 'facets':556,'exact_completed_inputs':94,'historical_pairs':2384,
 'all_source_original_search_matches_resolved':True,'all_test_binding_links_resolved':True,
 'lane_counts':{k:{'tests':len(v['test_ordinals']),'bindings':v['binding_count'],'literal_sources':len(v['literal_source_action_ordinals']),'supplemental_sources':len(v['supplemental_source_ids'])}for k,v in lanes.items()},
 'verified_document_pins':list(pins.values()),'not_mathematical_research_completion':True,'root_adjudicated':False,'automatic_promotions':0,'historical_contexts':5307,'parents_without_direct_tests':7,'old73_owners_preserved':True,'checks_are_engineering_inventory_only':True,'all_output_full_record_references_resolved':True,'all5307_context_occurrences_matched_to_exact_pairs':True})
print(json.dumps({'status':'PASS-ADVISORY','tests':74,'parents':63,'bindings':2290,'checks':len(checks),'files':[p.name for p in OUT.glob('*.json')]}))
