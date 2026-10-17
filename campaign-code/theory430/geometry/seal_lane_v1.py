from pathlib import Path
import json,gzip,hashlib
from functools import lru_cache
D=Path(__file__).parent
@lru_cache(None)
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
@lru_cache(None)
def read(p):
 p=Path(p);return json.load(gzip.open(p,'rt')if p.suffix=='.gz'else open(p))
def save(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
C=read(D/'continuity-coverage-v1.json');assert [C[k]for k in ['tests','literal_bindings','source_consumers','discovery_consumers','current_discussion_consumers','completed_operands','current_qualifications','active_pending_discovery_questions']]==[26,1028,826,3097,38,145,949,593]
F=read(D/'family-results-v1.json');assert len(F['families'])==14 and sum(r['independent_execution_credit']for r in F['families'].values())==12
assert all(r['id']=='t430-geometry-'+k for k,r in F['families'].items())
outputs=['theta-pic0-output-v1.json','octic-cm-ideals-output-v1.json','conductor-overlap-output-v1.json','cyclic-double-integral-output-v1.json','changed-filtration-output-v1.json','cubic-multipath-output-v1.json','cubic-pathspace-join-output-v1.json','cm19-alternate-output-v1.json','cm11-y-residues-output-v1.json','support-even-conic-output-v1.json','simple-conic-marking-output-v1.json','conic-bisection-output-v1.json','cm15-correspondence-output-v1.json']
for name in outputs:assert read(D/name)['status'].startswith('PASS'),name
assert read(D/'theta-pic0-output-v1.json')['first_factor_Pic0_zero']
assert read(D/'theta-positive-cli-v1.json')['multiplication_rank']==18
assert read(D/'theta-changed-cli-v1.json')['multiplication_rank']==36
assert read(D/'octic-positive-cli-v1.json')['degree']==128
assert read(D/'cubic-pathspace-join-output-v1.json')['distinct_quadratic_row_spaces']==1
assert read(D/'simple-conic-marking-output-v1.json')['constraint_rank']==10
assert read(D/'cm15-correspondence-output-v1.json')['primitive_CM15_projection']=='zero'
cli=read(D/'public-cli-validation-v1.json');assert cli['status']=='PASS' and cli['actual_invocations']==8
assert sum(r['status']=='constructed'for r in cli['rows'])==4 and sum(r['status']=='refused'for r in cli['rows'])==4
for r in cli['rows']:
 n=Path(r['request']).stem;assert pin(D/(n+'-cli-v1.json'))['sha256']==r['output_sha256']
assert [r['consumer_test_ordinal']for r in read(D/'CM15-supplement-consumer-passes-v1.json')['rows']]==[17,68]
Q=read(D/'new-persistent-questions-v1.json');assert len(Q['rows'])==13 and all(r['consumer_test_ordinals']and r['status']=='pending'for r in Q['rows'])
# Validate new evidence/services/source pins. Historical consumer bodies are preserved as bytes;
# their inherited forensic pins are governed by current qualification precedence, not silently repaired.
refs=0
def pins(x):
 global refs
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():
   p=pin(x['path']);assert all(p[k]==x[k]for k in ['path','bytes','sha256']),x['path'];refs+=1
  else:
   for z in x.values():pins(z)
 elif isinstance(x,list):
  for z in x:pins(z)
for name in ['family-results-v1.json','proposed-records-v1.json','source-execution-manifest-v1.json','service-proposals-v1.json','question-proposal-probe-feedback-v1.json','CM15-supplement-consumer-passes-v1.json','new-persistent-questions-v1.json','constructor-dependencies-v1.json']:
 pins(read(D/name))
for r in C['resolved_references']:
 b=read(r['path'])
 for part in r['json_pointer'].split('/')[1:]:
  part=part.replace('~1','/').replace('~0','~');b=b[int(part)]if isinstance(b,list)else b[part]
 assert hashlib.sha256(json.dumps(b,sort_keys=True).encode()).hexdigest()==r['body_sha256']
for name,count in [('per-test-passes-v1.json.gz',26),('literal-binding-passes-v1.json.gz',1028),('source-consumer-passes-v1.json.gz',826),('discovery-consumer-passes-v1.json.gz',3097),('discussion-consumer-passes-v1.json.gz',38)]:assert len(read(D/name)['rows'])==count
save('validation-v1.json',dict(schema='Theory430GeometryValidation-v1',status='PASS',coverage=pin(D/'continuity-coverage-v1.json'),public_constructor_checks=pin(D/'public-cli-validation-v1.json'),fresh_evidence_source_service_pins_checked=refs,exact_opening_reference_bodies_checked=len(C['resolved_references']),preserved_historical_bodies_not_reinterpreted=True,source_review_rows=10,all_new_questions_have_exact_consumers=True,CM15_supplement_consumers=[17,68],new_broad_parent_closures=0,automatic_promotions=0))
files=[p for p in D.rglob('*')if p.is_file()and'__pycache__'not in p.parts and p.name not in ['advisory-packet-v1.json','sealed-manifest-v1.json','seal-run-v1.log']];assert all(p.stat().st_size<100_000_000 for p in files)
save('sealed-manifest-v1.json',dict(schema='Theory430GeometrySealedAdvisoryFiles-v1',files=[pin(p)for p in sorted(files)],all_files_under100MB=True,automatic_promotions=0))
save('advisory-packet-v1.json',dict(schema='Theory430GeometryAdvisoryPacket-v1',status='SEALED-READY-FOR-INDEPENDENT-REVIEW',scope='26 assigned tests plus shared79/88;1028 literal,826 source,3097 discovery,38 discussion consumers;145 completed operands and949 qualifications; accepted newCM15 consumers17/68.',proposed_records=pin(D/'proposed-records-v1.json'),full_proofs=[pin(D/'geometry-derivations-v1.md')],coverage=pin(D/'continuity-coverage-v1.json'),sources=pin(D/'source-execution-manifest-v1.json'),effort=pin(D/'effort-ledger-v1.json'),feedback=pin(D/'question-proposal-probe-feedback-v1.json'),persistent_successors=pin(D/'new-persistent-questions-v1.json'),CM15_supplement=pin(D/'CM15-supplement-consumer-passes-v1.json'),services=pin(D/'service-proposals-v1.json'),validation=pin(D/'validation-v1.json'),guard_qualifications=pin(D/'append-only-guard-qualifications-v1.json'),file_manifest=pin(D/'sealed-manifest-v1.json'),mathematical_families=14,own_independent_families=12,shared_family='moment-homotopy shares integral cotangent double with moment; prym consumes root. Consumer propagation and peer receipt reuse gain zero independent execution credit.',strongest=['Actual theta intermediate Pic0 twist is zero; first elliptic factor multiplication is explicit, final invariants remain.','Degree128 native octic CM surface ideals; four oldCM characters lie outside full343 binary-plane span, marked coefficients remain.','Changed actual conductor overlap, integral cotangent torsion, new filtered receiver and actual CM15 elliptic correspondence.','Thirty-six bounded-ansatz conic equations with partial rank10 marking; no additional old132 completion.'],bounded_failures=['Global same-object Cech cover/d2/all16trace remains.','Residual theta cyclic9 action, nine invariant sections and final81products remain, completed428 Miller/deck retained.','Four old octicCM marked coefficient matrix, multiplicities and original24/Pham remain; prior422 moving-two complete.','Remaining120 old supports, full144 transport, full conic pencil and original markings remain.','Full128 characteristic-zero mixed kernels, realized geometric changed filtration, PD/Nygaard/solid and actual categorical/discrete/physical interfaces remain.','CM15 primitive tensor/index2 direction, CM19 higher-cycle target and CM11 residue cancellation/regulator remain.'],automatic_promotions=0,root_adjudicated=False,native_ports_added=0,root_integration_only=True))
print('SEALED',len(files),'files;',refs,'fresh pins and',len(C['resolved_references']),'exact references;14 views/12 independent families;26 tests plus79/88;CM15 17/68')
