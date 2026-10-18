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
V=read('campaign-code/theory432/opening-engineering/projection-v1/root-view-v1.json')
from record_specs_v1 import SPECS,COMMON
specs=SPECS;common=COMMON
records=[]
for key,ords,receiver,statement,evidence,code,proof,guards,residual,nexttest in specs:
 records.append(dict(id='t432-root-'+key,mathematical_family=key,consumed_test_ordinals=ords,actual_receiver=receiver,statement=statement,construction=statement,record_kind='guarded-computational-lead'if 'Frobenius'in key else'scoped-result',authority_class='candidate-receiver-local-written-and-exact-computational',evidence=[pin((D/p).resolve())for p in evidence],code=[pin((D/p).resolve())for p in code],proof=pin(D/proof),guards=guards+common,remaining_operand=residual,next_exact_test=nexttest,full_parent_closed=False,broader_parent_closed=False,full_original_predicate_closed=False,semantic_executable=False,native_ports=0,native_composable=False,automatic_promotions=0,root_adjudicated=False))
save('proposed-records-v1.json',dict(schema='Theory432RootDistinctCandidates-v1',records=records,automatic_promotions=0))
rp=D/'proposed-records-v1.json';tests=[]
for t in V['tests']:
 o=t['ordinal'];inds=[i for i,r in enumerate(records)if o in r['consumed_test_ordinals']]
 tests.append(dict(t,substantive_current_pass=[ref(rp,'/records/'+str(i))for i in inds],changed_result=' '.join(records[i]['statement']for i in inds),remaining_operand=' '.join(records[i]['remaining_operand']for i in inds),next_exact_test=' '.join(records[i]['next_exact_test']for i in inds),original_question_completion_retained=True,original_compound_predicate_executed=False,full_parent_closed=False,automatic_promotions=0))
save('per-test-results-v1.json',dict(schema='Theory432RootCompleteTests-v1',tests=tests,automatic_promotions=0))
oldfamilies=read('campaign-code/theory431/root/interface-family-probes-v1.json')['families']
comparisons=[
'The source geometric primitive embedding and full Pham inverse now supply actual rank344 fixed-plane saturation and an integral signature-to-equations map. The old coefficient Gram discriminant remains. The original24 map, other645 nonplane Hodge orbits, all-pairing saturation and full geometric cochain comparison remain; Gysin orientation and A2 are separately qualified peer producers.',
'Actual C49 now has literal quaternion deck functions and a full144 Galois cover with branch data. The exact order-minus60 J graph replaces an abstract CM donor endomorphism, while h22zero and character index2 persist. Peer DGR canonical quotient/divisor comparison advances actual surface and GU marking, not its six projective coordinate functions or every original client map.',
'Degtyarev–Shimada geometric intersection and primitivity are applied to the exact signed octic through a literal coordinate adapter. Milne elliptic endomorphism/period mechanisms support an exact degree15 donor graph. The searched central-lift mapping-class argument is comparison-only; its own surface hypotheses are not imported. Every consumer retains its original receiver and missing producer.',
'The actual full Pham inverse, shared geometric plane labels and old pairing checker give a two-child route with integral equation retention, useful budget/effectivity partials, whole-lineage and temporal refusals, and an actual equal-budget direct baseline. All variants are one family with zero training samples; no source AST or missing marking is fabricated.']
frows=[dict(id=f['id'],changed_producer_comparison=comparisons[i],historical_interface=ref('campaign-code/theory431/root/interface-family-probes-v1.json','/families/'+str(i)),original_full_predicate_executed=False,registered_missing_producer='All literal original completions and absent comparisons retained',automatic_promotions=0)for i,f in enumerate(oldfamilies)]
save('interface-family-probes-v1.json',dict(schema='Theory432RootInterfaceInvestigations-v1',families=frows,automatic_promotions=0))
overlay=read('campaign-code/theory425/review-continuity-semantic/all2272-literal-applicability-overlay-v3.json')['rows'];byid={(r['commitment_id'],r['facet_id']):r for r in overlay};fi={r['id']:i for i,r in enumerate(frows)}
literal=[]
for r in V['literal_obligations']:
 old=byid[(r['commitment_id'],r['facet_id'])];literal.append(dict(**r,binding_index=old['historical_binding_index'],changed_producer_applicability=ref(D/'interface-family-probes-v1.json','/families/'+str(fi[old['interface_family']])),registered_missing_producer_obligation=r['facet_id'],all_original_questions_and_completions_retained=True,original_full_predicate_executed=False,full_parent_closed=False,independent_execution_credit=0,automatic_promotions=0))
