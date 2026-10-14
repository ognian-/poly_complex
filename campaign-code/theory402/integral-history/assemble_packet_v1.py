"""Freeze advisory results and complete literal/source/discovery handoff, without promotion."""
from pathlib import Path
import json,gzip,hashlib,sys,re
D=Path(__file__).parent;sys.path.insert(0,str(D))
from record_specs_v1 import SPECS,FAMILY
from source_specs_v1 import SOURCE
cache={}
def read(p):
 p=str(p)
 if p not in cache:cache[p]=json.loads(gzip.decompress(Path(p).read_bytes())if p.endswith('.gz')else Path(p).read_text())
 return cache[p]
def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def resolve(r):
 m=r['manifest'];p=m['path'];assert pin(p)['sha256']==m['sha256'],p
 x=read(p)
 for k in r.get('json_pointer','').split('/')[1:]:
  k=k.replace('~1','/').replace('~0','~');x=x[int(k)]if isinstance(x,list)else x[k]
 return x
def write(name,x):
 data=(json.dumps(x,indent=None if name.endswith('.gz')else 2,sort_keys=True)+'\n').encode()
 (D/name).write_bytes(gzip.compress(data,mtime=0)if name.endswith('.gz')else data)
O=Path('campaign-code/theory402/continuity-opening');owner=read(O/'owner-integral-history-v1.json');assignment=read('campaign-code/theory402/root/assignment-integral-history-v1.json')
assert set(SPECS)==set(owner['test_ordinals'])
records=[]
for t in assignment['tests']:
 n=t['ordinal'];s=SPECS[n]
 record={'id':f't402-integral-history-{n:02d}','ordinal':n,'status':'advisory-qualified-changed-construction','statement':s['statement'],'receiver':s['receiver'],'evidence':[pin(D/f)for f in s['evidence']],'proof':pin(D/'derivations-v1.md'),'remaining_operand':s['remaining_operand'],'next_exact_test':s['next_exact_test'],'frozen_original_next_test':t['next_exact_test'],'inherited_completed_predicates_are_inputs':True,'applicability':'Only the stated receiver and saved coefficient/domain/branch/mark guards. Shared producer consumers do not create independent experiments.','authority':['exact-computation','written-receiver-local-proof'],'formal_kernel_checked':False,'native_composable':False,'full_parent_closed':False,'automatic_promotions':0,'root_adoption_required':True}
 records.append(record)
by={x['ordinal']:x for x in records};write('proposed-records-v1.json',{'schema':'Theory402IntegralProposedRecords-v1','records':records,'automatic_promotions':0})

# Receiver signatures are prospective contracts, not an inference engine for original mathematics.
families=read('campaign-code/theory401/continuity-review/literal-family-applicability-v1.json')['families'];oldfam={x['id']:x for x in families}
familyrows=[]
for id,s in FAMILY.items():
 x={'id':id,'original_family':oldfam[id],'new_receiver_application':s,'changed_evidence':list({p['path']:p for n in s['tests']for p in by[n]['evidence']}.values()),'prospective_guard_probe':{'requested_original_completion_operand':oldfam[id]['exact_missing_original_operand'],'changed_supported_component':s['changed_receiver_pass'],'still_required_specific_producer':s['missing_producer'],'hostile_rejection':s['hostile_control'],'original_completion_admitted':False,'shared_construction_not_per_binding_experiment':True},'automatic_promotions':0}
 assert x['changed_evidence'] and x['prospective_guard_probe']['still_required_specific_producer'];familyrows.append(x)
write('semantic-family-probes-v1.json',{'schema':'Theory402IntegralSemanticFamilyProbes-v1','global_family_count':36,'owned_family_count':len(familyrows),'families':familyrows,'ordinal_only_routing':False,'automatic_promotions':0})
sem=read(O/'semantic-ownership-v1.json.gz');own=[r for r in sem['rows']if r['execution_owner']=='integral-history'];literal=[]
for r in own:
 old=resolve(r['full_semantic_literal_row']);variant=resolve(r['literal_variant_adjudication']);fs=r['family_ids'];assert all(f in FAMILY for f in fs)
 completed=bool(old.get('literal_predicate_fully_executed'))
 probes=[{'family_id':f,'changed_application':FAMILY[f]['changed_receiver_pass'],'actual_producer_tests':FAMILY[f]['tests'],'remaining_original_producer':None if completed else FAMILY[f]['missing_producer'],'hostile_guard':FAMILY[f]['hostile_control']}for f in fs]
 literal.append({'commitment_id':r['commitment_id'],'facet_id':r['facet_id'],'current_array_index':r['current_array_index'],'exact_literal_input':old,'exact_variant_adjudication_input':variant,'semantic_families':fs,'completed_literal_clauses_retained':r['completed_literal_clauses'],'completed_predicates_are_inputs_not_missing':True,'changed_receiver_probes':probes,'literal_scope_adjudication':'Inherited completed local predicate retained as input; no new execution credit.'if completed else 'The listed changed producers supply exactly their named component. Every remainder of this literal completion test stays pending, with its full original question and variant preserved.','full_parent_closed':False,'literal_predicate_fully_executed':completed,'whole_binding_closed':old.get('whole_binding_closed',False),'independent_experiment_credit':False,'automatic_promotions':0})
