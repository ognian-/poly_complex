from pathlib import Path
import json,gzip,hashlib,datetime,ast
D=Path(__file__).resolve().parent

def read(p):
 p=Path(p);return json.load(gzip.open(p,'rt') if str(p).endswith('.gz') else open(p))
def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def put(n,d):
 (D/n).write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
def ref(p,ptr):return {'manifest':pin(p),'json_pointer':ptr,'full_record_preserved':True}
M=read(D/'mechanism-comparisons-v1.json')['mechanisms'];records=read(D/'proposed-records-v1.json')['records'];opening=read('campaign-code/theory417/root/opening/analytic-portfolio-v1.json')
# One exact peer id differs from the convenient spelling in the packet builder.
# Freeze this append-only supplement; do not change the records already pinned by peers.
peer=read(D/'peer-receiver-comparisons-v1.json')['rows']
same=next(r for r in peer if r['id']=='sameW-cross-Ext')
put('peer-join-supplement-v1.json',{'schema':'Theory417AnalyticPeerJoinSupplement-v1','tests':[52,84,85],'current_receiver_comparison':same,'existing_records_preserved':pin(D/'proposed-records-v1.json'),'qualification':'The new integral double-cover cut lattice does not compute the global same-W Ext chart transitions or d2. The local opposite-slope Ext calculation is a new current input, not an original-marking comparison. Root full principal174 compilation supersedes prior incomplete catalogs.','automatic_promotions':0})
questions=[]
for k,m in M.items():
 ns=[r['ordinal'] for r in records if k in r['semantic_family_ids']]
 questions.append({'id':f't417-analytic-{k}-original-interface','consumer_test_ordinals':ns,'completed_scoped_input':m['new_receiver_local_result'],'question':m['precise_missing_original_producer'],'next_exact_test':m['precise_missing_original_producer'],'completion_test':'Construct or obstruct the named actual receiver map under the full inherited marking, domain, state, source-law and clock guards. A completed local subclause remains an input to its broader original parent.','question_status':'pending','evidence':m['evidence'],'reopening_conditions':['A new actual marked source/target map, coefficient relation or normal-domain theorem becomes available.','A changed receiver is explicitly declared and tested, retaining the original receiver question.'],'automatic_promotions':0})
put('new-discovery-questions-v1.json',{'schema':'Theory417AnalyticNewQuestions-v1','questions':questions,'automatic_promotions':0})
freeze=read(D/'source-proposal-freeze-v1.json');windows=freeze['source_windows'];applications=[]
def source(sid,stem,ordinals,mechanism,new=False,source_pin=None,window_index=None):
 files=stem if isinstance(stem,list) else[stem]
 z={'source_id':sid,'consumer_test_ordinals':ordinals,'actual_implementation':[pin(D/f) for f in files],'mechanism_and_guard':mechanism,'new_paper_execution_identity_candidate':new,'canonical_identity_rule':'Retain the existing registered source identity; candidate new identities require root canonical merge. Repeated applications do not count as new papers.','native_composable':False,'source_theorem_automatically_imported':False,'reading_itself_execution_credit':0}
 if source_pin:z['source']=source_pin
 if window_index is not None:
  w=windows[window_index];z['source']={k:w[k]for k in ['path','sha256','bytes']};z['body_window']={'first_line':w['lines'][0],'last_line':w['lines'][1],'window_sha256':hashlib.sha256(w['body'].encode()).hexdigest()}
 applications.append(z)