save('literal-results-v1.json',dict(schema='Theory432RootLiteralApplicability-v1',rows=literal,automatic_promotions=0))
for kind,key,idfield in [('source','current_source_consumers','source_id'),('discovery','current_discovery_consumers','discovery_id'),('discussion','current_discussion_consumers','persistent_question_id')]:
 rows=[]
 for r in V[key]:
  o=r['consumer_test_ordinal'];completed=kind=='discovery'and r.get('question_closed',False)
  rows.append(dict(identity=r[idfield],consumer_test_ordinal=o,exact_inherited_consumer=r,actual_current_consumer_pass=ref(D/'per-test-results-v1.json','/tests/'+str(V['ordinals'].index(o))),question_closed=completed,scoped_completion_preserved=r.get('scoped_completion')if completed else None,completed_operand_replayed=False,original_source_action_executed=False,independent_execution_credit=0,automatic_promotions=0))
 save(kind+'-consumer-results-v1.json',dict(schema='Theory432RootConsumerPass-v1',rows=rows,automatic_promotions=0))
questions=[dict(id=r['id']+'-next',question=r['next_exact_test'],tests=r['consumed_test_ordinals'],producer=ref(rp,'/records/'+str(i)),question_closed=False,automatic_promotions=0)for i,r in enumerate(records)]
extras=[
{'id':'t432-CM15-explicit-donor-graph-target-comparison','question':'Use the actual degree15 order-minus60 CM graph in the four-donor projector and construct a genuine algebraic comparison to the CM15 squared-character factor. Preserve the primitive target, original open topology and index2 obligations.','tests':[17,38,60,68,83,88,89],'producer_index':3},
{'id':'t432-C49-full144-original-integral-marking','question':'Compute the literal144 function actions on the original98 integral ribbon cycles, including the Q8 and freephi quotients, and compare the original Work2 quaternion polarization and periods.','tests':[17,38,60,68,83,88,89],'producer_index':2},
{'id':'t432-Pham-original24-and-nonplane-extension','question':'Supply an actual original24-to-Pham marked comparison and extend equation reconstruction to a nonplane class with a verified equation producer, using the645 nonplane orbit census without assuming any individual surface coefficient is nonzero.','tests':[77,79,88],'producer_index':0}]

for x in extras:
 i=x.pop("producer_index");questions.append(dict(x,producer=ref(rp,"/records/"+str(i)),question_closed=False,automatic_promotions=0))
save('new-discovery-questions-v1.json',dict(schema='Theory432RootDiscoveryQuestions-v1',questions=questions,automatic_promotions=0))
save('coverage-v1.json',dict(schema='Theory432RootCoverage-v1',ordinals=V['ordinals'],tests=len(tests),literal_bindings=len(literal),interface_families=len(frows),distinct_records=len(records),discovery_consumers=len(V['current_discovery_consumers']),source_consumers=len(V['current_source_consumers']),discussion_consumers=len(V['current_discussion_consumers']),completed_operands_preserved=V['completed_scoped_operands'],automatic_promotions=0))
print(json.dumps(dict(status='CANDIDATE-PACKET',records=len(records),tests=len(tests),literal=len(literal),questions=len(questions))))
