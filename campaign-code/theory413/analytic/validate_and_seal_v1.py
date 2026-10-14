"""Check the exact lane handoff and seal immutable advisory artifacts."""
from pathlib import Path
import json,gzip,hashlib,os,ast
D=Path(__file__).resolve().parent;ROOT=D.parents[2];cache={}
def rd(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p
 if str(p)not in cache:cache[str(p)]=json.loads(gzip.decompress(p.read_bytes())if p.suffix=='.gz'else p.read_bytes())
 return cache[str(p)]
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=os.path.relpath(p,ROOT),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(n,x):(D/n).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def resolve(r):
 x=rd(r['manifest']['path'])
 for k in r['json_pointer'].split('/')[1:]:x=x[int(k)]if isinstance(x,list)else x[k.replace('~1','/').replace('~0','~')]
 return x
role=rd('campaign-code/theory413/opening-continuity/analytic-portfolio-v1.json');R=rd(D/'proposed-records-v1.json')['records'];assert[n['ordinal']for n in R]==role['ordinal_list'];assert len(R)==25
for r in R:
 assert r['full_parent_closed']is False and r['native_ports']==0 and r['native_composable']is False and r['semantic_executable']is False and r['root_adjudicated']is False and type(r['automatic_promotions'])is int and r['automatic_promotions']==0
 assert r['receiver_local_comparison']and r['remaining_operand']and r['evidence']
L=rd(D/'literal-results-v1.json.gz')['rows'];W=rd(D/'watched-producer-results-v1.json.gz')['rows'];P=rd(D/'historical-peer-only-results-v1.json')['rows'];ob=role['literal_binding_obligations']
assert {x['current_array_index']for x in L}==set(ob['owned_literal_binding_indices']);assert {x['current_array_index']for x in W}==set(ob['watched_literal_binding_indices']);assert {x['current_array_index']for x in P}=={x['current_array_index']for x in ob['peer_only_owned_bindings']};assert len(P)==31
B=rd(ob['exact_binding_manifest']['path'])['rows']
for x in L+W:
 b=B[x['current_array_index']]
 for k in ['binding_index','commitment_id','facet_id','all_context_indices','original_completion_test','original_question']:assert x[k]==b[k],(k,x['current_array_index'])
 assert x['new_receiver_local_attempts']and not x['whole_binding_closed'] and not x['literal_closed']
for x in P:assert x['peer_only'] and not x['peer_evidence_pending'] and all(a['own_line_execution_inferred']is False for a in x['new_receiver_local_attempts'])
V=rd(D/'literal-variant-results-v1.json')['rows'];allv=rd(role['complete_inputs']['complete_literal_variants']['path'])['rows'];facets={r['facet_id']for r in L+W};assert {v['variant_index']for v in V}=={i for i,v in enumerate(allv)if v['facet_id']in facets}
S=rd(D/'source-action-results-v1.json')['rows'];expected={(str(s['source_id']),n)for n,t in zip(role['ordinal_list'],role['tests'])for s in resolve(t)['source_specific_consumer_followups']};assert {(str(s['source_id']),s['consumer_test_ordinal'])for s in S}==expected
Q=rd(D/'discovery-consumer-results-v1.json.gz')['rows'];assert {(x['discovery_id'],x['consumer_test_ordinal'])for x in Q}=={(x['discovery_id'],x['consumer_test_ordinal'])for x in role['complete_current_discovery_consumers']};assert len(Q)==1072
assert all(r['current_qualifications']==role['complete_inputs']['mandatory_current_receiver_qualifications']for r in R)
# Science outputs are independently bounded checks, not coverage arithmetic.
science=['period-de-rham-output-v1.json','normalizer-validation-v1.json','thorin-radius-output-v1.json','atomic-modular-output-v1.json','entropy-receiver-output-v1.json','af-corner-adapter-output-v1.json','witt-cech-output-v1.json','npt-tangent-output-v1.json','normalizer-changed-output-v2.json','normalizer-integer-output-v3.json','normalizer-positive-output-v4.json']
for f in science:assert rd(D/f)['status']=='PASS',f
N=rd(D/'normalizer-validation-v1.json');assert len(N['hostile_checks'])==10 and all(x['status']=='REJECT'for x in N['hostile_checks']);assert rd(D/'normalizer-hostile-output-v1.json')['status']=='REJECT'
blind=rd(D/'blind-trigger-results-v1.json');assert len(blind['questions'])==2 and len({q['canonical_id']for q in blind['questions']})==2
assert all(not q['whole_original_question_closed']for q in blind['questions'])
eff=rd(D/'effort-v1.json');assert eff['protected_fraction']>=.25
# Validate every direct new exact artifact pin and semantic pointer, including
# preserved historical references. Do not recursively reclassify old manifests.
pins={};refs={};files=[p for p in D.iterdir()if p.is_file()and p.name not in ['validation-v1.json','advisory-packet-v1.json','seal-v1.json']]
def walk(x):
 if isinstance(x,dict):
  if all(k in x for k in ['path','bytes','sha256']):
   assert set(x)=={'path','bytes','sha256'} or current_file.startswith('search-'),x
   assert not x['path'].startswith('/') and '#'not in x['path'];pins[(x['path'],x['sha256'])]={k:x[k]for k in ['path','bytes','sha256']}
  if 'manifest'in x and 'json_pointer'in x:
   assert x.get('full_record_preserved')is True;refs[(x['manifest']['path'],x['json_pointer'])]=x
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
for p in files:
 current_file=p.name
 assert p.stat().st_size<100000000
 if p.suffix=='.py':compile(p.read_text(),str(p),'exec')
 if p.suffix=='.json'or p.name.endswith('.json.gz'):walk(rd(p))
for x in pins.values():assert pin(x['path'])==x,x['path']
for r in refs.values():resolve(r)
counts=rd(D/'coverage-v1.json')['counts'];validation=dict(schema='Theory413AnalyticValidation-v1',status='PASS',counts=counts,checked_exact_pins=len(pins),checked_semantic_references=len(refs),all_current45_qualifications_preserved=True,source_pair_equality=True,discovery_pair_equality=True,complete_literal_and_variant_equality=True,peer_only_own_execution_credit=0,primary_science_outputs=[pin(D/f)for f in science],public_cli_positive_and_hostile=True,all_python_compiles=True,failed_development_runs_preserved_without_authority=['period-de-rham-run-v1.txt','period-de-rham-run-v2.txt','period-de-rham-run-v3.txt','period-de-rham-run-v4.txt','npt-tangent-run-v1.txt','normalizer-integer-output-v2.empty.txt','normalizer-positive-output-v3.empty.txt'],automatic_promotions=0,root_adoption_required=True)
write('validation-v1.json',validation)
roles={'records':'proposed-records-v1.json','derivations':'primary-proofs-v1.md','per_test_passes':'per-test-results-v1.json','owned_literal_passes':'literal-results-v1.json.gz','watched_literal_passes':'watched-producer-results-v1.json.gz','historical_peer_only_passes':'historical-peer-only-results-v1.json','literal_variants':'literal-variant-results-v1.json','source_consumers':'source-action-results-v1.json','discovery_consumers':'discovery-consumer-results-v1.json.gz','new_discoveries':'new-discovery-questions-v1.json','new_source_followups':'new-source-followups-v1.json','successor_tests':'successor-test-portfolio-v1.json','source_pins':'source-pins-v1.json','source_reads':'source-read-receipts-v1.json','watched_producers':'watched-producers-v1.json','qualification_review':'current-qualification-review-v1.json','investigation_feedback':'investigation-feedback-v1.json','effort':'effort-v1.json','coverage':'coverage-v1.json','service_candidate':'service-candidate-v1.json','blind_trigger_results':'blind-trigger-results-v1.json','validation':'validation-v1.json'}
packet=dict(schema='Theory413AnalyticAdvisory-v1',status='PASS-ADVISORY',baseline_commit='68e71f243d6690684fee9d886e5c0594790f048a',role='analytic',ordinal_list=role['ordinal_list'],counts=counts,artifact_roles={k:pin(D/v)for k,v in roles.items()},seal_path='campaign-code/theory413/analytic/seal-v1.json',proposed_records=pin(D/'proposed-records-v1.json'),primary_derivations=pin(D/'primary-proofs-v1.md'),source_pins=pin(D/'source-pins-v1.json'),effort=pin(D/'effort-v1.json'),coverage=pin(D/'coverage-v1.json'),service_candidate=pin(D/'service-candidate-v1.json'),validation=pin(D/'validation-v1.json'),successor=pin(D/'successor-test-portfolio-v1.json'),current_qualifications=role['complete_inputs']['mandatory_current_receiver_qualifications'],semantic_families=12,new_discovery_questions=10,authority='Advisory written derivations, exact arithmetic and interval certificates; separate callable candidate; root and independent review required.',strongest_successor='Full marked NS monodromy and original higher Work2 comparison; actual cable full-modular adapter; unrestricted infinite production and effective original-GEM entropy rates; filtered Witt/PD totalization; native original-law primitives.',full_parents_closed=0,native_ports=0,native_composable=False,semantic_executable=False,Lean_new_proofs=0,root_adjudicated=False,root_adoption_required=True,automatic_promotions=0)
write('advisory-packet-v1.json',packet)
seal=dict(schema='Theory413AnalyticSeal-v1',status='SEALED-ADVISORY',advisory_packet=pin(D/'advisory-packet-v1.json'),artifacts=[pin(p)for p in sorted(D.iterdir())if p.is_file()and p.name!='seal-v1.json'],policy='All listed bytes are frozen; corrections require a later explicit version and root selection. This seal does not promote mathematics.',automatic_promotions=0,root_adjudicated=False)
write('seal-v1.json',seal)
print(json.dumps(dict(status='PASS-SEALED',packet=pin(D/'advisory-packet-v1.json'),records=pin(D/'proposed-records-v1.json'),coverage=pin(D/'coverage-v1.json'),seal=pin(D/'seal-v1.json'),checked_pins=len(pins),checked_refs=len(refs)),indent=2))
