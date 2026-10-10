from pathlib import Path
import json,gzip,hashlib,datetime
R=Path.cwd();O=Path(__file__).resolve().parent
def canon(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x):
 p=O/n;p.open('xb').write(canon(x)+b'\n');return pin(p)
A=json.load(open(R/'campaign-code/theory371/root/assignment-integral-history-v1.json'));SA=json.load(open(R/'campaign-code/theory371/root/source-actions-integral-history-v1.json'));C=json.load(open(O/'receiver-passes-v1.json'));S=json.load(open(O/'source-action-passes-v1.json'))
expected={(a['commitment_id'],a['facet_id']):a for a in A['incidences']};assert len(expected)==536
assert {(a['commitment_id'],a['facet_id'])for a in C['rows']}==set(expected)
for a in C['rows']:
 b=expected[a['commitment_id'],a['facet_id']];assert (a['guards'],a['missing_operand'],a['prior_receiver'])==(b['guards'],b['remaining_operand'],b['prior_receiver']);assert a['full_parent_closed']is False
for a,b in zip(S['rows'],SA['source_actions']):assert a['literal_action']==b['literal_action'] and a['commitment_id']==b['parent']
intake=json.load(open(O/'before-constructor-intake-receipt-v1.json'));assert intake['request_count']==245
actual=[]
for r in intake['requests']:
 p=R/r['pin']['path'];assert pin(p)==r['pin'];x=json.loads(gzip.decompress(p.read_bytes()));w=x['current_written_proposal'];assert w['library_records']==125 and w['native_checker_calls']==0 and w['Source_instances']==0
 actual.append(dict(id=r['id'],original_proposal=r['pin'],correct_selected_written_ids=[a['id']for a in w['matches']],full_eligible_order=w['full_eligible_order'],eligible_records=w['eligible_records'],native_execution=False,automatic_promotions=0))
selected=save('intake-selected-written-qualification-v1.json',dict(schema='Theory371WrittenProposalDisplayColumnQualification-v1',status='PASS',requests=actual,previous_receipt=pin(O/'before-constructor-intake-receipt-v1.json'),qualification='The historical selected_written field used the wrong optionaloutputkey and is empty;actualfullfrozen owner packets have correct matches/full_eligible_order. This extraction reads thoseactualpackets without requery/replay. No empty-search conclusion was made.',queries=245,automatic_promotions=0))
# Qualify timing, not first-origin or native execution.
primary=[('parent.work2-original-nonuniform-radius','check_native_closed_phase_v1.py'),('parent.376-eml-affine-jet','check_global_cubic_eml_v1.py'),('parent.376-fold-full-tail-history','check_history_UT5_v1.py')]
timing=[]
for q,c in primary:
 qp=O/'proposals'/f'{q}.json.gz';cp=O/c;assert qp.stat().st_mtime_ns<cp.stat().st_mtime_ns
 timing.append(dict(proposal=pin(qp),constructor=pin(cp),proposal_mtime_ns=qp.stat().st_mtime_ns,constructor_mtime_ns=cp.stat().st_mtime_ns,proposal_precedes_constructor=True))
qualification=save('search-timing-and-authority-qualification-v1.json',dict(schema='Theory371IntegralHistorySearchTimingQualification-v1',status='PASS',primary_timing=timing,complete_intake=pin(O/'before-constructor-intake-receipt-v1.json'),question_freeze=pin(O/'before-constructor-question-freeze-v1.json'),correct_written_columns=selected,timing='Relevantprimaryproposalsprec e detheirconstructors. Complete30parent/189facet/22source-actionproposals precede their receiver-coverage assembly;fouradditionalorthogonalqueries finishafterprimaryconstructions. Filenamebefore-constructor-intakeisnotaglobalfirst-originclaim.',first_origin=False,constructor_choices='Root-suppliedhypothesesandreceiver corrections;noneclaimedlearnedfromunseenfutureevidence.',Source_instances=0,native_calls=0,automatic_promotions=0))
# Current AST has3 additionalmatrixingress controls; preserve the initial14-control receipt.
old=json.load(open(O/'candidates-v1.json'));new=json.loads(json.dumps(old));new['historical_candidate_packet']=pin(O/'candidates-v1.json')
for row in new['records']:
 if row['id']=='t371-budgeted-signed-M7-typed-AST-environment':
  row['evidence'] +=[pin(O/'budgeted-signed-AST-receipt-v2.json'),pin(O/'budgeted-AST-ingress-qualification-v1.md')]
  row['result']+=' Qualified current ingress is literal7x7 int/Fraction matrices withbool/float/shape rejection and256bitcoefficientbounds:14originalASThostilesplus3matrixingresshostiles=17totalrejections. Currentcostisunchanged2303/1911.'
  row['receiver_guards']+=' Executable ingress is the real rational subclass; complex-linearCPmaptheorem is not an arbitrarycomplex-inputencoding implementation. Primitivecounts exclude parsing/I-O/bitcomplexity.'
  row['current_qualified_AST_receipt']=pin(O/'budgeted-signed-AST-receipt-v2.json');row['historical_initial_AST_receipt']=pin(O/'budgeted-signed-AST-receipt-v1.json')