source('2609.22952v1-positive-Gamma-Tonelli','selected-offset-mellin-output-v1.json',[8,13,14,41,49,64],'Actual selected-law q>a positive integral and polynomial-tail evaluator for integer offsets1..3; stable-law formulas are not transplanted.',window_index=0)
source('Hesselholt-de-Rham-Witt',['witt-base-dt-output-v1.json'],[26,27],'Actual W1 coefficient/dt complex and full chain map; higher-length dV coefficient identity is written only, without declaring the full quotient F/V/R/d implemented.',window_index=2)
source('2609.34819-weighted-Cartier','witt-base-dt-output-v1.json',[26,27],'Weighted/Cartier source guard motivates retaining base differential and distinct cohomological gradings; the source smooth/weighted theorem is not imported to the singular nilpotent receiver.',window_index=1)
source('4',['npt-successor-gradient-output-v1.json','af-retained-coherence-output-v2.json'],[9,10,34,45,62,64,71,74],'BKM/Frechet logarithm at three genuinely changed NPT states; conditional entropy at actual cross-corner same-grade AF states. No source optimal constant imported.',window_index=3)
source('1805.02050v1-normal-Araki-entropy','normal-ancillary-entropy-output-v1.json',[9,10,30,34,35,45,52,62,65,70],'Theorem4.1 joint convexity and data processing applied to the actual normal CP floor on an arbitrary spatial ancillary von Neumann algebra; normal finite-relative-entropy states and exact source theorem guards retained.',new=True,source_pin=read(D/'hiai-source-pin-v1.json'))
put('new-source-followups-v1.json',{'schema':'Theory417AnalyticSourceApplications-v1','sources':applications,'peer_source_execution_credit':0,'automatic_promotions':0})
feedback=[
 {'question':'Can the Gamma/Tonelli mechanism evaluate selected q>a, instead of remaining a written double integral?','proposal':ref(D/'source-proposal-freeze-v1.json','/proposals'),'probe':pin(D/'selected-offset-mellin-output-v1.json'),'feedback':'Yes for integer offset1..3, with a positive one-dimensional kernel, explicit asymptotic correction and exact u>2offset guard. Noninteger offsets and complex Mellin remain pending.'},
 {'question':'Can the normal CP floor avoid finite-ancilla approximation?','proposal':pin(D/'source-normal-entropy-proposal-v1.json'),'probe':pin(D/'normal-ancillary-entropy-output-v1.json'),'feedback':'Yes for arbitrary normal spatial ancillary algebras through Hiai convexity and data processing. This gives finite-window contraction, not an instantaneous MLSI.'},
 {'question':'What breaks when base dt is suppressed in the actual nilpotent specialization?','proposal':ref(D/'source-proposal-freeze-v1.json','/proposals'),'probe':pin(D/'witt-base-dt-output-v1.json'),'feedback':'The chain square on t fails. The full W1 matrix is valid and ranks are computed. Positive Witt-length dV relations retain coefficient differentials and still need full quotient verification.'},
 {'question':'Does the source-surprise boundary compression remember all positive powers?','proposal':ref(D/'prospective-questions-v1.json','/questions'),'probe':pin(D/'projective-forward-output-v1.json'),'feedback':'All forward powers agree by valuation strata. Inverse defect and noncommuting shear survive, so a full source action or Ando commuting-pair import still fails.'},
 {'question':'Do classical Fold corner labels retain actual AF information?','proposal':ref(D/'source-proposal-freeze-v1.json','/proposals'),'probe':pin(D/'af-retained-coherence-output-v2.json'),'feedback':'No: nine actual same-grade retained/discarded cross-corner coherences are lost even after recording both corner states and masses.'}
]
put('source-probe-feedback-v1.json',{'schema':'Theory417AnalyticSourceFeedback-v1','rows':feedback,'question_before_execution':True,'automatic_promotions':0})
put('source-read-receipts-v1.json',{'schema':'Theory417AnalyticSourceReads-v1','prospective_freeze':pin(D/'prospective-questions-v1.json'),'source_body_freeze':pin(D/'source-proposal-freeze-v1.json'),'fresh_source_proposal':pin(D/'source-normal-entropy-proposal-v1.json'),'fresh_primary_pdf':pin(D/'hiai-source-pin-v1.json'),'queries':[pin(D/'search-corpus-entropy-mellin-v1.json'),pin(D/'search-corpus-witt-v1.json')],'query_feedback':'Corpus queries produced local OR-fallback results and actual weighted/Cartier candidates; they do not prove absence of other sources. Hiai is a fresh primary-source lookup with exact version/PDF pinned.','source_surprise_input':pin('campaign-code/theory417/source-surprise/advisory-v2.json'),'read_only_mirror':True,'reading_execution_credit':0,'applications':pin(D/'new-source-followups-v1.json'),'proposal_probe_feedback':pin(D/'source-probe-feedback-v1.json'),'automatic_promotions':0})
# Retrospective agent-time estimate, not requested/planned minutes or a conversion
# from a prior campaign's undefined effort units. Include failed substantive routes.
effort_rows=[
 ('Original B81 continuous Bernstein proof and exact state-clock spectral gcd',4.0,0.0),
 ('Gamma/Tonelli offset-Mellin tail derivation and implemented controls',3.0,3.0),
 ('W1 coefficient/dt matrices and higher-length coefficient obstruction',3.0,2.5),
 ('Hiai normal-ancilla adapter, exact-domain proof and rate service',2.5,2.5),
 ('Actual NPT gradient continuation and AF cross-corner entropy',2.5,1.5),
 ('Original observer failed wide quadrature, new Hessian bound and inverse',4.0,0.0),
 ('Noninteger Gamma quantile/GEM prefix implementation and controls',2.5,0.0),
 ('Actual Eplus square-root model and integral lattice',2.0,0.0),
 ('All-forward projective compression valuation proof',1.5,0.5),
 ('Physical restricted alternate and receiver-local peer comparisons',1.5,0.0),
 ('Public parser and changed/hostile callable verification',1.0,0.25),
]
effort={'schema':'Theory417AnalyticEffort-v1','unit':'Estimated actual substantive agent-minutes, retrospective; not stopwatch measurements, planned duration, or the preceding campaigns\' undefined effort units.','actual_total':sum(x[1]for x in effort_rows),'actual_protected':sum(x[2]for x in effort_rows),'rows':[{'task':a,'total_minutes':b,'protected_source_to_execution_minutes':c}for a,b,c in effort_rows],'protected_fraction':sum(x[2]for x in effort_rows)/sum(x[1]for x in effort_rows),'estimate_uncertainty':'Approximately +/-20%; concurrent tool time is not added as agent effort. Source reading, administrative packaging and replicated consumer bindings are excluded.','recorded_start_utc':read(D/'prospective-questions-v1.json')['utc'],'recorded_packet_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'peer_original_execution_charged_here':0,'source_reading_alone_charged':0,'admin_reading_duplicate_propagation_units':0,'automatic_promotions':0}
put('effort-v1.json',effort)
# Validate exact inventory identities and the actual newly executed artifacts.
coverage=read(D/'coverage-v1.json');assert coverage['tests']==25 and coverage['literal_comparisons']==1450 and coverage['discovery_consumers']==1341
assert {x['ordinal']for x in records}==set(opening['ordinal_list'])
lits=read(D/'literal-results-v1.json.gz')['rows'];assert {x['current_array_index']for x in lits}==set(opening['literal_binding_obligations']['mandatory_literal_binding_indices'])
disc=read(D/'discovery-consumer-results-v1.json.gz')['rows'];assert {(x['discovery_id'],x['consumer_test_ordinal'])for x in disc}=={(x['discovery_id'],x['consumer_test_ordinal'])for x in opening['complete_current_discovery_consumers']}
src=read(D/'source-action-results-v1.json')['rows'];assert len(src)==193
artifacts=['bidomain-continuous-output-v1.json','state-clock-intertwiner-output-v1.json','selected-offset-mellin-output-v1.json','witt-base-dt-output-v1.json','projective-forward-output-v1.json','eplus-integral-gluing-output-v2.json','normal-ancillary-entropy-output-v1.json','npt-successor-gradient-output-v1.json','af-retained-coherence-output-v2.json','observer-uniform-bound-output-v2.json','observer-inverse-larger-output-v1.json','gamma-gem-prefix-output-v1.json','physical-nonzero-a-output-v1.json']
checks=[]
for f in artifacts:
 d=read(D/f);assert d.get('status')=='PASS',(f,d.get('status'));checks.append({'artifact':pin(D/f),'status':'PASS','authority':'exact-or-certified-interval computation plus written proof; no Lean'})
services=read(D/'service-candidates-v1.json');assert len(services['services'])==3
for s in services['services']:assert [r['status']for r in s['checks']]==['PASS','PASS','REJECT']
assert len(services['duplicate_key_hostiles'])==3
# Parse only current operative Python scripts, avoiding known retained failed versions.
operative=['bidomain_continuous_v1.py','state_clock_intertwiner_v1.py','selected_offset_mellin_v1.py','witt_base_dt_v1.py','projective_forward_v1.py','eplus_integral_gluing_v2.py','normal_ancillary_entropy_v2.py','npt_successor_gradient_v1.py','af_retained_coherence_v2.py','observer_uniform_bound_v2.py','observer_inverse_larger_v1.py','gamma_gem_prefix_v2.py','physical_nonzero_a_v1.py','build_packet_v1.py','build_services_v2.py']
for f in operative:ast.parse((D/f).read_text())
put('packet-validation-v1.json',{'schema':'Theory417AnalyticValidation-v1','status':'PASS','exact_inventory':coverage,'new_mathematical_artifacts':checks,'operative_scripts_parsed':[pin(D/f)for f in operative],'public_services':pin(D/'service-candidates-v1.json'),'public_positive_changed_hostile_cases':9,'duplicate_key_hostiles':3,'proofs':pin(D/'primary-proofs-v1.md'),'failed_routes_retained':'Failed observer parameter-box quadrature, initial Sage API/embedding errors and initial packet service syntax error are retained with logs. Only explicitly listed operative versions and PASS outputs support claims.','no_old_trust_replay':True,'all_files_below_100MB':all(p.stat().st_size<100_000_000 for p in D.rglob('*')if p.is_file()),'full_original_predicates_closed':0,'automatic_promotions':0})
# Final seal excludes the advisory pointer and itself to avoid a circular digest.
files=[p for p in D.rglob('*')if p.is_file()and p.name not in ['seal-v1.json','advisory-packet-v1.json']and '__pycache__'not in str(p)]
put('seal-v1.json',{'schema':'Theory417AnalyticSeal-v1','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':[pin(p)for p in sorted(files)],'exclusions':['seal-v1.json','advisory-packet-v1.json','__pycache__'],'automatic_promotions':0})
packet={'schema':'Theory417AnalyticAdvisoryPacket-v1','status':'complete-advisory-packet-pending-root-adjudication','proofs':pin(D/'primary-proofs-v1.md'),'records':pin(D/'proposed-records-v1.json'),'coverage':coverage,'validation':pin(D/'packet-validation-v1.json'),'source_reads':pin(D/'source-read-receipts-v1.json'),'effort':effort,'service_candidates':pin(D/'service-candidates-v1.json'),'new_questions':pin(D/'new-discovery-questions-v1.json'),'new_source_applications':pin(D/'new-source-followups-v1.json'),'source_discovery_and_literal_passes':[pin(D/f)for f in ['source-action-results-v1.json','discovery-consumer-results-v1.json.gz','literal-results-v1.json.gz']],'peer_supplement':pin(D/'peer-join-supplement-v1.json'),'root_only_authority':True,'automatic_promotions':0,'native_composable':False,'full_parent_closures':0,'recurrent_roles':{'exact_source_reader':'Ran; pinned local body windows and fresh Hiai primary theorem with actual receiver adapter.','atlas_adapter':'Ran; three separately callable candidates each launched on positive, changed and hostile requests, plus duplicate-key hostiles. Root runtime admission remains.','orthogonal_surprise':'Ran; all-forward boundary compression yet inverse/shear defect; same-grade AF cross-corner information not retained by classical Fold labels.','benchmark_halo':'Root supplied frozen fresh blind417 before conditioned analytic consumption. Four benchmark clients remain under original guards; no general Hodge claim.','trajectory':'Current typed service requests, outputs and hostile guards are available for root export. No learned policy or promotion is executed in this analytic lane.'},'seal':pin(D/'seal-v1.json')}
put('advisory-packet-v1.json',packet)
print(json.dumps({'status':'PASS','coverage':coverage,'effort':effort['actual_total'],'protected':effort['actual_protected'],'services':3,'packet':str(D/'advisory-packet-v1.json')}))
