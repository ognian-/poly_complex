"""Exact-reference continuity assembly; root alone supplies pertinent current passes.
No canonical files, atlas records, scope pointers or ledger events are installed.
"""
from common_v1 import *
from materialize_successor_v1 import materialize_tests
import argparse,importlib.util

def assemble(path,version):
 s=Store();inp=s.read(path);scope=s.checked(inp['opening_scope']);baseline=s.checked(inp['inherited_inventory']);selection=s.checked(inp['root_selection'])
 need(selection.get('root_adjudicated')is True and selection.get('automatic_promotions')==0,'Explicit root selection required')
 need(inp['opening_scope']==baseline['opening_scope'],'Inherited baseline mismatch')
 for k in ['root_qualification','mathematical_adjudication','paper_facet_adjudication','source_followup_decisions','current_completed_scoped_operands','intersection_orientation_correction','observer_normalization_correction']:
  s.observe(inp[k])
 orientation=s.checked(inp['intersection_orientation_correction']);observer=s.checked(inp['observer_normalization_correction'])
 need(orientation and observer,'Pinned mathematical corrections required')
 for k in ['mathematical_adjudication','source_followup_decisions']:
  decision=s.checked(inp[k]);need(decision.get('root_adjudicated')is True and decision.get('automatic_promotions')==0,'Unadmitted '+k)
 oldcompleted=s.checked(scope['completed_scoped_operand_metadata'])['rows'];completed=s.checked(inp['current_completed_scoped_operands'])['rows'];need(completed[:len(oldcompleted)]==oldcompleted,'Completed operands rewritten')
 records=selection['records'];need(len({r['id']for r in records})==len(records),'Duplicate selected record')
 need(all(r.get('root_adjudicated')is True and r.get('full_parent_closed')is False and r.get('automatic_promotions')==0 for r in records),'Every selected record needs explicit bounded root admission')
 oldtests=materialize_tests(s.checked(scope['current_execution_test_portfolio']),s)
 passes={};allviews=defaultdict(list)
 for role,pin_ in inp['per_test_passes'].items():
  packet=s.checked(pin_);rows=packet.get('tests',packet.get('rows'));need(type(rows)is list,'No pertest rows')
  for i,r in enumerate(rows):
   n=r['ordinal'];need(n in range(1,90),'Unknown test ordinal');allviews[n].append(dict(role=role,actual_pass=ref(pin_,'/'+('tests'if 'tests'in packet else'rows')+'/'+str(i))))
 # The root explicitly chooses among shared views; there is no last-writer ownership.
 chosen=s.checked(inp['root_test_adjudication']);need(chosen.get('root_adjudicated')is True and chosen.get('automatic_promotions')==0,'Root test choices required')
 for r in chosen['tests']:
  n=r['ordinal'];need(n not in passes and r['actual_pass']in [v['actual_pass']for v in allviews[n]],'Unknown/duplicate primary test pass');passes[n]=r
 need(set(passes)==set(range(1,90)),'Every89 test needs a root chosen substantive pass')
 bytest=defaultdict(list)
 for i,r in enumerate(records):
  ns=r.get('consumed_test_ordinals',r.get('consumer_test_ordinals',[]));need(ns and set(ns)<=set(range(1,90)),'Explicit producer consumer tests required')
  for n in ns:bytest[n].append(ref(inp['root_selection'],'/records/'+str(i)))
 prefix=OWN+f'assembled-v{version}/';outputs={}
 def out(name,obj,gz=False):
  obj.update(root_adjudicated=False,root_adoption_required=True,automatic_promotions=0);p=write_owned(prefix+name+'.json'+('.gz'if gz else''),obj);outputs[name]=p;return p
 def qualification(ns):return dict(current_receiver_qualification=inp['root_qualification'],current_root_selected=inp['root_selection'],intersection_orientation_correction=inp['intersection_orientation_correction'],observer_normalization_correction=inp['observer_normalization_correction'],original_receiver_not_inferred_from_current=True,current_qualified_producers=[p for n in ns for p in bytest[n]])
 tests=[]
 for n in range(1,90):
  r=passes[n];need(all(r.get(k)for k in ['actual_receiver','current_statement','remaining_operand','next_exact_test']),'Root test choice lacks exact current fields')
  tests.append(dict(r,all_actual_current_views=allviews[n],current_operative_qualification=qualification([n]),full_parent_closed=False,independent_execution_credit=0))
 tp=out('current-test-handoff',dict(schema='Theory434CurrentTestHandoff-v1',tests=tests))
 # Root consumer review must bind EACH inherited key to actual current evidence.
 maps={};rowsbykind={}
 for kind,mp in baseline['consumer_maps'].items():
  inherited=s.checked(mp)['rows'];reviewpin=inp['consumer_adjudications'][kind];review=s.checked(reviewpin)
  need(review.get('root_adjudicated')is True and review.get('automatic_promotions')==0,'Unadmitted consumer review: '+kind)
  rr=review['rows'];need(len(rr)==len(inherited),'Incomplete consumer review: '+kind);current=[]
  for i,(old,r)in enumerate(zip(inherited,rr)):
   need(r['inherited_consumer']==ref(mp,'/rows/'+str(i)),'Consumer reordered or replaced')
   need(r.get('receiver_local_assessment')and r.get('evidence'),'Nominal consumer pass rejected')
   for evidence in r['evidence']:s.observe(evidence)
   preserved=s.resolve(old['exact_inherited_row'])if 'exact_inherited_row'in old else dict(discovery_id=old['discovery_id'],consumer_test_ordinal=old['test_ordinals'][0],full_inherited_consumer=old['exact_inherited_question'])
   preserved.update(old);preserved.update(current_receiver_review=ref(reviewpin,'/rows/'+str(i)),current_test_handoffs=[ref(tp,'/tests/'+str(n-1))for n in old['test_ordinals']],current_operative_qualification=qualification(old['test_ordinals']),full_parent_closed=False,successor_pending=True,independent_execution_credit=0)
   current.append(preserved)
  if kind=='source':
   for r in review.get('new_consumers',[]):
    need(r.get('source_id') is not None and r.get('source_kind')in ['literal','supplemental']and r.get('consumer_test_ordinal')in range(1,90),'New source consumer needs explicit identity and receiver')
    need(r.get('receiver_local_assessment')and r.get('evidence'),'Nominal new source consumer rejected')
    for evidence in r['evidence']:s.observe(evidence)
    n=r['consumer_test_ordinal'];current.append(dict(r,current_operative_qualification=qualification([n]),full_parent_closed=False,independent_execution_credit=0))
  rowsbykind[kind]=current
  if kind!='literal':maps[kind]=out({'source':'source-consumer-probes','discovery':'inherited-discovery-consumer-results','discussion':'discussion-consumer-results'}[kind],dict(schema='Theory434CurrentConsumerProjection-v1',rows=current),kind=='discovery')
 cov=out('complete-receiver-coverage',dict(schema='Theory434CompleteReceiverCoverage-v1',rows=rowsbykind['literal'],all_original_predicates_preserved=True,new_whole_binding_closures=0),True)
 bp=out('complete-binding-supplement',dict(schema='Theory434CompleteBindingSupplement-v1',rows=rowsbykind['literal'],pending_bindings=2272,pending_facets=557,parents=63,full_original_completion_predicates_retained=True),True)
 # Preserve complete original routing row semantics, adding current qualification only.
 inputs=scope['complete_current_inputs'];routing=s.checked(inputs['complete_receiver_routing'])['rows']
 out('literal-routing-repair',dict(schema='Theory434LiteralRouting-v1',rows=[dict(r,inherited_full_routing=ref(inputs['complete_receiver_routing'],'/rows/'+str(i)),current_operative_qualification=qualification(r['current_changed_producer_test_ordinals']))for i,r in enumerate(routing)]),True)
 out('literal-variant-adjudications',s.checked(inputs['complete_literal_variants']))
 follow=s.checked(inp['source_followup_decisions']);need(follow.get('complete_discovery_handoff')and follow.get('complete_source_followups'),'Root complete handoffs required')
 discovery=s.checked(follow['complete_discovery_handoff']);old=s.checked(inputs['new_discovery_handoff'])['questions'];new=discovery['questions'];need([q['id']for q in new[:len(old)]]==[q['id']for q in old],'Inherited question identity/order changed')
 for i,(q,r)in enumerate(zip(old,new)):
  need(q['tests']==r['tests'],'Inherited discovery consumers dropped')
  predecessor=ref(inputs['new_discovery_handoff'],'/questions/'+str(i))
  need(r==q or any(r.get(k)==predecessor for k in ['historical_discovery','exact_inherited_question','prior_discovery_state']),'Full inherited question/predicate must survive by exact reference')
  need(r.get('question_closed',False)==q.get('question_closed',False),'Scoped lifecycle changes require a separately reviewed successor schema; this assembler preserves current completed questions')
 dh=out('complete-discovery-handoff',dict(discovery,inherited_consumer_passes=maps['discovery'],exact_inherited_handoff=inputs['new_discovery_handoff']))
 sources=s.checked(follow['complete_source_followups']);oldsrc=s.checked(inputs['source_followups'])
 for key in ['source_actions','additional_source_followups']:
  need(sources[key][:len(oldsrc[key])]==oldsrc[key],'Full source questions/hypotheses must retain their inherited prefix: '+key)
 sf=out('source-followups',dict(sources,exact_inherited_sources=inputs['source_followups'],current_source_consumer_probes=maps['source'],current_paper_facet_assessments=inp['paper_facet_adjudication'],current_pending_paper_handoff=inp['paper_pending_handoff'],current_source_followup_adjudication=inp['source_followup_decisions']))
 occurrences=[]
 for n,t in enumerate(tests,1):
  overrides={k:t[k]for k in ['actual_receiver','current_statement','remaining_operand','next_exact_test']};overrides.update(current_exact_test_pass=t['actual_pass'],current_operative_qualification=t['current_operative_qualification'],completed_scoped_operands=inp['current_completed_scoped_operands'],complete_binding_handoff=bp,current_source_consumer_probes=maps['source'],current_discovery_handoff=dh,full_original_test_and_completion_preserved=True)
  overrides['current_complete_question_consumers']=[dict(id=q['id'],exact_current_question=ref(dh,'/questions/'+str(i)),question_closed=q.get('question_closed',False))for i,q in enumerate(new)if n in q['tests']]
  oldids={q['id']for q in old};added=[dict(id=q['id'],next_exact_test=ref(dh,'/questions/'+str(i)))for i,q in enumerate(new)if q['id']not in oldids and n in q['tests']]
  overrides['additional_discovery_questions']=[*copy.deepcopy(oldtests[n-1].get('additional_discovery_questions',[])),*added]
  occurrences.append(dict(ordinal=n,exact_inherited_test=ref(scope['current_execution_test_portfolio'],'/test_occurrences/'+str(n-1)),overrides=overrides))
 portfolio=out('successor-test-portfolio',dict(schema='Theory434ReferencedSuccessorPortfolio-v1',test_occurrences=occurrences,test_count=89,complete_original_context_inventory=scope['current_context_projection']['original_complete_context_inventory'],completed_scoped_operands=inp['current_completed_scoped_operands'],all_seven_inherited_addenda=scope['mandatory_successor_addenda'],current_sources=sf,current_discoveries=dh))
 need(len(materialize_tests(s.checked(portfolio),s))==89,'Materializer lost tests')
 paper=s.checked(inp['paper_facet_adjudication']);handoff=s.checked(inp['paper_pending_handoff']);inventory=s.checked(scope['wave46_registration']['inventory'])
 spec=importlib.util.spec_from_file_location('paper_gate',ROOT/'campaign-code/theory434/opening-continuity/check_paper_coverage_v1.py');gate=importlib.util.module_from_spec(spec);spec.loader.exec_module(gate);paperresult=gate.check(inventory,paper,handoff)
 out('paper-facet-gate',paperresult)
 source_ids={('literal',r['source_action_ordinal'])for r in sources['source_actions']}|{('supplemental',r['id'])for r in sources['additional_source_followups']}
 source_keys={(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])for r in rowsbykind['source']};need(len(source_keys)==len(rowsbykind['source']),'Duplicate source consumer')
 need(all((k[0],k[1])in source_ids for k in source_keys),'Unknown source consumer identity')
 counts=dict(scope['counts'],current_records=len(records),current_discoveries=len(new),current_discovery_consumer_pairs=sum(len(q['tests'])for q in new),discovery_groups=len(new),discovery_consumer_pairs=sum(len(q['tests'])for q in new),current_source_consumer_pairs=len(source_keys),source_consumer_pairs=len(source_keys),current_source_identities=len(source_ids),source_identities=len(source_ids),supplemental_sources=len(sources['additional_source_followups']))
 counts.update(historical_question_total=len(new),completed_scoped_questions=sum(q.get('question_closed',False)for q in new),active_pending_questions=sum(not q.get('question_closed',False)for q in new),completed_question_consumers=sum(len(q['tests'])for q in new if q.get('question_closed',False)),active_pending_question_consumers=sum(len(q['tests'])for q in new if not q.get('question_closed',False)))
 if inp.get('current_reviewed_record_qualifications'):counts['qualifications']=len(s.checked(inp['current_reviewed_record_qualifications'])['qualifications'])
 elif 'qualifications'in s.checked(inp['root_qualification']):counts['qualifications']=len(s.checked(inp['root_qualification'])['qualifications'])
 report=dict(schema='Theory434ContinuityAssembly-v1',status='COMPLETE-ADVISORY-ROOT-ADMISSION-REQUIRED',blockers=[],input_manifest=pin(path),implementation=pin(OWN+'assemble_continuity_v1.py'),dependencies=[pin(OWN+'common_v1.py'),pin(OWN+'materialize_successor_v1.py'),pin('campaign-code/theory434/opening-continuity/check_paper_coverage_v1.py')],opening_scope=inp['opening_scope'],outputs=outputs,counts=counts,structural_coverage_only=True,substantive_root_receiver_review_required=True,all_seven_addenda_retained=True,legacy_ledger_not_written=True,automatic_promotions=0)
 s.finish();return write_owned(prefix+'assembly-report.json',report)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--inputs',required=True);p.add_argument('--version',required=True,type=int);a=p.parse_args();print(json.dumps(assemble(a.inputs,a.version),indent=2))