runtime=[r for r in sem['rows']if r.get('historical_primary_owner')=='integral-history' and r['execution_owner']!='integral-history']
write('literal-facet-handoff-v1.json.gz',{'schema':'Theory402IntegralLiteralHandoff-v1','rows':literal,'semantic_family_receipt':pin(D/'semantic-family-probes-v1.json'),'all30_exact_overrides_retained':sem['exact_literal_overrides'],'all29_completed_binding_inputs':sem['completed_binding_rows'],'root_runtime_rerouted_rows':runtime,'historical738_is_not_current720':True,'automatic_promotions':0})

sources=read(O/'source-obligations-v1.json');source_entries=sources['literal_source_actions']+sources['additional_sources'];primary=[r for r in source_entries if r['primary_owner']=='integral-history']
source_rows=[]
for r in primary:
 k=str(r['id']);mechanism,application,tests=SOURCE[k];original=resolve(r['full_source_obligation_ref']);current=resolve(r['current_source_addendum_ref'])
 source_rows.append({'source_id':r['id'],'kind':r['kind'],'full_original_source_obligation':original,'full_current_source_addendum':current,'new_source_mechanism_probe':mechanism,'actual_receiver_application':application,'changed_evidence':list({p['path']:p for n in tests if n in by for p in by[n]['evidence']}.values()),'source_action_closed':False,'automatic_promotions':0,'reading_alone_credit':0,'native_composition_credit':0,'root_runtime_owner':k=='23'})
write('source-actions-v1.json.gz',{'schema':'Theory402IntegralSourceActions-v1','rows':source_rows,'fresh_read_windows':pin(D/'fresh-source-read-windows-v1.json'),'new_primary_import':pin(D/'new-primary-source-v1.json'),'root_policy_source23_runtime':'Root owns actual verifier-trajectory execution and holdout receipts; this lane exports guarded mathematical constructor outcomes only.','automatic_promotions':0})
source_consumers=[]
for r in sources['consumer_pairs']:
 if r['consumer_owner']!='integral-history':continue
 n=r['consumer_test_ordinal'];k=str(r['source_id']);mech,app,tests=SOURCE[k]
 source_consumers.append({'source_id':r['source_id'],'kind':r['kind'],'consumer_test_ordinal':n,'exact_original_obligation':resolve(r['original_source_obligation']),'exact_current_source_application':resolve(r['current_source_application']),'source_mechanism':mech,'source_specific_guard_probe':app,'actual_consumer_receiver':by[n]['receiver'],'new_consumer_producer':by[n]['statement'],'new_consumer_evidence':by[n]['evidence'],'consumer_remaining_operand':by[n]['remaining_operand'],'source_closes_consumer':False,'independent_experiment_credit':False,'automatic_promotions':0})
write('source-consumer-probes-v1.json.gz',{'schema':'Theory402IntegralSourceConsumerProbes-v1','rows':source_consumers,'association_alone_is_not_execution':True,'automatic_promotions':0})

