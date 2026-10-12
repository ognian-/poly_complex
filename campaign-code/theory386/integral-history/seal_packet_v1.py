from pathlib import Path
import json,gzip,hashlib,sys
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def load(p):
 p=Path(p);return json.load(gzip.open(p,'rt')if p.suffix=='.gz'else open(p))
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT))if p.is_relative_to(ROOT)else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def dump(n,z):(D/n).write_text(json.dumps(z,sort_keys=True,indent=2))
spec={'composition':('signed_composition_v1.py','SignedCompositionInput-v1',{'m':'literal integer1..3','n':'literal integer1..3','character':'four literal signs +/-1'},180),'derived':('exterior_derived_v1.py','ExteriorDerivedInput-v1',{'a':'literal integer1..30 even','b':'literal integer1..30 even','c':'literal integer1..30; c(2+q) even','q':'literal integer2..12'},None),'product-law':('initialized_product_law_v1.py','InfiniteRecorderCylinderInput-v1',{'probability':'literal integer pair0<numerator<denominator<=1000','steps':'literal integer1..24','event':'at most4 distinct literal integer positions |i|<=24 with literal bits0/1'},None),'sevenary-descent':('sevenary_service_v1.py','SevenaryDescentInput-v1',{'power':'literal integer1..3','axes':'ordered distinct axes0..3, degree<=3','vertex':'four literal integers0..2','characters':'seven lists of four literal signs +/-1'},180),'tag-inverse':('tag_service_v1.py','ChangedTagInput-v1',{'state':'literal integer4..255'},180)}
services=[]
for name,(script,schema,fields,inner)in spec.items():
 deps=load(D/f'{name}-runtime-dependencies-v1.json');assert deps['no_repository_writes'];pins=deps['actual_opened_repository_files'];known={p['path']for p in pins}
 for p in [D/script,D/'services_v1.py',ROOT/'campaign-code/theory361/run-python.sh',ROOT/'campaign-code/theory358/run-python.sh']:
  q=pin(p)
  if q['path']not in known:pins.append(q)
 services.append(dict(id='t386-'+name,authority='separately-callable-checked-instance',schema=schema,fields=fields,exact_fields=True,top_level_type='dict only; arrays rejected',bool_float_string_integer_coercion=False,finite_input_bytes=5000,finite_output_bytes=4000000,inner_seconds=inner,dispatcher_seconds=190,inner_bound_note='For derived and product-law the public dispatcher supplies the wall bound; raw CLI has input-size and finite combinatorial bounds, no inner clock.',public_invocation=f'python campaign-code/theory386/integral-history/services_v1.py --service {name} --input REQUEST.json',raw_cli=f'./campaign-code/theory361/run-python.sh campaign-code/theory386/integral-history/{script} --input REQUEST.json',raw_parser_evidence=pin(D/'public-service-tests-v1.json'),public_dispatcher_evidence=pin(D/'public-dispatcher-tests-v1.json'),dispatch_is_distinct_from_raw_parser=True,exit_codes={'0':'checked','2':'guard-rejected','3':'bounded-resource-stop'},code=pin(D/script),dispatcher=pin(D/'services_v1.py'),runtime_dependency_closure=pins,dependency_audit=pin(D/f'{name}-runtime-dependencies-v1.json'),runtime='Pinned repository launchers; Sage10.9 Python3.12 system environment',source_authority_pins=[pin(D/'source-exact-reads-v1.json.gz'),pin(D/'additional-source-exact-reads-v1.json'),pin(D/'primary-proofs-v1.md')],automatic_promotions=0,native_composable=False,root_adjudicated=False))
dump('public-services-v1.json',dict(services=services,automatic_promotions=0,no_native_ports=True));dump('dependency-manifest-v1.json',dict(services=[dict(id=s['id'],runtime_dependency_closure=s['runtime_dependency_closure'],source_authority_pins=s['source_authority_pins'])for s in services],current_primary_code_only=True))
# The source action23 receipt points to actual grouped positive/hostile calls.
p=D/'all22-source-action-probes-v1.json.gz';d=load(p)
for r in d['rows']:
 if r['ordinal']==23:r['evidence']+=[pin(D/'public-service-tests-v1.json'),pin(D/'public-dispatcher-tests-v1.json')];r['root_ATS_status']='Future root/runtime aggregate lane; no fabricated receipt or learned result pin.'
