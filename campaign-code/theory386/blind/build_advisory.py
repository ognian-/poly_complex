#!/usr/bin/env python3
from pathlib import Path
from hashlib import sha256
import datetime,json
ROOT=Path(__file__).resolve().parents[3]; OUT=Path(__file__).resolve().parent

def pin(p):
 raw=p.read_bytes();return {'path':str(p.relative_to(ROOT)),'bytes':len(raw),'sha256':sha256(raw).hexdigest()}

def write(name,data):
 (OUT/name).write_text(json.dumps(data,indent=2,sort_keys=True,ensure_ascii=False)+'\n')

assessments={
'classical-hodge':[
'Accepted research question, not a cycle producer; an old missing-operand string is not a current universal absence claim.',
'Characteristic-zero finite-weight analytic transition. It supplies no same-object rational Chow cycle family or filtered cycle-class comparison.',
'Named rational H1 maps on projective surface families and a zero ordered four-cup separator. Retain the fixed embedding lines and ordered slots; this does not supply the missing exceptional cycles.',
'Real noncompact Hamiltonian carrier. It fails the standing smooth-projective rational cycle receiver and is a lexical match only.'
],
'categorical-kahler':[
'Conditional relative-spin and first-energy residual; no source-induced determinant frame or full Maurer-Cartan/quilt map. Same-energy and lower-energy interactions cannot be discarded.',
'Local third jets and EML expressions do not supply the global original Kahler form, period map, native metric response, or nonlinear comparison.',
'Only exhibited compact disk components and declared spin conventions. Other disks, source brane, determinant comparison and full curved/quilt relation remain beyond this clause.',
'Finite local curvature tensors do not establish the standing Kahler hypotheses or native geometric and normal-state comparison.'
],
'discrete-lie':[
'Integral nilpotent Heisenberg lift with determinant and parity guards. No reductive measurable boundary, apartment globalization, lattice arithmeticity, or property-T conclusion.',
'Nonfaithful quotient and based-homotopy equivariance retain explicit H1 and strict coherence loss. A contact period is not a closed H1 class or an equivariant building chain comparison.',
'Real noncompact EML Hamiltonian carrier is not the named lattice/building receiver.',
'Local ruled-surface jets provide no measurable boundary or action-compatible building chain map; lexical overlap alone creates no adapter.'
],
'condensed-perfectoid':[
'Useful written finite-perfect solid W tensor exchange AFTER crystalline specialization, at fixed finite dimension and cut. No Ainf specialization-limit exchange or original nonsplit perfectoid realization follows.',
'Historical ordinary Ainf inverse limit is not a derived/solid exchange computation. Its old pending strings require later guard lookup before reuse as current missing operands.',
'Finite integral CM Nygaard source with a noncanonical eigenbasis and explicit contravariant/prism twists. Finite symbolic service and source-dependent geometric proof remain distinct; no infinite descent conclusion follows from this record.',
'Fixed finite-rank compatible p-adic data and bounded integer-presented service. It does not identify a geometric Frobenius tower or justify solid tensor-limit exchange.'
]}
q=json.loads((OUT/'questions-v1.json').read_text()); freeze=json.loads((OUT/'freeze-manifest-v1.json').read_text()); execs=json.loads((OUT/'execution-receipts-v1.json').read_text())
rows=[]
for question in q['queries']:
 client=question['client_id'];spec_path=OUT/'frozen/benchmark-clients'/f'{client}-v31.json';spec=json.loads(spec_path.read_text()); result_path=OUT/'results'/f'{client}.json';outer=json.loads(result_path.read_text());result=outer['result']['reviewed_frontier']
 proposal=[]
 for hit,assessment in zip(result['matches'],assessments[client]):
  r=hit['record'];proposal.append({'id':hit['id'],'record_kind':r['record_kind'],'authority':r.get('authority',r.get('authority_class')),'score':hit['score'],'shared_terms':hit['shared_terms'],'statement':r.get('statement'),'full_record_provenance':{'path':str(result_path.relative_to(ROOT)),'json_pointer':'/result/reviewed_frontier/matches/'+str(len(proposal))+'/record'},'inspected_guards':r['guards'],'retained_record_remaining_operand':r.get('remaining_operand'),'remaining_operand_policy':'Historical literal retained; not asserted current if superseded by later reviewed mathematics.','callable_services_not_invoked':r.get('callable_services',[]),'semantic_executable':r['semantic_executable'],'native_ports':r['native_ports'],'native_input_inferred':r['native_input_inferred'],'receiver_scope_binding':r['receiver_scope_binding'],'receiver_guard_feedback':assessment})
 live=ROOT/'benchmark-clients'/f'{client}-v31.json'
 rows.append({'client_id':client,'question':question,'specification_pin':pin(spec_path),'baseline_specification_digest':spec['digest'],'unchanged_specification_bytes':live.read_bytes()==spec_path.read_bytes(),'standing_guards':spec['type_guards'],'forbidden_relaxations':spec['forbidden_relaxations'],'hostile_controls_inspected_not_executed':spec['hostile_controls'],'hard_obligations':spec['hard_obligations'],'proposal':proposal,'probe':{'type':'actual reviewed-only literal retrieval plus human guard inspection','raw_result':pin(result_path),'library_records':result['library_records'],'eligible_records':result['eligible_records'],'displayed_records':len(result['matches']),'native_checker_calls':result['native_checker_calls'],'Source_instances':result['Source_instances'],'receiver_scope_binding':result['receiver_scope_binding']},'feedback':{'class':'no standing-obligation discharge established by this bounded blind sentinel','new_campaign_typed_trigger':False,'deep_attack':'not triggered; only pre-existing reviewed records were exposed','residual_before':spec['normalized_residuals'],'residual_after':spec['normalized_residuals'],'hard_obligations_open':len(spec['hard_obligations']),'automatic_promotions':0,'atlas_mutations':0},'bounded_conclusion':'No guard-complete discharge is established among the four displayed written records for this literal question. This is not a native no-path result, an exhaustive atlas absence statement, or an independent proof review.','reopening_conditions':['A campaign delta supplies a new typed output matching one of the retained discharge tests.','A changed receiver/guard or a newly identified producer justifies a separately frozen exact native/checker probe.','A later reviewed record supersedes an old pending string; consult its exact current guards before reusing that string.']})
