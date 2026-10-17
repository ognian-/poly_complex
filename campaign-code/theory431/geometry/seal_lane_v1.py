from pathlib import Path
from functools import lru_cache
import json,gzip,hashlib
D=Path(__file__).parent
@lru_cache(None)
def read(p):
 p=Path(p);return json.load(gzip.open(p,'rt')if p.suffix=='.gz'else open(p))
@lru_cache(None)
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
C=read(D/'continuity-coverage-v1.json');keys=['tests','literal_bindings','source_consumers','discovery_consumers','current_discussion_consumers','completed_operands','current_qualifications','active_pending_discovery_questions'];assert [C[k]for k in keys]==[26,1028,863,3212,38,184,988,611]
F=read(D/'family-results-v1.json');assert len(F['families'])==14 and sum(x['independent_execution_credit']for x in F['families'].values())==12
assert all(x['id']=='t431-geometry-'+k and x['actual_receiver']and x['original_receiver']['full_original_tests']for k,x in F['families'].items())
theta=read(D/'theta-actual-descent-output-v1.json');assert theta['status'].startswith('PASS')and len(theta['all81_final_products'])==81 and theta['original_linearization_supplied']and not theta['analytic_algebraic_conversion_supplied']
assert read(D/'theta-positive-cli-v1.json')['source_invariant_dimension']==9 and read(D/'theta-changed-cli-v1.json')['source_invariant_dimension']==36
cli=read(D/'public-cli-validation-v1.json');assert len(cli['rows'])==6 and sum(r['status']=='PASS'for r in cli['rows'])==2
for p,h in read(D/'theta-service-dependencies-v1.json').items():assert pin(p)['sha256']==h
oc=read(D/'octic-central-output-v1.json');assert oc['status']=='PASS'and len(oc['rows'])==4 and oc['stabilizer_subgroup_order']==1024 and len(oc['Hodge22_characters_allowed_by_subgroup'])==14
assert all(r['scheme_union_equal']and r['degree']==128 and r['plus_minus_torus_intersection_affine_dimension']<3 and max(r['torus_singular_affine_dimensions'])<3 for r in oc['rows'])
assert read(D/'cm11-graph-language-output-v1.json')['nonzero_unramified_symbol_in_this_language']is False
assert read(D/'cm19-divisor-hodge-output-v1.json')['divisor_product_rank']==36
assert read(D/'cm15-maximal-order-output-v1.json')['degree']==16 and read(D/'cm15-maximal-order-output-v1.json')['character_index2_unchanged']
assert read(D/'sameW-doublepoint-cech-output-v1.json')['ordered_cross_Ext2_generators']==16 and not read(D/'sameW-doublepoint-cech-output-v1.json')['all16_global_trace_evaluated']
mi=read(D/'mixed-all-components-output-v1.json');assert [mi[k]for k in ['components','columns','rank_lower_bound','kernel_upper_bound']]==[128,151552,128056,23496]
with gzip.open(D/'mixed-all-component-bounds-v1.jsonl.gz','rt')as f:mr=[json.loads(x)for x in f]
assert len(mr)==128 and [x['component']for x in mr]==list(range(128)) and sum(x['columns']for x in mr)==151552
assert read(D/'support-mixed-conic-output-v1.json')['unit_ideal']and read(D/'support-mixed-conic-output-v1.json')['new_supports_completed']==0
assert all(len(r['complete_fibers'])==4 for r in read(D/'conic-fiber-components-output-v1.json')['rows'])
assert read(D/'cubic-generic-blowup-output-v1.json')['all_seven_parameter_specializations_same_limit']
assert [x['consumer_test_ordinal']for x in read(D/'CM15-supplement-consumer-passes-v1.json')['rows']]==[17,68]
Q=read(D/'new-persistent-questions-v1.json');assert len(Q['rows'])==14 and all(r['status']=='pending'and r['consumer_test_ordinals']for r in Q['rows']);assert(Q['global_completed_questions_preserved'],Q['global_completed_consumers_preserved'])==(3,8)
S=read(D/'source-execution-manifest-v1.json');assert len(S['rows'])==10 and sum(r['actual_execution']for r in S['rows'])==8 and all(type(r['actual_execution'])is bool for r in S['rows'])
for name,count in [('per-test-passes-v1.json.gz',26),('literal-binding-passes-v1.json.gz',1028),('source-consumer-passes-v1.json.gz',863),('discovery-consumer-passes-v1.json.gz',3212),('discussion-consumer-passes-v1.json.gz',38)]:assert len(read(D/name)['rows'])==count
assert len(read(D/'original46-applicability-v1.json')['rows'])==46
np=0
def checkpins(x):
 global np
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():
   pp=pin(x['path']);assert all(pp[k]==x[k]for k in ['path','bytes','sha256']),x['path'];np+=1
  else:
   for v in x.values():checkpins(v)
 elif isinstance(x,list):
  for v in x:checkpins(v)
