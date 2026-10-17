"""Assemble candidate mathematical records and exact continuity joins; no promotion."""
from pathlib import Path
import json,gzip,hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def read(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ref(p,j):return dict(manifest=pin(p),json_pointer=j,full_record_preserved=True)
def save(n,x):
 p=D/n;raw=(json.dumps(x,indent=2)+'\n').encode();p.write_bytes(gzip.compress(raw,mtime=0)if p.suffix=='.gz'else raw)
V=read('campaign-code/theory431/opening-engineering/projection-v1/root-view-v1.json')
from record_specs_v1 import SPECS,COMMON
specs=SPECS;common=COMMON
records=[]
for key,ords,receiver,statement,evidence,code,proof,guards,residual,nexttest in specs:
 records.append(dict(id='t431-root-'+key,mathematical_family=key,consumed_test_ordinals=ords,actual_receiver=receiver,statement=statement,construction=statement,record_kind='guarded-computational-lead'if 'Frobenius'in key else'scoped-result',authority_class='candidate-receiver-local-written-and-exact-computational',evidence=[pin((D/p).resolve())for p in evidence],code=[pin((D/p).resolve())for p in code],proof=pin(D/proof),guards=guards+common,remaining_operand=residual,next_exact_test=nexttest,full_parent_closed=False,broader_parent_closed=False,full_original_predicate_closed=False,semantic_executable=False,native_ports=0,native_composable=False,automatic_promotions=0,root_adjudicated=False))
save('proposed-records-v1.json',dict(schema='Theory431RootDistinctCandidates-v1',records=records,automatic_promotions=0))
rp=D/'proposed-records-v1.json';tests=[]
for t in V['tests']:
 o=t['ordinal'];inds=[i for i,r in enumerate(records)if o in r['consumed_test_ordinals']]
 tests.append(dict(t,substantive_current_pass=[ref(rp,'/records/'+str(i))for i in inds],changed_result=' '.join(records[i]['statement']for i in inds),remaining_operand=' '.join(records[i]['remaining_operand']for i in inds),next_exact_test=' '.join(records[i]['next_exact_test']for i in inds),original_question_completion_retained=True,original_compound_predicate_executed=False,full_parent_closed=False,automatic_promotions=0))
save('per-test-results-v1.json',dict(schema='Theory431RootCompleteTests-v1',tests=tests,automatic_promotions=0))
oldfamilies=read('campaign-code/theory430/root/interface-family-probes-v1.json')['families']
comparisons=['The exact512plane Smith form exposes8/64 integral pairing obstructions and finiteHaar non-unimodularity. It supplies neither original24/Pham nor ambient saturation. Peer actual theta descent, octic union, A-infinity cochain and marked CM3 transfers preserve their own receivers; H1,H3 and H4 remain distinct.', 'ActualC49 now has a full3torsion SL2F3 cover and an unramifiedQ8 quotient in the oldtower, with a concrete route to originalquaternion marking. DGR has explicit degree3 elliptic maps and a source-conditioned fullgraded ring; analytictrace supplies actualPrym transfer. CM15 has an algebraic donor projector but zero middleHodge piece and index2 residual. None silently supplies the originalfull98, DGRsurface coordinates or nonplaneCM coefficients.', 'PrimaryDGR flex/3torsion, Milne torsion/CM, regularity and old linear-cycle cup mechanisms execute on named receivers. Biroth specialization warning is a comparison-only guard. Source identities, actual readwindows and exact inherited consumer hypotheses remain retained; sourceproximity never promotes them.', 'DGR exactmap-to-period composition executes three positives, two usefulpartials, eight hostiles, an actual equal2-checker directbaseline, frozen430temporal andCM15whole-lineage refusal. Onefamily andzero training samples remain; nativeSource and learnedgeneralization are not asserted.']
frows=[dict(id=f['id'],changed_producer_comparison=comparisons[i],historical_interface=ref('campaign-code/theory430/root/interface-family-probes-v1.json','/families/'+str(i)),original_full_predicate_executed=False,registered_missing_producer='All literal original completions and absent comparisons retained',automatic_promotions=0)for i,f in enumerate(oldfamilies)]
save('interface-family-probes-v1.json',dict(schema='Theory431RootInterfaceInvestigations-v1',families=frows,automatic_promotions=0))
overlay=read('campaign-code/theory425/review-continuity-semantic/all2272-literal-applicability-overlay-v3.json')['rows'];byid={(r['commitment_id'],r['facet_id']):r for r in overlay};fi={r['id']:i for i,r in enumerate(frows)}
literal=[]
for r in V['literal_obligations']:
 old=byid[(r['commitment_id'],r['facet_id'])];literal.append(dict(**r,binding_index=old['historical_binding_index'],changed_producer_applicability=ref(D/'interface-family-probes-v1.json','/families/'+str(fi[old['interface_family']])),registered_missing_producer_obligation=r['facet_id'],all_original_questions_and_completions_retained=True,original_full_predicate_executed=False,full_parent_closed=False,independent_execution_credit=0,automatic_promotions=0))
save('literal-results-v1.json',dict(schema='Theory431RootLiteralApplicability-v1',rows=literal,automatic_promotions=0))
for kind,key,idfield in [('source','current_source_consumers','source_id'),('discovery','current_discovery_consumers','discovery_id'),('discussion','current_discussion_consumers','persistent_question_id')]:
 rows=[]
 for r in V[key]:
  o=r['consumer_test_ordinal'];completed=kind=='discovery'and r.get('question_closed',False)
  rows.append(dict(identity=r[idfield],consumer_test_ordinal=o,exact_inherited_consumer=r,actual_current_consumer_pass=ref(D/'per-test-results-v1.json','/tests/'+str(V['ordinals'].index(o))),question_closed=completed,scoped_completion_preserved=r.get('scoped_completion')if completed else None,completed_operand_replayed=False,original_source_action_executed=False,independent_execution_credit=0,automatic_promotions=0))
 save(kind+'-consumer-results-v1.json',dict(schema='Theory431RootConsumerPass-v1',rows=rows,automatic_promotions=0))
questions=[dict(id=r['id']+'-next',question=r['next_exact_test'],tests=r['consumed_test_ordinals'],producer=ref(rp,'/records/'+str(i)),question_closed=False,automatic_promotions=0)for i,r in enumerate(records)]
extras=[{'id': 't431-CM15-realized-tensor-comparison', 'question': 'Compare the realizedrank8 squared-character donor tensor with the CM15 symmetric-square factor by an actual algebraic correspondence; retain zero middleHodgepiece, index2, orderminus60/minus15 and open-topology distinctions.', 'tests': [17, 38, 60, 68, 83, 88, 89], 'producer_index': 4}, {'id': 't431-C49-geometric-Q8-original-marking', 'question': 'Lift old V4 radical signchanges to explicitQ8 generators onC49, compute geometric98matrices, and compare the originalquaternion representation, polarization and periods without choosing a rank4 summand from charactercounts alone.', 'tests': [17, 38, 60, 68, 83, 88, 89], 'producer_index': 2}, {'id': 't431-DGR-Prym-to-surface-compiler', 'question': 'Use the explicit degree3 maps, exact cross-tracePrym basis and complete gradedring to construct the actual original-to-DGR surfacecoordinates and O(D)polarization comparison.', 'tests': [38, 60, 68, 83, 87, 88, 89], 'producer_index': 0}]
for x in extras:
 i=x.pop("producer_index");questions.append(dict(x,producer=ref(rp,"/records/"+str(i)),question_closed=False,automatic_promotions=0))
save('new-discovery-questions-v1.json',dict(schema='Theory431RootDiscoveryQuestions-v1',questions=questions,automatic_promotions=0))
save('coverage-v1.json',dict(schema='Theory431RootCoverage-v1',ordinals=V['ordinals'],tests=len(tests),literal_bindings=len(literal),interface_families=len(frows),distinct_records=len(records),discovery_consumers=len(V['current_discovery_consumers']),source_consumers=len(V['current_source_consumers']),discussion_consumers=len(V['current_discussion_consumers']),completed_operands_preserved=V['completed_scoped_operands'],automatic_promotions=0))
print(json.dumps(dict(status='CANDIDATE-PACKET',records=len(records),tests=len(tests),literal=len(literal),questions=len(questions))))
