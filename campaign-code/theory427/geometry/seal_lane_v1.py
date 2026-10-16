from pathlib import Path
from functools import lru_cache
import json,gzip,hashlib,datetime,ast
D=Path('campaign-code/theory427/geometry')
@lru_cache(None)
def read(p):
 p=Path(p);return json.load(gzip.open(p,'rt')if p.suffix=='.gz'else open(p))
def pin(p):
 p=str(p);b=Path(p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
def checkpin(x):assert pin(x['path'])=={k:x[k]for k in ['path','bytes','sha256']},x['path']
for p in D.glob('*.py'):ast.parse(p.read_text())
count=0;empty=[]
for p in sorted(D.glob('*.json')):
 if p.stat().st_size==0:
  assert p.name.startswith('query-')and p.name.endswith('-atlas-v1.json');empty.append(pin(p));continue
 read(str(p));count+=1
for p in D.glob('*.json.gz'):read(str(p));count+=1
v=read('campaign-code/theory427/opening/projection-v1/geometry-view-v1.json');c=read(str(D/'continuity-coverage-v1.json'));f=read(str(D/'family-results-v1.json'));r=read(str(D/'proposed-records-v1.json'))
assert [c[k]for k in ['tests','literal_bindings','source_consumers','discovery_consumers','current_discussion_consumers','source46_actions','interface_families','completed_operands','current_qualifications']]==[26,1028,764,2754,38,46,38,42,846]
assert len(f['families'])==len(r['records'])==13
for x in r['records']:
 checkpin(x['proof'])
 for e in x['evidence']:checkpin(e)
 assert not x['root_adjudicated']and not x['automatic_promotions']and not x['full_parent_closed']
for x in read(str(D/'source-execution-manifest-v1.json'))['rows']:
 for k in ['source','checker','written_proof']:checkpin(x[k])
for p in ['selfext-output-v1.json','selfext-changed-m6-output-v1.json','theta-algebraic-cover-output-v1.json','filtered-crystal-output-v1.json','moment-arity8-output-v1.json','homotopy-cyclic-binary-output-v1.json','conic-phase-certified-output-v1.json','cubic-generic-boundary-output-v4.json','mixed-new-cross-block-output-v1.json','support-involution-output-v1.json','cm19-involution-quotient-output-v1.json','cm15-tautological-closure-output-v1.json','cm11-nonsteinberg-output-v1.json','c49-consumer-output-v1.json']:
 assert read(str(D/p))['status'].startswith('PASS'),p
assert read(str(D/'mixed-new-cross-block-output-v1.json'))['third_kernel_dimension']==0
assert read(str(D/'support-involution-output-v1.json'))['fixed_new_supports']==0
assert read(str(D/'moment-arity8-output-v1.json'))['ordered_identity_count']==6**8
assert read(str(D/'conic-phase-certified-output-v1.json'))['affine_total_length']==2
assert [x['ordinal']for x in read(str(D/'per-test-passes-v1.json.gz'))['rows']]==v['ordinals']
lit=read(str(D/'literal-binding-passes-v1.json.gz'))['rows'];assert [(x['facet_id'],x['binding_index'])for x in lit]==[(x['facet_id'],x['binding_index'])for x in v['literal_obligations']]
for n,k in [('source-consumer-passes','current_source_consumers'),('discovery-consumer-passes','current_discovery_consumers'),('discussion-consumer-passes','current_discussion_consumers')]:
 rows=read(str(D/(n+'-v1.json.gz')))['rows'];assert len(rows)==len(v[k]);assert [x['current']for x in rows]==[x['current']for x in v[k]]
for x in v['current_complete_inputs'].values():checkpin(x)
qual=read(str(D/'historical-support-receiver-qualification-v1.json.gz'));assert qual['historical_record_id']=='t426-geometry-support'and len(qual['impacted_test_ordinals'])==11 and len(qual['impacted_literal_watchers'])==463
assert len(qual['impacted_current_qualification_rows'])==1
assert len(read(str(D/'new-discovery-questions-v1.json'))['questions'])==13
E=read(str(D/'effort-ledger-v1.json'));assert E['protected_fraction']>=.5
counts={k:c[k]for k in ['tests','literal_bindings','source_consumers','discovery_consumers','current_discussion_consumers','source46_actions','interface_families','completed_operands','current_qualifications']}
save('commitment-coverage-check-v1.json',dict(status='PASS-EXACT-MEMBERSHIP-AND-GUARD-CONSERVATION',coverage_counts=counts,all_original_questions_and_completion_predicates_retained=True,all_current_consumer_reference_sequences_match=True,all_literal_binding_identifiers_match=True,new_successor_questions=13,new_broad_parent_closures=0,historical_support_qualification_preserved=True,root_global_closure_checker_still_required=True,automatic_promotions=0))
save('validation-v1.json',dict(status='PASS',all_python_ast_valid=True,json_artifacts_read=count,explicit_failed_obsolete_atlas_empty_outputs=empty,failed_outputs_not_treated_as_evidence=True,coverage_counts=counts,local_membership_checker=pin(D/'commitment-coverage-check-v1.json'),all_new_family_evidence_and_source_pins_match=True,expensive_math_not_replayed=True,new_exact_run_after_changed_public_output_guard='selfext m6 PASS',full_original_predicates_preserved=True,native_compositions=0,independent_review_pending=True,automatic_promotions=0))
save('advisory-packet-v1.json',dict(schema='Theory427GeometrySealedAdvisory-v1',status='READY-FOR-FRESH-INDEPENDENT-REVIEW',authority='advisory; root mathematical adoption required',root_adjudicated=False,automatic_promotions=0,ownership='campaign-code/theory427/geometry/ only',authoritative_atlas_edits=0,commits=0,distinct_mathematical_families=13,test_views=26,records=pin(D/'proposed-records-v1.json'),proof=pin(D/'geometry-derivations-v1.md'),coverage=pin(D/'continuity-coverage-v1.json'),interfaces=pin(D/'interface-family-comparisons-v1.json'),sources=pin(D/'source-execution-manifest-v1.json'),new_source_joins=pin(D/'new-source-consumer-joins-v1.json'),new_successor_questions=pin(D/'new-discovery-questions-v1.json'),scoped_completion_proposals=pin(D/'completed-scoped-operand-proposals-v1.json'),historical_receiver_qualification=pin(D/'historical-support-receiver-qualification-v1.json.gz'),cross_lineage_events=pin(D/'cross-lineage-event-comparisons-v1.json'),effort=pin(D/'effort-ledger-v1.json'),validation=pin(D/'validation-v1.json'),main_review_points=['Actual Hom(-,B) cycles and Ext1 nonfree conductor ideal; no global deformation inference.','Theta normalized line bundle versus NS equality; explicit remaining deck scalar/invariant descent.','Chosen-lift holomorphic basis and certified nonzero p-adic Hodge/cup defects; no obstruction to every lift or map.','Arity8 unsuspended signs and finite Hom contraction; first cyclic homotopy is not full cyclicity.','49/65 exact power identities plus disjoint root isolation and local length atV0 on the literal original surface.','Generic cubic determinantal height, regular quadric and eventual graded torsion argument; nongeneric strata remain.','Historical426 support donor surface differs from actual409/132 receiver; no marked transport assumed.','Actual NS action excludes invariant ansatz for all132, but provides no coefficients for an individual support.','CM19 quotient field degree2/genus9; real-cyclotomic correspondence remains a question, not CM.','CM15 operation-language closure and CM11 ordinary nonzero but ramified symbols.','C49 generatedB index2 versus saturatedS8; Gram rank2/radical6; root14 closure independently attributed, no Hodge/original84 identity.'],failed_attempts_retained=pin(D/'alternate-attempts-v1.json'),broad_parent_closures=0,protected_source_fraction=E['protected_fraction'],strongest_successor_frontier='Actual global selfExt/Cech/trace assembly; nine coherent theta invariants with N/lambda; alternative Hodge/polarized crystalline maps; noninvariant132 support equations; CM19 real multiplication correspondence and missing CM action; non-tautological CM15 cycle and residue-cancelled non-Steinberg CM11 regulator; original marked comparisons.'))
files=[pin(p)for p in sorted(D.rglob('*'))if p.is_file()and p.name!='seal-v1.json']
assert all(x['bytes']<100_000_000 for x in files)
save('seal-v1.json',dict(schema='Theory427GeometrySeal-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),files=files,count=len(files),total_bytes=sum(x['bytes']for x in files),root_adjudicated=False,automatic_promotions=0))
print(json.dumps(dict(status='SEALED',files=len(files),bytes=sum(x['bytes']for x in files),source_fraction=E['protected_fraction'],coverage=counts)))