manifest=json.loads((OUT/'frozen/benchmark-clients/manifest.json').read_text())
config=json.loads((OUT/'frozen/search-current.json').read_text())
advisory={'schema':'Theory386BlindFourClientAdvisory-v1','status':'SEALED-ADVISORY-NO-PROMOTION','campaign':'Theory386','role':'fresh blind four-client sentinel','baseline_commit':freeze['baseline_commit'],'sealed_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'freeze':pin(OUT/'freeze-manifest-v1.json'),'questions':pin(OUT/'questions-v1.json'),'execution_receipts':pin(OUT/'execution-receipts-v1.json'),'source_exposure':False,'exposure_qualification':'No source corpus, primary paper, campaign next scope, Theory385 synthesis, or proposed Theory386 conclusion was opened. Required current operator manual contains historical scoped summaries; query terms were derived only from standing v31 client obligations and guards. Returned reviewed records contain source citation metadata but no primary source was opened.','automatic_promotions':0,'atlas_mutated':False,'registry_digest':manifest['digest'],'registry_version':manifest['registry_version'],'atlas_pin':config['current_written_atlas'],'grammar_pin':config['current_written_grammar'],'coordinates_pin':config['current_written_coordinates'],'reviewed_manifest_pin':config['reviewed_frontier']['manifest'],'backend':config['backend'],'bounds':{'queries':4,'display_limit_per_client':4,'library_records':755,'native_Source_instances':0,'checker_calls':0,'native_rule_depth':0,'deep_attacks':0,'timeout_seconds_per_query':120,'ranking':'literal token overlap over whole records with stable ID ties; exact addresses unused'},'clients':rows,'cross_client_findings':['Shared literal tokens in extensive record metadata can yield unrelated high-ranked records; Hodge and Kahler queries each make all 755 records eligible. Scores provide no typed trigger.','Old pending strings can survive in historical records after later work; this pass conserves their provenance without asserting current absence.','All 16 displayed records retain semantic_executable=false, native_ports=0, receiver_scope_binding=false, native_input_inferred=false. Listed services were not called.'],'standing_hard_obligations_open':15,'native_replay':'omitted because this blind retrieval exposed no new campaign typed trigger; no unchanged native search was replayed','non_claims':['No theorem or atlas/grammar mutation.','No execution of a mathematical construction, service, native Source rule, or hostile witness.','No conclusion of mathematical impossibility, exhaustive atlas unreachability, or new frontier advance.','No current-state inference from an older record missing-operand string alone.'],'integration_authority':'Main agent receiver-local adjudication only.'}
write('advisory-v1.json',advisory)
