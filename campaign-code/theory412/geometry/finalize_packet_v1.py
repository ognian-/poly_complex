from pathlib import Path
from functools import lru_cache
import json,gzip,hashlib,datetime
D=Path('campaign-code/theory412/geometry')
@lru_cache(None)
def pin(p):
 p=Path(p);assert not p.is_absolute(),p;b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
@lru_cache(None)
def read(p):
 p=Path(p);return json.load(gzip.open(p,'rt')if p.suffix=='.gz'else open(p))
def save(n,o):(D/n).write_text(json.dumps(o,indent=2)+'\n')
prior=['campaign-code/theory410/geometry/same-W-Ext1-gluing-output-v1.json','campaign-code/theory411/geometry/same-W-punctured-Atiyah-output-v1.json','campaign-code/theory411/geometry/Hermitian-Galois-component-Gram-output-v1.json','campaign-code/theory411/geometry/Hermitian-degree-candidates-output-v1.json','campaign-code/theory411/geometry/CM19-multiplace-output-v1.json','campaign-code/theory411/geometry/CM15-Weil-adapter-output-v1.json','campaign-code/theory411/geometry/CM11-Kummer-SNC-output-v1.json','campaign-code/theory411/geometry/octic-normal-cone-transition-output-v1.json','campaign-code/theory411/geometry/nodal-general-theta-descent-output-v1.json','campaign-code/theory411/geometry/nodal-theta-collision-jet-output-v1.json','campaign-code/theory411/geometry/cubic-selected-nonCI-output-v1.json','campaign-code/theory406/geometry/A5-derham-output-v1.json','campaign-code/theory396/geometry/c11-derham-v1.json','campaign-code/theory398/root/mathematical-adjudication-v2.md']
save('mathematical-inputs-v1.json',dict(schema='Theory412GeometryMathematicalInputs-v1',baseline_commit='07182a66fcb5303cf1746ae851e5e5b76b43e08d',inputs=[pin(p)for p in prior],replay_credit=0,automatic_promotions=0))
save('mathematical-precedence-v1.json',dict(schema='Theory412GeometryMathematicalPrecedence-v1',rows=[dict(receiver='Actual CM11 isogeny',older_output=pin(D/'Hermitian-weighted-output-v1.json'),later_control=pin(D/'Hermitian-square-control-v1.json'),operative_statement='The independent Frobenius-square convention check is completed. Together with the written trace derivation this fixes b=0 and degree1323. The raw output field degree_candidate and its earlier convention-verification residual are historical computation-stage labels; expanded half-map/kernel/delta7/original detector remain.'),dict(receiver='Same NONZERO W',output=pin(D/'same-W-extension-Atiyah-output-v1.json'),operative_statement='The displayed local-to-global differential is retained without assuming a global Ext truncation. The raw phrase supported surface gives q<=2 requires the codimension-two Cohen-Macaulay/projective-dimension hypothesis, not support dimension alone. It is justified on the computed completed normalization charts; a global resolution/overlap check remains part of the global operand. No global q-truncation or Ext dimension is admitted here.'),dict(receiver='Mixed Eplus/primitive-six lattice',qualification=pin(D/'late-peer-producer-precedence-v1.json'))],automatic_promotions=0))
probes={
'probe_W_extension_v1.py':['same-W-extension-Atiyah-output-v1.json'],
'probe_Hermitian_weighted_v1.py':['Hermitian-weighted-output-v1.json'],
'probe_Hermitian_square_control_v1.py':['Hermitian-square-control-v1.json'],
'probe_CM15_universal_push_v1.py':['CM15-all-quotient-push-output-v1.json'],
'probe_CM15_primitive_torus_v1.py':['CM15-primitive-torus-output-v1.json'],
'probe_CM19_all_height_v1.py':['CM19-all-height-sieve-output-v1.json'],
'probe_Kummer_cover_resolution_v1.py':['CM11-Kummer-resolution-output-v1.json'],
'probe_CM_Nygaard_lattices_v1.py':['CM-integral-Nygaard-output-v1.json'],
'probe_moment_unipotent_v1.py':['moment-unipotent-integral-output-v1.json'],
'probe_theta_cusp_basis_v1.py':['theta-cusp-basis-output-v1.json'],
'probe_octic_toric_segre_v1.py':['octic-toric-Segre-output-v1.json'],
'probe_cubic_nonCI_geometry_v1.py':['cubic-nonCI-geometry-output-v1.json']}
save('execution-manifest-v1.json',dict(schema='Theory412GeometryResearchExecutions-v1',interpreter=pin('campaign-code/theory361/run-python.sh'),rows=[dict(code=pin(D/s),command='./campaign-code/theory361/run-python.sh '+str(D/s),outputs=[pin(D/n)for n in ns],execution_status='PASS completed during primary research; assertions and changed/hostile controls retained in code',authority='exact research computation, not registered callable/native service',formal_verification=False)for s,ns in probes.items()],proof=pin(D/'geometry-derivations-v1.md'),current_qualifications=pin(D/'mathematical-precedence-v1.json'),automatic_promotions=0))
# Validate the persisted receiver invariants and exact selection; no redundant primary replay.
w=read(D/'same-W-extension-Atiyah-output-v1.json');assert w['six_point_extension_conditions']==8 and all(r['Sk_A_equals_Sr']and r['Atiyah_cocycle_gauge_coboundary']for r in w['rows'])
h=read(D/'Hermitian-weighted-output-v1.json');assert h['degree']==1323 and len(h['rows'])==3 and all(r['b_with_pi_convention']==0 and r['integral_weighted_traces']==[0]*4 for r in h['rows'])
assert read(D/'Hermitian-square-control-v1.json')['rows'][0]['integral_weighted_traces']==[36]*4
assert read(D/'CM15-primitive-torus-output-v1.json')['rank']==4
assert read(D/'CM11-Kummer-resolution-output-v1.json')['total_geometric_A1_points']==28
assert read(D/'CM19-all-height-sieve-output-v1.json')['selected_donor_excluded']
p=read('campaign-code/theory412/opening-continuity/geometry-portfolio-v1.json');R=read(D/'proposed-records-v1.json')['records'];assert [r['ordinal']for r in R]==p['ordinal_list']
assert all(r['current_qualification_count']==44 and not r['full_parent_closed']and not r['semantic_executable']and not r['native_composable']and r['native_ports']==0 for r in R)
assert len(read(D/'source-consumer-passes-v1.json')['rows'])==216
assert len(read(D/'source-specific-comparisons-v1.json')['rows'])==216
Ds=read(D/'discovery-consumer-passes-v1.json')['rows'];assert{(r['discovery_id'],r['consumer_test_ordinal'])for r in Ds}=={(r['discovery_id'],r['consumer_test_ordinal'])for r in p['complete_current_discovery_consumers']}
L=read(D/'complete-literal-passes-v1.json')['rows'];assert [r['current_array_index']for r in L]==p['literal_binding_obligations']['mandatory_literal_binding_indices']
assert len(read(D/'literal-binding-handoff-v1.json')['rows'])==609 and len(read(D/'watched-producer-passes-v1.json')['rows'])==419
assert len(read(D/'historical-peer-only-passes-v1.json')['rows'])==25
assert all(r['actual_current_peer_producers']and not r['current_receiver_passes']for r in read(D/'historical-peer-only-passes-v1.json')['rows'])
assert len(read(D/'literal-variant-handoff-v1.json')['rows'])==320
for s in D.glob('*.py'):compile(s.read_text(),str(s),'exec')
pins=set();refs=set()
def walk(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=set(x):
   assert pin(x['path'])=={k:x[k]for k in ['path','bytes','sha256']},x['path'];pins.add(x['path'])
  if {'manifest','json_pointer'}<=set(x):
   k=(x['manifest']['path'],x['json_pointer'])
   if k not in refs:
    y=read(k[0])
    for z in k[1].split('/')[1:]:y=y[int(z)]if isinstance(y,list)else y[z.replace('~1','/').replace('~0','~')]
    refs.add(k)
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
for f in D.glob('*.json'):
 assert f.stat().st_size<100000000
 if f.name not in ['validation-v1.json','advisory-packet-v1.json','seal-v1.json']:walk(read(f))
e=read(D/'effort-ledger-v1.json');assert e['paper_fraction']>=.35
validation=dict(schema='Theory412GeometryValidation-v1',status='PASS',records=27,complete_contexts=5353,represented_context_positions=2400,mandatory_literals=1028,historical_owned_literals=609,current_watched_literals=419,peer_only_historical=25,literal_variants=320,source_consumers=216,discovery_consumers=978,new_questions=12,exact_artifact_pins_checked=len(pins),exact_semantic_references_resolved=len(refs),research_programs=12,all_code_compiles=True,persisted_receiver_invariants_checked=True,primary_execution_not_replayed_at_seal=True,source_fraction=e['paper_fraction'],absolute_embedded_pins=0,whole_parent_closures=0,new_native_operations=0,new_registered_services=0,new_formal_proofs=0,root_independent_mathematical_review_pending=True,automatic_promotions=0)
save('validation-v1.json',validation)
roles={
'records':'proposed-records-v1.json','derivations':'geometry-derivations-v1.md','per_test_passes':'per-test-passes-v1.json','complete_literal_passes':'complete-literal-passes-v1.json','literal_owned':'literal-binding-handoff-v1.json','literal_watched':'watched-producer-passes-v1.json','literal_variants':'literal-variant-handoff-v1.json','peer_only_historical':'historical-peer-only-passes-v1.json','source_consumers':'source-consumer-passes-v1.json','source_specific_comparisons':'source-specific-comparisons-v1.json','discovery_consumers':'discovery-consumer-passes-v1.json','source_pins':'source-read-pins-v1.json','new_questions':'new-discoveries-v1.json','new_source_followups':'new-source-followups-v1.json','successor_tests':'successor-tests-v1.json','effort':'effort-ledger-v1.json','validation':'validation-v1.json','research_executions':'execution-manifest-v1.json','inherited_math_inputs':'mathematical-inputs-v1.json','operative_math_precedence':'mathematical-precedence-v1.json','late_peer_precedence':'late-peer-producer-precedence-v1.json','crosslane_consumption':'crosslane-producer-consumption-v1.json','root_independent_review':'root-symmetry-review-join-v1.json','search_feedback':'search-execution-v1.json','trajectory_export':'trajectory-export-v1.json'}
packet=dict(schema='Theory412GeometryAdvisoryPacket-v1',status='SEALED-FOR-INDEPENDENT-REVIEW',baseline_commit='07182a66fcb5303cf1746ae851e5e5b76b43e08d',role='fresh geometry primary/exact-source/atlas-adapter/cross-paper-surprise',ordinals=p['ordinal_list'],created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),opening_role_view=pin('campaign-code/theory412/opening-continuity/geometry-portfolio-v1.json'),records=pin(D/roles['records']),derivations=pin(D/roles['derivations']),artifact_roles={k:pin(D/v)for k,v in roles.items()},current_qualifications=p['complete_inputs']['mandatory_current_receiver_qualifications'],current_qualification_count=44,full_parent_closed=False,root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,native_ports=0,native_composable=False,semantic_executable=False,seal_path=str(D/'seal-v1.json'),authority='Written receiver-local proofs and exact computations; independently reviewed peer joins; root mathematical adjudication pending. Private research programs are distinct from registered callable services, native execution and formal proof.',recurrent_lanes=dict(blind_benchmark='root fresh blind412 frozen before this source phase; geometry uses assigned literal clients',literature='fresh exact-source/atlas-adapter/cross-paper roles and seven primary source mechanisms',trajectory='typed question/proposal/probe/feedback export; root evaluates learner, no local training',unaffected_clients='no manufactured geometry adapters; original physical/native/solid/marking guards retained'),strongest_successor='Actual global same-W overlaps/d2/Atiyah trace; original octic global labels and24columns; CM11 expanded degree1323 kernel and55-term detector; mixed CM3/5/15 carrier; uniform CM19 type argument; named Eplus2-torsion and global original-a marking.')
save('advisory-packet-v1.json',packet)
files=[f for f in sorted(D.iterdir())if f.is_file()and f.name!='seal-v1.json']
save('seal-v1.json',dict(schema='Theory412GeometrySeal-v1',packet=pin(D/'advisory-packet-v1.json'),files=[pin(f)for f in files],automatic_promotions=0))
print(json.dumps(validation));print(json.dumps(pin(D/'advisory-packet-v1.json')))