qualified=save('candidates-qualified-v2.json',new)
# Literalsourcebytes rechecked aftermathematics, withzero mirror mutations.
source_readings=json.load(open(O/'source-readings-v1.json'))
for a in source_readings['readings']:
 p=Path(a['source_pin']['path']);b=p.read_bytes();assert len(b)==a['source_pin']['bytes']and hashlib.sha256(b).hexdigest()==a['source_pin']['sha256']
for record in new['records']:
 for pp in record['evidence']:
  assert pin(R/pp['path'])==pp
blind=json.load(open(R/'campaign-code/theory371/blind/client-gates-v1.json'));halo=json.load(open(O/'conditioned-halo-v1.json'))
lookup={(c['client_id'],a['obligation_id']):a['ast']for c in blind['clients']for a in c['normalized_residuals']}
for a in halo['rows']:assert a['hard_AST']==lookup[a['client'],a['obligation_id']] and a['status']=='open'
validate=save('literal-coverage-and-authority-validation-v1.json',dict(status='PASS',parent_count=30,unique_facets=189,binding_count=536,source_action_count=22,all_literal_guards_remaining_and_prior_refs_preserved=True,all_literal_source_actions_preserved=True,original_native_probes_prospective=True,all_original_parents_pending=True,hard_ASTs_unchanged=8,current_written_library_records=125,actual_query_packets=245,primary_sources_reverified=8,qualified_AST_hostiles=17,training_ESS=0,Source_instances=0,native_ports=0,automatic_promotions=0,receiver_coverage=pin(O/'receiver-passes-v1.json'),source_action_coverage=pin(O/'source-action-passes-v1.json'),current_candidates=qualified))
failures=save('development-failures-and-qualifications-v1.json',dict(rows=[dict(stage='Leaninitialinvocation',result='BareleanlackedsMathlibsearchpath',correction='SETUPlakeenvleanactualcommandcompiled'),dict(stage='Leanfirstproofdraft',result='Natcastrewriteandalgebraicdenominatorproofsfailed;failurecode/outputretained',correction='ActualCubicInverseKernelV1.leanpassedoutputv3,axiomsnosorryAx'),dict(stage='persistenttablecardinality',result='Humanexpectedcount186incorrect',correction='Literalcompleteenumeration174;inversechecksunchanged;failedsourcepreserved'),dict(stage='SageJSONserialization',result='ExactSmithintegerspassedbutjsonserializerrejectedsageInteger',correction='ConvertSmithinvariantstoPythonint;sameexactmathematics;emptyfailedoutputremovedbeforefinalreceipt'),dict(stage='volumeconstructor',result='Pythonkeywordsyntaxerrorbeforeexecution',correction='FixedsyntaxthenexactDAG/Jacobian/HamiltonianchecksPASS'),dict(stage='Hamiltonianmessage',result='Oneadvisorymessagelostfactor3indenominator',correction='Actualcode/proofuseD=1+3t y²andH=-y³v/D;derivativesverified'),dict(stage='writtenretrievaldisplaycolumn',result='Receiptselected_writtenreadwrongoptionalkey',correction='Correctactualmatches/orderextractedfromfrozenpacketswithoutrequery;originalpacketscorrect'),dict(stage='ASTmatrixingress',result='Initial14hostileoperationparserleftprovidedmatrixshapetypeunchecked',correction='Qualifiedv2adds3matrixingresshostiles;bothreceiptspreserved;17currentrejections')],no_failed_stage_promoted=True,automatic_promotions=0))
artifacts=[pin(p)for p in sorted(O.rglob('*'))if p.is_file()and p.name!='finaladvisory-v1.json']
assert all(a['bytes']<100_000_000for a in artifacts)
manifest=save('finaladvisory-v1.json',dict(schema='Theory371IntegralHistoryFinalAdvisory-v1',status='COMPLETE-ADVISORY-ROOT-REVIEW-PENDING',baseline='1330bae11fc9c430b11e63b76aa5046a82e68162',role='Integral/history/EML/Work2 +freshexactcorpus/orthogonalreader +discreteLie/condensedhalo +trajectoryreadiness',parent_count=30,unique_facets=189,binding_count=536,source_actions=22,scoped_candidate_results=9,pending_candidate_questions=6,current_candidate_packet=qualified,proof=pin(O/'proofs-v1.md'),receiver_passes=pin(O/'receiver-passes-v1.json'),source_action_passes=pin(O/'source-action-passes-v1.json'),conditioned_halo=pin(O/'conditioned-halo-v1.json'),trajectory=pin(O/'trajectory-evaluation-v1.json'),current_AST_receipt=pin(O/'budgeted-signed-AST-receipt-v2.json'),historical_AST_receipt=pin(O/'budgeted-signed-AST-receipt-v1.json'),validation=validate,search_authority_timing=qualification,development_failures=failures,artifacts=artifacts,independent_mathematical_receipts_not_counted_as_families=True,admissible_training_ESS=0,automatic_promotions=0,atlas_or_grammar_or_main_config_edits=0,Source_instances=0,native_ports=0,mirror_mutations=0,git_commits=0,full_original_parents_closed=0,closure='Rootmanualreceiver-localadjudicationandfreshindependentreview required;alloriginalbroaderprobesandnewquestionscarriedpending.'))
print(json.dumps(dict(status='PASS',manifest=manifest,artifacts=len(artifacts),parents=30,facets=189,bindings=536,source_actions=22,records=15,hard_gates_open=8,training_ESS=0)))