for name in ['family-results-v1.json','proposed-records-v1.json','source-execution-manifest-v1.json','service-proposals-v1.json','question-proposal-probe-feedback-v1.json','CM15-supplement-consumer-passes-v1.json','new-persistent-questions-v1.json','conditioned-four-client-receipts-v1.json','trajectory-family-export-v1.json']:checkpins(read(D/name))
for r in C['resolved_references']:
 x=read(r['path'])
 for a in r['json_pointer'].split('/')[1:]:
  a=a.replace('~1','/').replace('~0','~');x=x[int(a)]if isinstance(x,list)else x[a]
 assert hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()==r['body_sha256']
save('validation-v1.json',dict(schema='Theory431GeometryValidation-v1',status='PASS',coverage=pin(D/'continuity-coverage-v1.json'),fresh_pins_checked=np,exact_opening_references_checked=len(C['resolved_references']),all14_families_have_actual_and_original_receivers=True,actual_source_execution_booleans=True,public_service_validation=pin(D/'public-cli-validation-v1.json'),all_original_predicates_preserved=True,global_completed_lifecycle_preserved=[3,8],full_parent_closures=0,automatic_promotions=0))
exclude=['advisory-packet-v1.json','sealed-manifest-v1.json','seal-run-v1.log']
files=sorted(p for p in D.rglob('*')if p.is_file()and '__pycache__'not in p.parts and p.name not in exclude);assert all(p.stat().st_size<100_000_000 for p in files)
save('sealed-manifest-v1.json',dict(schema='Theory431GeometrySealedAdvisoryFiles-v1',files=[pin(p)for p in files],all_files_under100MB=True,automatic_promotions=0))
save('advisory-packet-v1.json',dict(schema='Theory431GeometryAdvisoryPacket-v1',status='SEALED-READY-FOR-INDEPENDENT-REVIEW',baseline='f90bb7a457f4d9603c22283272645dd8ff57cb20',opening=pin('campaign-code/theory431/root/opening-completion-v1.json'),scope={k:C[k]for k in keys},shared_tests=[79,88],proposed_records=pin(D/'proposed-records-v1.json'),proofs=[pin(D/'geometry-derivations-v1.md')],coverage=pin(D/'continuity-coverage-v1.json'),sources=pin(D/'source-execution-manifest-v1.json'),effort=pin(D/'effort-ledger-v1.json'),feedback=pin(D/'question-proposal-probe-feedback-v1.json'),successors=pin(D/'new-persistent-questions-v1.json'),CM15_inherited_supplement=pin(D/'CM15-supplement-consumer-passes-v1.json'),services=pin(D/'service-proposals-v1.json'),conditioned_clients=pin(D/'conditioned-four-client-receipts-v1.json'),trajectory_export=pin(D/'trajectory-family-export-v1.json'),validation=pin(D/'validation-v1.json'),qualifications=pin(D/'append-only-guard-qualifications-v1.json'),sealed_files=pin(D/'sealed-manifest-v1.json'),distinct_family_views=14,independent_execution_families=12,duplicate_credit_guard='Moment-homotopy shares moment; prym consumes root/IH. Consumer propagation, repeated source bodies and companion receipts earn0.',strongest_results=['Actual canonical analytic cyclic9 descent, nine sections and all81 products; callable changed tensor powers.','Central octic union cycle32h2, degree128/multiplicity1,14 necessary characters and actual nonCM/excess hostiles.','Whole fixed-y graph-unit MilnorK2 language has no nonzero unramified symbol.','Explicit torsion linking and CM19 divisor products exhaust donorHodgeH4.','Actual16 local same-W Cech residues; all128 mixed bounds; CM-order degree16 isogeny distinct from character index2.','Entire seven-parameter cubic first-order chart constant; fourth actual reducible fiber in one index2 pencil.'],remaining=['Algebraic theta conversion/field descent, N/lambda and global stack.','Actual global same-object Cech d2 and all16 trace matrix.','Individual octic marked character coefficients and excess/intersection saturation.','Exact characteristiczero mixed kernels and remaining120 marked support equations.','Geometric polarized filtered lift and finite PD/Nygaard/solid map.','PrimitiveCM15 tensor/index2, originalCM19 target cycle and newCM11 regulator language.','Full98 integral C49 marking and every original broad benchmark predicate.'],automatic_promotions=0,root_adjudicated=False,root_integration_only=True,native_ports_added=0))
print('SEALED',len(files),'files;',np,'fresh pins;',len(C['resolved_references']),'exact references;26 tests;14 views/12 independent families;source estimate60percent;no broad closures')