disc=read(O/'discovery-consumers-v1.json.gz');dc=[]
for r in disc['consumer_pairs']:
 if r['primary_owner']!='integral-history':continue
 n=r['consumer_test_ordinal'];assert n in by
 question=resolve(r['full_discovery_question_ref']);nextq=resolve(r['exact_consumer_next_questions_ref'])
 dc.append({'discovery_id':r['discovery_id'],'consumer_test_ordinal':n,'full_original_discovery_question':question,'exact_consumer_next_questions':nextq,'current_qualified_operand_ref':r['current_qualified_operand_ref'],'changed_receiver':by[n]['receiver'],'changed_test_result':by[n]['statement'],'actual_evidence':by[n]['evidence'],'prospective_missing_producer_test':by[n]['next_exact_test'],'still_required_operand':by[n]['remaining_operand'],'applicability_boundary':'The new producer is admitted only to the explicitly named changed receiver. The exact discovery question above remains pending wherever it requests additional coefficients, domains, original instruction/state/clock, higher coherences or algebraic comparisons. This row is a consumer guard probe of the shared producer, not a claim that the entire discovery was independently reconstructed.','discovery_parent_closed':False,'independent_experiment_credit':False,'automatic_promotions':0})
write('discovery-consumer-probes-v1.json.gz',{'schema':'Theory402IntegralDiscoveryConsumerProbes-v1','rows':dc,'automatic_promotions':0,'association_alone_is_not_execution':True})

crosspaths=['campaign-code/theory402/root/original-open-triangulation-output-v1.json','campaign-code/theory402/root/positive-retained-work2-output-v1.json','campaign-code/theory402/root/signed-picard-state-channel-output-v1.json','campaign-code/theory402/root/source-machine-comparator-output-v1.json','campaign-code/theory402/analytic/forward-history-output-v1.json','campaign-code/theory402/analytic/law-family-output-v1.json','campaign-code/theory402/analytic/contact-force-output-v1.json']
write('crosslane-reopening-v1.json',{'schema':'Theory402IntegralCrosslaneReopening-v1','producers':[pin(p)for p in crosspaths],'new_compositions':[{'tests':[3,16,37,38,46],'composition':'ActualcompletedK→Y→U→rootnativeC→Sing(U), with marked links and compacttori; finite prescribedcuphomotopy remains.'},{'tests':[1,54,55],'composition':'OriginalKKTbranch retainsitsoriginalmetric; rootpositiveNONLOCALface metric changes thatmetric and gets separate positivity credit.'},{'tests':[28,58,67],'composition':'RootactualPicardUCPmap is tested on changedselfadjoint/offdiagonal inputs; originalH/core notidentified.'},{'tests':[6,40,44,53],'composition':'Analytic actualforwardCDF/log/root tapes execute ondeclaredbinaryengine; rootoriginalmachine comparator is a furtherpartial producer, binary-to-unary formation/fullarithmetic stillpending.'},{'tests':[7,28,36],'composition':'Analytic actualstripforce quotientseam andzero26crossingprojection are consumed togetherwithoriginaltube curl1 test; nochosenforce substitution.'}],'all_original_pending_guards_retained':True,'automatic_promotions':0})
newdiscs=[
 ('original-work2-new-secondary-wall',[1,7,54,55],SPECS[1]['statement'],SPECS[1]['remaining_operand']),
 ('actual-completed-marked-open-map',[2,3,7,16,37,38,39,46,53],SPECS[3]['statement'],SPECS[3]['remaining_operand']),
 ('original-quotient-full-nerve-coherence',[4,16,25,38,67,73],SPECS[4]['statement'],SPECS[4]['remaining_operand']),
 ('actual-as-kernel-dieudonne',[4,42,48],SPECS[42]['statement'],SPECS[42]['remaining_operand']),
 ('actual-open-residue-extension',[3,7,39,46,55],SPECS[39]['statement'],SPECS[39]['remaining_operand']),
 ('witt-nine-lift-annihilators',[4,42,48,67],SPECS[48]['statement'],SPECS[48]['remaining_operand']),
 ('historical-ruling-pi2-obstruction',[3,37,38,46,53],SPECS[53]['statement'],SPECS[53]['remaining_operand']),
 ('actual-ucp-square-versus-commutator',[28,58,67,73],SPECS[58]['statement'],SPECS[58]['remaining_operand']),
 ('signed-degree13-integral-next-kernel',[2,5,16],SPECS[5]['statement'],SPECS[5]['remaining_operand']),
 ('depth5-coefficient-stabilizer-obstruction',[4,25,38,67],SPECS[25]['statement'],SPECS[25]['remaining_operand'])]
