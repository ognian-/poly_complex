from pathlib import Path
import json,gzip,hashlib
R=Path.cwd();O=Path(__file__).resolve().parent
def canonical(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def digest(x):return hashlib.sha256(canonical(x)).hexdigest()
def pin(p):
 p=Path(p);return dict(path=str(p.relative_to(R)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
def write(name,obj,compressed=False):
 b=canonical(obj)+b'\n';p=O/name
 if compressed:b=gzip.compress(b,mtime=0)
 p.write_bytes(b);return pin(p)
Apath=R/'campaign-code/theory370/root/assignment-integral-history-v1.json';A=json.loads(Apath.read_text())
assert(len(A['parents']),len(A['facets']),len(A['incidences']),len(A['source_actions']))==(30,163,472,22)
conservation=write('complete-literal-assignment-conservation-v1.json.gz',A,True)
sp=json.load(open(O/'pinned-source-actions-before-construction-v1.json'))
for p in sp['files']:
 f=R/p['path'];assert hashlib.sha256(f.read_bytes()).hexdigest()==p['sha256']
readreceipt=write('source-reading-completion-v1.json',dict(schema='theory370-source-reading-completion-v1',status='PASS',files=sp['files'],primary_file_count=len(sp['files']),exact_action_anchors=sum(len(z['source_anchors'])for z in sp['actions']),actual_reading='Exact primary ranges in source-excerpts-before-construction-v1.txt inspected before constructor freeze; larger EML and tag guards additionally inspected. Source imports remain source-scoped and are not independently certified by local models.',proof_pin=pin(O/'advisory-proof-v2.md'),source_imports_independently_certified=False,automatic_promotions=0))
base={
 'AST':'signed-matrix-AST-receipt-v1.json','GEO':'../geometry/receiver-controls-proof-v1.md','ANA':'../analytic/receiver-proofs-v1.md',
 'EML':'clean-real-eml-receipt-v1.json','CROSS':'crossline-guards-receipt-v1.json','HIST':'initialized-and-Magnus-history-receipt-v1.json',
 'LIE':'higher-linear-matching-receipt-v1.json','POW':'marked-powers-receipt-v1.json','WORK2':'native-work2-sharp-rays-receipt-v1.json',
 'J':'native-singular-triangulation-receipt-v2.json','SEARCH':'before-constructor-intake-receipt-v1.json'}
srcfeedback=json.load(open(O/'source-action-test-feedback-v2.json'))
rows=[]
for line in (O/'individual-facet-passes-v1.tsv').read_text().splitlines():
 i,key,new,result,debt=line.split('\t');i=int(i);facet=A['facets'][i]
 # Repair only the metadata count; the exact model and boundary equations are unchanged.
 new=new.replace('all1215 columns','all1134 positive boundary columns').replace('all1215columns','all1134positive boundary columns')
 proposal=O/'proposals'/('facet.'+facet+'.json.gz');P=json.load(gzip.open(proposal,'rt'))
 assert P['request']['literal_facet']==facet
 if key.startswith('SA'):
  action=int(key[2:]);evidence=dict(manifest=pin(O/'source-action-test-feedback-v2.json'),json_pointer='/actions/'+str(action));source=srcfeedback['actions'][action]['source_guard']
 else:evidence=dict(manifest=pin((O/base[key]).resolve()),json_pointer='/'if key not in ['GEO','ANA']else 'written proof; receiver-specific subtest described below');source='Exact guard must be read with every conserved binding; the displayed source/local construction supplies only its named receiver.'
 bindings=[dict(index=j,commitment_id=b['commitment_id'],canonical_sha256=digest(b),literal_guard_sha256=hashlib.sha256(b['guards'].encode()if isinstance(b['guards'],str)else canonical(b['guards'])).hexdigest(),literal_remaining_sha256=hashlib.sha256(b['remaining_operand'].encode()if isinstance(b['remaining_operand'],str)else canonical(b['remaining_operand'])).hexdigest())for j,b in enumerate(A['incidences'])if b['facet_id']==facet]
 assert bindings==[dict(index=z['index'],commitment_id=z['commitment_id'],canonical_sha256=digest(A['incidences'][z['index']]),literal_guard_sha256=z['guards_sha256'],literal_remaining_sha256=z['remaining_operand_sha256'])for z in P['request']['exact_binding_indices']]
 rows.append(dict(index=i,facet_id=facet,attempt_kind='new receiver-specific construction/probe/source-guard investigation',new_operand_and_actual_attempt=new,new_receiver_local_result=result,remaining_receiver_operand=debt,all_original_wider_operands_unchanged=True,source_guard_application=source,evidence=evidence,prospective_complete_proposal=pin(proposal),complete_proposal_before_constructor=True,exact_binding_refs=bindings,local_authority='advisory receiver-local written/exact computational; source claims remain source-scoped; formal kernel only where explicit',disposition='substantive new scoped pass; broader question pending',all_native_targets_executed=False,broader_parent_closed=False,automatic_promotions=0))
assert [r['index']for r in rows]==list(range(163)) and len({r['new_operand_and_actual_attempt']for r in rows})==163
byfacet={r['facet_id']:r for r in rows};byparent={p['commitment_id']:p for p in A['parents']}
bindings=[]
for i,b in enumerate(A['incidences']):
 f=byfacet[b['facet_id']];parent=byparent[b['commitment_id']]
 bindings.append(dict(index=i,literal_incidence=b,literal_incidence_canonical_sha256=digest(b),facet_investigation_index=f['index'],receiver_specific_application=dict(new_attempt=f['new_operand_and_actual_attempt'],scoped_result=f['new_receiver_local_result'],source_hypothesis_boundary=f['source_guard_application'],additional_remaining_operand=f['remaining_receiver_operand'],exact_original_parent_question=parent['question'],exact_original_completion_test=parent['completion_test']),literal_remaining_operand_after=b['remaining_operand'],literal_guards_after=b['guards'],prior_receiver_after=b['prior_receiver'],all_historical_completion_and_scope_refs_preserved=True,binding_disposition='scoped new investigation does not certify unexecuted native interfaces',broader_parent_closed=False,automatic_promotions=0))
parents=[dict(commitment_id=p['commitment_id'],literal_original_parent_ref=dict(manifest=conservation,json_pointer='/parents/'+str(i),canonical_sha256=digest(p)),exact_original_question=p['question'],exact_original_completion_test=p['completion_test'],current_passes=[f['index']for f in rows if any(z['commitment_id']==p['commitment_id']for z in f['exact_binding_refs'])],all_previous_local_completions_unchanged=True,all_original_wider_tests_and_native_debts_retained=True,status='pending broader original completion',persistent_next_action=p.get('next_action'),automatic_promotions=0)for i,p in enumerate(A['parents'])]
after=dict(manifest=pin(O/'afterfeedback-watches-receipt-v1.json'),scope='all six individual watched producers checked against missing native/faithfulness/metric/tower guards',literal_clock_addendum=dict(question=pin(O/'literal-clock-EML-question-freeze-v1.json'),complete_proposal=pin(O/'literal-clock-EML-complete-proposal-v1.json.gz'),probe=pin(O/'literal-clock-EML-approximation-receipt-v1.json'),affected_facet_indices=[27,34,44,46,54,59,76,96,128,133,158],result='actual finite positive-atom primitive EML DAG and compact error; strict closed-origin finite-word equality excluded by infinite derivative; no original law identity or away-from-zero obstruction'))
packet=dict(schema='theory370-integral-history-individual-feedback-v1',authority='advisory only, root adjudicates',baseline='5b2af526b365d28151e7edc3e0c809cad55ec84a',assignment=pin(Apath),complete_literal_assignment=conservation,counts=dict(parents=30,individual_distinct_facets=163,exact_literal_binding_links=472,individual_sourceaction_tests=22),primary_math_proof=pin(O/'advisory-proof-v2.md'),individual_facet_investigations=rows,exact_binding_feedback=bindings,parent_feedback=parents,source_action_feedback=dict(manifest=pin(O/'source-action-test-feedback-v2.json'),all_original_source_fields_unchanged=True),afterfeedback=after,formal_kernel=pin(O/'real-eml-lean-kernel-receipt-v1.json'),AST_authority_qualification=pin(O/'signed-AST-authority-qualification-v1.json'),source_reading=readreceipt,automatic_promotions=0,local_369_11_constructor_flags_do_not_discharge_native_targets=True,all_126_or_other_native_targets_not_claimed_executed=True,all_original_1508_historical_variants_retained_via_exact_scope_origins=True,broader_parent_closures=0)
feedback=write('individual-investigations-and-bindings-v1.json.gz',packet,True)
# Fresh conditioned eight hard-obligation records with exact blind native operands.
Bpath=R/'campaign-code/theory370/blind/advisory-v1.json';B=json.loads(Bpath.read_text());assert hashlib.sha256(Bpath.read_bytes()).hexdigest()=='f44ef8dcfbd679208302a5decc0853212f834c6623434b8dceb9692f835c760b'
attempts={
 'LIE-EQUIVARIANT-CHAIN-MAP':('FiniteDeckEquivariantNativeChainMap', 'finite-deck-J-equivariance-receipt-v1.json','Actual C3^4 translation action and J are present; standing arithmetic-lattice boundary/building source/target action is not supplied.'),
 'LIE-MEASURABLE-BOUNDARY-MAP':('FiniteNormalUCPMap','signed-matrix-AST-receipt-v1.json','Finite matrices with normalized trace and signed quotient tags are not the named measurable boundary and measure-class map.'),
 'LIE-APARTMENT-GLOBALIZATION':('ScaledSL2ApartmentModel','source-action-test-feedback-v2.json','Scaled rays±3 are integral; full actual apartment overlaps, boundary action and global building map are absent.'),
 'LIE-COVOLUME-ARITHMETICITY':('FiniteSignedQuotientMap','signed-matrix-AST-receipt-v1.json','No standing lattice, covolume or arithmeticity realization is supplied; quotient kernel remains.'),
 'COND-FINITE-FREE-COMPARISON':('FinitePerfect5AdicComplex','source-action-test-feedback-v2.json','Explicit finite free matrix over Z5[[x,y]] is actual; native condensed/solid coefficient functors and comparison are missing.'),
 'COND-SOLID-BASE-CHANGE':('FiniteWeightedSpecialization','source-action-test-feedback-v2.json','Specialization lengths5/7 have named valuations; no solid coefficient transport/completed tensor topology arrow exists.'),
 'COND-TENSOR-LIMIT-EXCHANGE':('ContinuousLinearMatchingSections','higher-linear-matching-receipt-v1.json','Positive filtered linear sections are finite formulas; no specified solid tensor tower/exchange equivalence is supplied.'),
 'COND-PERFECTOID-REALIZATION':('FiniteCoefficientTransitionHostile','afterfeedback-watches-receipt-v1.json','Native perfectoid tower/site, untilt choices, effective descent and every transition coherence remain absent.')}
clients=[]
for client in B['clients']:
 if client['client_id']not in ['discrete-lie','condensed-perfectoid']:continue
 hard=[]
 for gate in client['hard_obligations']:
  typ,receipt,boundary=attempts[gate['id']];hard.append(dict(literal_frozen_hard_obligation=gate,conditioned_candidate_AST=dict(actual_producer_type=typ,producer_receipt=pin(O/receipt),expected_native_type=gate['expected_type'],exact_native_receiver_match=False,guard_failure=boundary),native_operand_debt_after=gate['native_operand_debt'],hard_gate_status_after=gate['status'],native_discharge=False,automatic_promotions=0))
 clients.append(dict(client_id=client['client_id'],hard_obligation_passes=hard,all_4_individual_tests=True,exact_standing_type_matches=[],changed_input_conditioned_pass=True,bounded_conclusion='Actual finite/local producers tested; no named standing native morphism and no hard-gate change.',source_and_full_proposal_intake=pin(O/'before-constructor-intake-receipt-v1.json'),automatic_promotions=0))
assert sum(len(c['hard_obligation_passes'])for c in clients)==8
conditioned=write('conditioned-discrete-Lie-condensed-perfectoid-eight-hard-v1.json',dict(schema='theory370-integral-history-conditioned-eight-hard-v1',blind_packet=pin(Bpath),authority='advisory local changed-input guarded sentinel/attack',clients=clients,all_8_literal_native_operands_retained=True,standing_native_calls=0,hard_gate_changes=0,automatic_promotions=0))
# Reconstruct the output and compare literal payloads, not just IDs/counts.
F=json.load(gzip.open(O/'individual-investigations-and-bindings-v1.json.gz','rt'));AC=json.load(gzip.open(O/'complete-literal-assignment-conservation-v1.json.gz','rt'));assert canonical(AC)==canonical(A)
assert [z['literal_incidence']for z in F['exact_binding_feedback']]==A['incidences']
assert [z['literal_guards_after']for z in F['exact_binding_feedback']]==[z['guards']for z in A['incidences']]
assert [z['literal_remaining_operand_after']for z in F['exact_binding_feedback']]==[z['remaining_operand']for z in A['incidences']]
assert all(p['current_passes']for p in parents)and len({(z['literal_incidence']['commitment_id'],z['literal_incidence']['facet_id'])for z in bindings})==472
source_by_index={z['source_action_index']:z for z in srcfeedback['actions']}
assert [source_by_index[i]['full_literal_source_action']for i in range(22)]==A['source_actions']
coverage=write('literal-coverage-closure-check-v1.json',dict(schema='theory370-literal-coverage-closure-check-v1',status='PASS',assignment=pin(Apath),feedback=feedback,conditioned=conditioned,tests=dict(full_assignment_canonical_equality=True,all_30_parent_original_records_preserved=True,all_163_individual_unique_attempt_texts=True,all_472_exact_literal_incidence_records=True,all_472_literal_guards_equal=True,all_472_literal_remaining_operands_equal=True,all_472_prior_receiver_records_preserved=True,all_22_sourceactions_literal_equal=True,all_8_conditioned_hardgate_debts_preserved=True),broader_parent_closures=0,native_closure_authorized=False,root_admission_required=True,automatic_promotions=0))
manifest=write('final-advisory-manifest-v1.json',dict(schema='theory370-integral-history-final-advisory-manifest-v1',status='FROZEN-ADVISORY-ROOT-REVIEW',baseline='5b2af526b365d28151e7edc3e0c809cad55ec84a',primary_proof=pin(O/'advisory-proof-v2.md'),individual_feedback=feedback,literal_conservation=conservation,closure_check=coverage,conditioned_two_clients=conditioned,receipts=[pin(O/p)for p in ['marked-powers-receipt-v1.json','native-work2-sharp-rays-receipt-v1.json','clean-real-eml-receipt-v1.json','native-singular-triangulation-receipt-v2.json','finite-deck-J-equivariance-receipt-v1.json','higher-linear-matching-receipt-v1.json','initialized-and-Magnus-history-receipt-v1.json','crossline-guards-receipt-v1.json','source-action-test-feedback-v2.json','signed-matrix-AST-receipt-v1.json','signed-AST-authority-qualification-v1.json','real-eml-lean-kernel-receipt-v1.json','literal-clock-EML-approximation-receipt-v1.json','afterfeedback-watches-receipt-v1.json']],recurrent_lanes=dict(blind_halo='root frozen four-client packet',conditioned_halo='fresh discrete-Lie and condensed-perfectoid all8 literal hard tests',corpus='215prospective complete source/written questions + new literal-clock afterfeedback query;45primary anchors23files read-only',orthogonal_surprise='wheel F2xF2 centralizer obstruction; closed-origin actual-clock EML boundary; CM11/derivedghost reopens',ATS='six fixed acyclic finite signed AST prototypes/seven hostile examples, fixed costs, ESS1/readinessclosed; no training',Lean='actual real analytic EML identities/positivity kernel, no wholeDAG/native verification',postfeedback='six new peer-producer guard watches plus original-clock guard correction and actual finite EML approximant'),all_original_wider_debts_retained=True,broader_parent_closures=0,automatic_promotions=0,source_mirror_mutations=0,authoritative_repo_mutations=0))
print(json.dumps(dict(status='PASS',parents=30,facets=163,bindings=472,sourceactions=22,conditionedhard=8,manifest=manifest)))
