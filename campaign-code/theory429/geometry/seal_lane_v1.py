from pathlib import Path
import json,gzip,hashlib
from functools import lru_cache
D=Path(__file__).parent
@lru_cache(None)
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def read(p):
 p=Path(p);return json.load(gzip.open(p,'rt')if p.suffix=='.gz'else open(p))
def save(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
C=read(D/'continuity-coverage-v1.json');assert[C[k]for k in['tests','literal_bindings','source_consumers','discovery_consumers','current_discussion_consumers','completed_operands','current_qualifications']]==[26,1028,807,2972,38,110,914]
F=read(D/'family-results-v1.json');assert len(F['families'])==14 and sum(r['independent_execution_credit']for r in F['families'].values())==12
for n in['octic-moving-planes-output-v1.json','plane-joint-closure-output-v2.json','plane-transport-word-validation-v1.json','plane-service-validation-v1.json','plane-service-extra-validation-v1.json','cm19-absolute-simplicity-output-v1.json','conductor-multibase-output-v1.json','theta-kernel9-output-v1.json','cyclic-double-output-v1.json','cm11-bivariate-output-v1.json','cubic-strata-output-v1.json','support-rotation-output-v1.json','cm15-current-donor-output-v1.json','conic-primitive-fiber-output-v1.json']:
 assert read(D/n)['status'].startswith('PASS'),(n,read(D/n)['status'])
p=read(D/'plane-joint-closure-output-v2.json');assert[p[k]for k in['plane_joint_closure_rank','old36_union_rank','intersection_old36_rank','constant_germwise_Hodge_rank','curved_k1_k2_germwise_Hodge_rank']]==[36,66,6,40,42]
assert len(p['transport_words'])==36 and read(D/'plane-transport-word-validation-v1.json')['checks']==18432
assert[(r['all_F_equivariant_Hom_dimension'],r['certified_Hodge_constraint_rank'])for r in read(D/'full-filtered-hom-output-v1.json')['rows']]==[(24,24),(36,36)]
assert read(D/'mixed-bounded-rank-output-v1.json')['completed_components']==28
assert read(D/'support-rotation-output-v1.json')['new_count']==0
assert all(r['NS_pairing_divisibility']==2 for r in read(D/'conic-primitive-fiber-output-v1.json')['rows'])
Q=read(D/'new-persistent-questions-v1.json');assert len(Q['rows'])==15 and all(r['consumer_test_ordinals']and r['status']=='pending'for r in Q['rows'])
refs=0
def pins(x):
 global refs
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():
   p=pin(x['path']);assert all(p[k]==x[k]for k in['path','bytes','sha256']),x['path'];refs+=1
  else:
   for z in x.values():pins(z)
 elif isinstance(x,list):
  for z in x:pins(z)
for name in['family-results-v1.json','proposed-records-v1.json','source-execution-manifest-v1.json','service-proposals-v1.json','question-proposal-probe-feedback-v1.json','append-only-guard-qualifications-v1.json','per-test-passes-v1.json.gz','literal-binding-passes-v1.json.gz','source-consumer-passes-v1.json.gz','discovery-consumer-passes-v1.json.gz','discussion-consumer-passes-v1.json.gz','completed-input-precedence-v1.json']:
 pins(read(D/name))
save('validation-v1.json',dict(schema='Theory429GeometryValidation-v1',status='PASS',coverage=pin(D/'continuity-coverage-v1.json'),service_checks=pin(D/'plane-service-validation-v1.json'),extra_hostiles=pin(D/'plane-service-extra-validation-v1.json'),actual_plane_transport=pin(D/'plane-transport-word-validation-v1.json'),pins_checked=refs,source_applications=9,all_new_questions_have_exact_consumers=True,new_broad_parent_closures=0,automatic_promotions=0))
files=[p for p in D.rglob('*')if p.is_file()and'__pycache__'not in p.parts and p.name not in['advisory-packet-v1.json','sealed-manifest-v1.json','seal-run-v1.log']];assert all(p.stat().st_size<100_000_000 for p in files)
save('sealed-manifest-v1.json',dict(schema='Theory429GeometrySealedAdvisoryFiles-v1',files=[pin(p)for p in sorted(files)],all_files_under100MB=True,automatic_promotions=0))
save('advisory-packet-v1.json',dict(schema='Theory429GeometryAdvisoryPacket-v1',status='SEALED-READY-FOR-INDEPENDENT-REVIEW',scope='26 assigned tests plusshared79/88;1028 literals,807 source,2972 discovery,38 discussion consumers;110 completed operands and914 qualifications.',proposed_records=pin(D/'proposed-records-v1.json'),full_proofs=[pin(D/'geometry-derivations-v1.md'),pin(D/'conductor-formal-versality-v1.md')],coverage=pin(D/'continuity-coverage-v1.json'),sources=pin(D/'source-execution-manifest-v1.json'),effort=pin(D/'effort-ledger-v1.json'),feedback=pin(D/'question-proposal-probe-feedback-v1.json'),persistent_successors=pin(D/'new-persistent-questions-v1.json'),services=pin(D/'service-proposals-v1.json'),validation=pin(D/'validation-v1.json'),guard_qualifications=pin(D/'append-only-guard-qualifications-v1.json'),file_manifest=pin(D/'sealed-manifest-v1.json'),mathematical_families=14,own_independent_families=12,shared_family='moment-homotopy shares the cyclic double with moment; prym consumes root geometry. Neither gains duplicate execution credit.',strongest='Six primitive inverse plane cycles; joint36 actual producers enlarge old36 to66 with germwise40/42, not per-fibre. LiteralCM19 donor is RM-only. Full filtered Hom zero on two specified lifts. Local conductor formal smoothness and cyclic-double receiver remain scoped.',bounded_failures=['FourCM native ideal compositions and original24/Pham marking remain.','Mixed exact kernels remain;28 modular component bounds only.','Global same-object conductor Cech trace/16 directions, theta nine invariants/81 products and full14conic pencil remain.','Full Floer/integral/g0, changed crystalline lifts, finite PD/Nygaard/solid and original receiver maps remain.'],automatic_promotions=0,root_adjudicated=False,native_ports_added=0,root_integration_only=True))
print('SEALED',len(files),'files;',refs,'pins checked;14 family views,12 independent geometry families;26 tests plus79/88')
