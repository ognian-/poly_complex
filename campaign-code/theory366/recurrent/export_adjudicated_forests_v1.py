#!/usr/bin/env python3
"""Export root-adjudicated written proof forests without inventing native steps.

Opaque written leaves retain complete proofs and alternate derivations. They are
not deterministic machine-action traces and are not training examples.
"""
from pathlib import Path
import collections,datetime,gzip,hashlib,json
ROOT=Path(__file__).resolve().parents[3];OUT=ROOT/'campaign-code/theory366/recurrent'
def read(p):return json.loads((ROOT/p).read_text())
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
def digest(x):return hashlib.sha256(canonical(x)).hexdigest()
def pin(p):
 p=ROOT/p if not Path(p).is_absolute() else Path(p);b=p.read_bytes();return {'path':str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def write(n,d,compressed=False):
 p=OUT/n
 if p.exists():raise FileExistsError(p)
 b=json.dumps(d,sort_keys=True,indent=2,ensure_ascii=False).encode()+b'\n';p.write_bytes(gzip.compress(b,mtime=0) if compressed else b);return pin(p)
book=read('theory366-discovery-candidates-v1.json');contracts=read('theory366-mechanism-contracts-v1.json');base=read('theory366-baseline.json')
assert book['adjudicated_by']==contracts['adjudicated_by']=='root' and book['automatic_promotions']==contracts['automatic_promotions']==0
facets={f['facet_id']:f for f in book['facets']};families=collections.defaultdict(list)
for c in contracts['contracts']:
 f=facets[c['name']];assert c['semantic_executable'] is False and f['native_producer_inferred'] is False
 proof=f['root_written_proof'];actual=pin(proof['path']);assert actual['sha256']==proof['sha256'] and actual['bytes']==proof['bytes']
 families[proof['sha256']].append((f,c))
episodes=[]
for sha,rows in sorted(families.items()):
 p=rows[0][0]['root_written_proof'];proofbytes=(ROOT/p['path']).read_bytes()
 # One opaque leaf per actual written document avoids companion/facet inflation.
 ast={'op':'opaque-receiver-local-written-proof-forest','proof_content_sha256':sha,'scope_statements':[f['current_local_result'] for f,c in rows],'guard_sets':[f['guards'] for f,c in rows],'machine_replayable':False}
 start={'source_type':'LiteralReceiverAndRetainedGuards366','target_type':'ScopedWrittenResult366','initially_visible_atlas':base['atlas'],'grammar':base['grammar'],'native_realization_debt':'Written receiver proof is distinct from a native producer; no addressed executable receiver trace supplied','guards':[f['guards'] for f,c in rows],'checker_budget':0}
 end={'written_proof_sha256':sha,'root_admission':pin('theory366-main-integration.md'),'residuals':[f['remaining_operands'] for f,c in rows],'full_parent_closed':False,'native_output':None}
 episodes.append({'schema':'AtlasTrajectory-v1','trajectory_id':'t366-written-'+digest(ast),'frozen_commit':base['repository_commit'],'campaign':'theory366','origin_class':'root-adjudicated-written-proof-forest','canonical_family':'one-root-adjudicated-proof-document:'+sha,'mathematical_independence_not_inferred_from_document_count':True,'atlas':base['atlas'],'grammar':base['grammar'],'coordinates':base['coordinates'],'benchmark':pin('campaign-code/theory366/blind/freeze-manifest-v1.json'),'environment':{'native_trace_available':False,'written_receiver_contracts':pin('theory366-mechanism-contracts-v1.json')},'typed_source':start['source_type'],'typed_target':start['target_type'],'initially_visible_atlas_slice':'frozen complete parent/facet scope; current root-written receiver-local derivation','construction_AST':ast,'dependency_partial_order':[{'before':'written-local-derivation','after':'independent-review'},{'before':'independent-review','after':'manual-root-adjudication'}],'steps':[{'action':'written-local-derivation','state_hash':digest(start),'state':start,'opaque_derivation_leaf':p,'complete_leaf_retained_in_original_source':True,'formal_machine_steps_inferred':False},{'action':'independent-review-and-manual-root-adjudication','state_hash':digest(end),'state':end,'review_pins':[f['independent_review'] for f,c in rows if 'independent_review' in f],'checker_requests':[],'checker_results':[],'native_checker_calls':0,'root_admission':pin('theory366-main-integration.md')}],'terminal_class':'useful-partial','terminal_scope':'Root admitted written local results while every broader parent remains open','authority_before':'advisory authored written mathematics','authority_after':[f['authority'] for f,c in rows],'full_provenance':{'facets':[f for f,c in rows],'contracts':[c for f,c in rows],'root_book':pin('theory366-discovery-candidates-v1.json'),'root_admission':pin('theory366-main-integration.md'),'exact_receipts_embedded_in_original_advisory_rows':True,'source_chronology':'Source-before-constructor role freeze and full prospective episode pins retained in source/advisory role packets; no first-origin inference from this export'},'blindness':{'blind_packet_frozen_before_mathematical_conclusions':True},'retrieval':'original source-role packets preserve actual retrieval and manual origins','learned_policy':None,'decoding_budget':{'native_checker_calls':0,'model_calls':0},'manual_decision':'root admitted bounded written mathematics, not parent closure/native execution','automatic_promotions':0,'training_eligible':False,'negative_label':None})
assert sum(len(x) for x in families.values())==27
out=write('adjudicated-written-proof-forests-v1.json.gz',{'schema':'Theory366OpaqueWrittenForestDataset-v1','records':episodes,'automatic_promotions':0,'scope':'canonical family grouping and explicit native-realization boundary; no invented executable AST or proof replay'},True)
report={'schema':'Theory366WrittenForestExportReceipt-v1','status':'PASS','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'dataset':out,'root_admitted_written_facets':27,'canonical_written_document_families':len(episodes),'generated_companion_facets_quotiented':27-len(episodes),'independent_training_examples':0,'effective_independent_training_sample_size':0,'model_features_emitted':False,'learned_policy_run':False,'native_or_formal_proof_replays':0,'source_replays':0,'deterministic_native_replay_available':False,'source_guards_full_proofs_alternate_routes_preserved':True,'useful_partial_written_forest_records':len(episodes),'holdout_metrics':'Not evaluated: no replayable construction-action dataset or learned policy. Whole-document/source-ancestry/campaign groups must remain together if later native traces are extracted.','readiness_gate':{'supervised_learning':False,'return_conditioned_learning':False,'reinforcement_learning':False,'reason':'Opaque written proofs and companion receipts are not independent executable action examples; no temporal/whole-lineage gain or calibrated score exists'},'automatic_promotions':0}
print(write('adjudicated-written-proof-forests-receipt-v1.json',report))