write('new-discoveries-v1.json',{'schema':'Theory402IntegralNewDiscoveries-v1','discoveries':[{'id':'t402-integral-'+a,'consumer_test_ordinals':b,'proved_or_computational_component':c,'persistent_next_question':d,'full_parent_closed':False,'automatic_promotions':0}for a,b,c,d in newdiscs]})
write('effort-ledger-v1.json',{'schema':'Theory402IntegralEstimatedEffort-v1','basis':'Retrospective normalized estimates of substantive research/implementation effort; not wall-clock telemetry. Administrative assembly, row multiplication and source reading excluded.','estimated_substantive_units':100,'paper_to_execution_units':45,'paper_share':0.45,'paper_changed_work':[{'family':'signedLiftTree integral degree13','units':8},{'family':'actualS-integer coherent extension and C5/Q8/C3 coefficients','units':10},{'family':'actualAS polarization/Dieudonne kernel','units':9},{'family':'singularWitt relations andKummer variance','units':9},{'family':'building coefficientcocycle depth5extension','units':3},{'family':'literal primitive/DAG arithmeticmachine lowering','units':4},{'family':'flag/relativeCW geometric comparison guard implementation','units':2}],'other_primary_frontier_units':55,'native_ports':0,'separately_callable_checkers':True,'written_proofs_separate_from_execution':True,'administrative_or_duplicate_consumer_credit':0,'automatic_promotions':0})
write('qualification-register-v1.json',{'schema':'Theory402IntegralQualifications-v1','records':[{'ordinal':x['ordinal'],'remaining_operand':x['remaining_operand'],'native_composable':False,'full_parent_closed':False}for x in records],'inherited_completed_clauses_not_reopened':True,'global_seam_qualification':'The smooth shear is periodic and compatible with seam identifications; it fixes punctures but not every coordinate hypertorus pointwise.','failed_attempts_retained':['work2 raw162/243dual cover is superseded by the exact243cover companion.','The initialbuildingnormalization incorrectly formed a rational span; correctedintegerlattice construction is in v2log.','InitialarithmeticC5 used order6U; correctedparabolicT=S^-1U is in v2log.','InitialLaurentFox development logs are retained; finalv3 checks fullcoefficientidentities.'],'formal':'No new Lean theorem claim. Exact computations and written proofs are separately adjudicated; root genuine-machine checks remain root evidence.','automatic_promotions':0})
write('coverage-validation-v1.json',{'schema':'Theory402IntegralCoverageValidation-v1','test_count':len(records),'test_ordinals':sorted(by),'semantic_owned_literal_count':len(literal),'semantic_family_count':len(familyrows),'root_runtime_rerouted_count':len(runtime),'global_completed_binding_count':len(sem['completed_binding_rows']),'global_exact_override_count':len(sem['exact_literal_overrides']),'owned_source_actions':len(source_rows),'source_consumer_pairs':len(source_consumers),'discovery_consumer_pairs':len(dc),'all_evidence_files_present':all(Path(p['path']).is_file()for r in records for p in r['evidence']),'all_literal_questions_and_variant_records_preserved':all('literal_question'in x['exact_literal_input']for x in literal),'automatic_promotions':0,'independent_experiment_credit_for_association_rows':0})
assert len(records)==24 and len(literal)==720 and len(familyrows)==21 and len(source_rows)==27 and len(source_consumers)==67 and len(dc)==444
write('advisory-packet-v1.json',{'schema':'Theory402IntegralAdvisoryPacket-v1','lane':'integral-history','status':'complete-assigned-substantive-pass-advisory','baseline':'700e4ea78f8db963dec19bd3d5621ad00c2d6ed7','blind_seal':pin('campaign-code/theory402/blind/manifest-v1.json'),'records':pin(D/'proposed-records-v1.json'),'proofs':pin(D/'derivations-v1.md'),'semantic_family_probes':pin(D/'semantic-family-probes-v1.json'),'literal_handoff':pin(D/'literal-facet-handoff-v1.json.gz'),'source_actions':pin(D/'source-actions-v1.json.gz'),'source_consumers':pin(D/'source-consumer-probes-v1.json.gz'),'discovery_consumers':pin(D/'discovery-consumer-probes-v1.json.gz'),'new_discoveries':pin(D/'new-discoveries-v1.json'),'crosslane_reopening':pin(D/'crosslane-reopening-v1.json'),'effort':pin(D/'effort-ledger-v1.json'),'qualifications':pin(D/'qualification-register-v1.json'),'coverage':pin(D/'coverage-validation-v1.json'),'root_adoption_required':True,'full_persistent_parents_closed':0,'native_ports':0,'automatic_promotions':0})
print('PASS24tests720literal21families27sources67sourceconsumers444discoveryconsumers; allguards retained')