p.write_bytes(gzip.compress(json.dumps(d,sort_keys=True,indent=2).encode(),mtime=0))
nexttests=[
'Add one independent third positive-star phase to the two proved triangles, enumerate every feasible integer sector and compute complete rational metric minimizers on an actual new wall.',
'Construct a mixed-character seventh quotient operation with at least two distinct target characters and explicitly evaluate every merged-character lower term, then compare a native geometric attachment if supplied.',
'Compose an actual signed negative-axis/permutation map with the scalar family on all original cells, keeping based Laurent carries and all relative puncture addresses.',
'Change the order18 invariant half-coboundary outside the displayed disjoint-orientation family and determine complete minimizer orbits, testing whether invariant loss exceeds1 again.',
'Apply the successful sparse unit-pivot method to the next named weight in the same attached Lie model; retain any nonunit residual and compute its integral Smith data rather than infer universal exactness.',
'Extend the actual sign-target derived morphism to degree-two exterior products with explicit homotopies and square-ideal relations; test an equal-rank pair whose Tor maps differ.',
'Add the next reachable machine branch to the common supported route and compute a new initialized cylinder conditional law across its actual floor seam; do not replace this with an independent noise coordinate.',
'Transport the local machine embedding across two genuine theta-related ruled-S charts, retain the singular pushed law and prove the full nonlinear jet/measure overlap square.',
'Attach the star of an adjacent Q2 building vertex with actual induced subgroup coefficients and compute the integral gluing sequence; a global sign character remains forbidden.',
'Construct an explicit integral fundamental cocycle and a chain-level Gysin certificate for the shear mapping torus, then pull it to the coupled history bundle without losing the section.',
'Test one genuinely prescribed source force/pressure against the constructed route with transported density and full lateral boundary terms; a mismatch must retain the original PDE norm and boundary data.',
'Construct addressed native maps for a changed circuit graph with a genuine additional higher cell, retaining all simple circuit orientations and testing whether a degree-three period producer actually exists.',
'Extend the legal move trace to another overlapping clique and separately construct or refute a degree-zero section of the named class3 augmentation; the graph Tietze equivalence cannot stand in for it.',
'For an odd free affine lift, construct an actual integral cellular character map using the extended mark and compare it with a primitive original period; retain the failed half-lift fixed points.',
'Compose two changed tag steps with the full retained inverse stack and audit the176-node DAG at a production-length seam, preserving smallest states and branch guards.',
'Construct an explicit geometric cohomology basis for the new genus3 AS cover over an allowed coefficient ring and compare its deck action with the character model; do not identify it with original95 Milnor classes.',
'Classify a nontrivial family of constant-reflecting HSI congruences and test an admitted enriched inverse on actual shared-argument DAGs; distinguish repaired positive exponent descent from real inverse closure.'
]
s=load(D/'successor-tests-v1.json');assert len(s['tests'])==len(nexttests)
for r,n in zip(s['tests'],nexttests):r['next_concrete_test']=n;r['reopening_condition']='A named producer or guard change in the existing bindings activates the full retained literal receiver, independently of this sequencing test.'
dump('successor-tests-v1.json',s)
# Verify all pinned current packet artifacts and counts. Runtime code pins must be exact now.
for svc in services:
 for q in svc['runtime_dependency_closure']:
  p=ROOT/q['path'];assert p.exists()and hashlib.sha256(p.read_bytes()).hexdigest()==q['sha256'],q
cov=load(D/'coverage-receipt-v1.json');assert[cov[k]for k in['parents','facets','bindings','context_passes','completed_binding_inputs','literal_source_actions','priority_tests']]==[30,260,753,1899,19,22,17]
assert len(load(D/'candidate-records-v1.json'))==17
assert load(D/'public-service-tests-v1.json')['status']=='PASS'and load(D/'public-dispatcher-tests-v1.json')['status']=='PASS'
assert len(load(D/'public-service-tests-v1.json')['tests'])+len(load(D/'public-dispatcher-tests-v1.json')['tests'])==70
assert all(p.stat().st_size<100_000_000 for p in D.iterdir()if p.is_file())
dump('packet-validation-v1.json',dict(status='PASS',literal_coverage=[30,260,753,1899,19,22,17],raw_and_dispatch_tests=70,positive_runtime_dependency_audits=5,all_runtime_dependency_digests_current=True,all_local_files_under100MB=True,full_parent_closures=0,automatic_promotions=0,independent_review_pending=True))
files=[pin(p)for p in sorted(D.iterdir())if p.is_file()and p.name not in ['primary-seal-v1.json']and not p.name.endswith('.log')]
dump('primary-seal-v1.json',dict(schema='Theory386IntegralHistoryPrimarySeal-v1',authority='advisory; independent reconstruction and root adjudication pending',candidate_count=17,coverage=pin(D/'coverage-receipt-v1.json'),candidate_records=pin(D/'candidate-records-v1.json'),proof=pin(D/'primary-proofs-v1.md'),public_services=pin(D/'public-services-v1.json'),validation=pin(D/'packet-validation-v1.json'),files=files,whole_parent_closures=0,automatic_promotions=0,native_ports=0,separately_callable_services=5,root_adjudicated=False))
print('SEALED',pin(D/'primary-seal-v1.json'))
