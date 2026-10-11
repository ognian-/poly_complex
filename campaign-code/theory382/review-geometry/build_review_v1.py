from pathlib import Path
import json,gzip,hashlib,collections,datetime
P=Path(__file__).resolve().parent;ROOT=P.parents[2];G=P.parent/'geometry'
def pin(path):
 path=Path(path);b=path.read_bytes();return {'path':str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def load(name):return json.loads((G/name).read_text())
def write(name,x):P.joinpath(name).write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
seal=load('final-seal-v1.json')
for r in seal['files']:
 b=Path(r['path']).read_bytes();assert len(b)==r['bytes'] and hashlib.sha256(b).hexdigest()==r['sha256'],r['path']
source_checks=[]
for name in ['primary-source-reads-v1.json','literal-source-reads-v1.json']:
 for r in load(name):
  raw=Path(r['path']).read_bytes();assert len(raw)==r['bytes'] and hashlib.sha256(raw).hexdigest()==r['sha256']
  literal='\n'.join(raw.decode().splitlines()[r['start_line']-1:r['end_line']]);assert literal.strip()==r['excerpt'].strip(),(name,r['path'],r['start_line'])
  source_checks.append({k:r[k] for k in ['path','bytes','sha256','start_line','end_line']})
bind=json.loads(gzip.decompress((G/'592-binding-coverage-v1.json.gz').read_bytes()))['rows']
inputs=json.loads(gzip.decompress((G/'full-assigned-inputs-v1.json.gz').read_bytes()))
assert len(bind)==592 and len(inputs['incidences'])==592
assert {(r['commitment_id'],r['facet_id']) for r in bind}=={(r['commitment_id'],r['facet_id']) for r in inputs['incidences']}
imap={(i['commitment_id'],i['facet_id']):i for i in inputs['incidences']}
for b in bind:
 i=imap[(b['commitment_id'],b['facet_id'])]
 assert (b['commitment_id'],b['facet_id'])==(i['commitment_id'],i['facet_id'])
 assert b['literal_historical_question']==i['literal_historical_question']
 assert b['literal_historical_completion_test']==i['literal_historical_completion_test']
 assert b['all_context_refs']==i['all_context_refs']
 assert b['full_parent_closed'] is False and b['facet_closed'] is False and b['root_adjudicated'] is False and b['automatic_promotions']==0
 assert b['actual_evaluated_receiver_pass'] and b['receiver_local_application'] and b['new_remaining_operand']
qual={
'integral-boundary-and-original-marked-geometry':'Accept the new cohomological specialization and strict quotient as distinct changed producers. They do not identify any original affine84/95 cochains, integral extensions or physical marking.',
'CM15-Albanese-class-and-actual-map-test':'Accept product-domination vanishing only under all six retained selected rational Hodge-pair guards. Arbitrary non-product-dominated surfaces and genuinely new-H1 covers remain live.',
'nontrivial-compact-moment-and-response':'Accept explicit Maslov-zero disks and local Fredholm regularity with (-J)⊕J and the full moving normal graph. No global count, relative-spin identification, transported bprime or Floer equivalence.',
'CM19-new-fivebranch-quotient-Prym':'Accept zero mixed E–B³ component for product-dominated surfaces under accepted simple/nonisogenous rational Hodge types. A different surface or new-H1 cover remains required.',
'all-order-original-ruled-invariant-jets':'Accept rank≤1 on E×Gm→V and logarithmic-dominance obstruction for smooth reduced-boundary logCY surfaces. Boundary resolution preserves logκ, not necessarily Q-triviality of the resolved log divisor.',
'CM11-full-Frobenius-and-rational-fatness':'Accept exact square/codimension2 primitive rank165 Tate lattice and strict low-degree quotient in retained local markings. All-power integral cycles, physical global marking and proper KS tensor remain missing.',
'native-fullrank-history-phase-and-retained-map':'The geometric changed-producer tests distinguish information lost by rank. No equivalence of original history/operation/metric carriers is supplied.',
'cubic-Fano-incidence-and-index3':'Accept T=9h²−2S. NEW REVIEW REFINEMENT: T comes birationally from the geometrically irreducible ruled surface P(kernel(K→O12)), degree21. No-plane input excludes residual vertical planes. Component splitting is locally answered; use a different producer or justified iterate for outside-V growth.',
'full-derived-and-coefficient-map':'Accept strict etale quotient and integral [2] nonsplitting; scalar coefficient flags are not Nygaard/Cartier/Ainf inputs. Preserve original higher comparison and twisted coefficients.',
'nonseparating-rigidified-gluing-and-extension':'Accept unlabelled degree15 torsion closure and generic separating/nonseparating limits, including deleted-loop degree−1 and multiplicity2. No Chow independence, arbitrary boundary-intersection formula or full marked target.',
'new-moment-logCY-source-variance':'Accept generically finite morphism obstruction with full reduced SNC boundaries in characteristic zero. Use open logκ invariance after resolution; fractional pairs and correspondences are new questions.',
'order3-centering-retains-integral-choice':'Accept only coefficient localization of the completed exact order7 cocycle: Z2 center exists, Z7 one does not. The arithmetic building map and original group identification remain separate producers.',
'ordered-cover-exceptional-H1':'Accept declared new proper smoothing of the fixed six-line central cover and ordinary blowup comparison. H1 cancels; no historic global double-octic or native 84/95 family is inferred.'}
fams=[]
for f,q in qual.items():
 ids=[n for n,r in enumerate(bind) if r['probe_family']==f]
 assert ids
 fams.append({'family':f,'decision':'accept-guarded-family-application-with-review-qualifications','binding_count':len(ids),'binding_ordinals':ids,'mandatory_qualification':q,'all_original_completion_tests_pending':True})
assert sum(x['binding_count'] for x in fams)==592
write('coverage-family-review-v1.json',{'schema':'Theory382GeometryCoverageFamilyReview-v1','counts':{'families':13,'bindings':592,'facets':200,'parents':16,'context_occurrences':sum(len(r['all_context_refs']) for r in bind),'literal_source_actions':12,'completed_binding_inputs':50,'new_completed_scoped_inputs':10},'frozen_payload':pin(G/'full-assigned-inputs-v1.json.gz'),'families':fams,'literal_binding_checks':True,'all_original_parents_pending':True,'automatic_promotions':0})
acts=load('12-literal-source-action-passes-v1.json')['rows'];assert len(acts)==12
assert {r['inventory_ordinal'] for r in acts}=={r['inventory_ordinal'] for r in inputs['source_actions']}
arev=[]
for a in acts:
 q='Accept the actual scoped receiver test and retain every original source hypothesis, literal source action and remaining missing producer.'
 if a['inventory_ordinal'] in [0,1]:q='Accept actual class9h²−2S and review irreducible/birational refinement. Component-splitting question is locally answered; no outside-V seed. Preserve actual proper correspondence and marked residual requirement.'
 if a['inventory_ordinal']==35:q='Accept morphism obstruction. After boundary resolution use logκ invariance rather than Q-triviality of the resolved log canonical divisor; actual affine logCY-Fano and multi-Rees hypotheses remain.'
 if a['inventory_ordinal']==41:q='Accept coefficient-local order7 application only. The independently constructed Q2 building map must be pinned by root before composition; scalar-character source does not prove the permutation-module claim.'
 arev.append({'inventory_ordinal':a['inventory_ordinal'],'commitment_id':a['commitment_id'],'decision':'accept-scoped-application-with-remaining-action-pending','mandatory_qualification':q,'source_action_closed':False,'automatic_promotions':0})
write('source-review-v1.json',{'schema':'Theory382GeometrySourceReview-v1','literal_sources':source_checks,'read_spans_digest_and_literal_text_verified':True,'actions':arev,'web_primary_reference':{'url':'https://stacks.math.columbia.edu/tag/01OF','use':'General blowup definition/reference; actual two charts and integral specialization are reconstructed in review.md','not_used_as_integral_Betti_proof':True},'automatic_promotions':0})
records=[]
qs=[
 qual['CM11-full-Frobenius-and-rational-fatness'],
 qual['full-derived-and-coefficient-map'],
 qual['CM15-Albanese-class-and-actual-map-test']+' '+qual['CM19-new-fivebranch-quotient-Prym'],
 qual['ordered-cover-exceptional-H1'],
 qual['nontrivial-compact-moment-and-response'],
 qual['nonseparating-rigidified-gluing-and-extension'],
 qual['new-moment-logCY-source-variance'],
 qual['cubic-Fano-incidence-and-index3']]
for r,q in zip(load('candidate-records-v1.json')['scoped'],qs):records.append({'id':r['id'],'verdict':'accept-scoped-with-mandatory-qualifications','qualification':q,'authority':'independently reconstructed exact computation and/or written receiver-local proof, with explicitly named geometric imports; not formally verified','whole_parent_closed':False,'automatic_promotions':0})
contracts=load('proposed-checked-services-v1.json')
for r in contracts['services']:
 r['evidence'] += [pin(P/'review.md'),pin(P/'independent-checks-v1.json'),pin(P/'service-checks-v1.json')]
 r['authority']='Separately callable exact checker on declared pinned receiver; reviewed mathematics and named geometric imports remain distinct; no native composition'
 r['reviewed_v1_entrypoint_accepted']=True
write('proposed-checked-services-reviewed-v1.json',contracts)
write('paper-execution-effort-v1.json',{'actual_substantive_units':1.5,'actual_paper_to_execution_units':0.5,'basis':'Independent source-to-actual-divisor/cochain reconstruction and reviewed bounded service contracts; no extra discovery-family count. Other effort: receiver-local proofs, G8 refinement and full continuity/source-action adjudication.','native_composition_added':0,'existing_new_services_reviewed':2,'automatic_promotions':0})
write('review-v1.json',{'schema':'Theory382GeometryReview-v1','baseline':'b1ce8f30562c0c5f83ceb86e61368e4c92971905','input_seals':[pin(G/'primary-seal-v1.json'),pin(G/'final-seal-v1.json')],'overall':'accept-eight-scoped-results-with-mandatory-qualifications; accept-two-sealed-v1-service-entrypoints','records':records,'services':[{'id':r['id'],'decision':'accept-sealed-v1-guarded-entrypoint','implementation':r['implementation'],'dependencies':r['dependencies'],'timeout_seconds':r['timeout_seconds'],'receipt':pin(P/'service-checks-v1.json'),'native_composable':False,'automatic_promotions':0} for r in contracts['services']],'major_qualifications':['G7 logKodaira invariance after boundary resolution, not automatic Q-triviality on resolved model','G8 new local completion: residual is geometrically irreducible and birational to image; no outside-span component in this family','G4 declared new smoothing of fixed central cover, not historical unspecified global family or analytic period evaluator','G6 generic boundary multiplicities only, no global Chow independence'],'independent_checks':pin(P/'independent-checks-v1.json'),'coverage':pin(P/'coverage-family-review-v1.json'),'source_review':pin(P/'source-review-v1.json'),'review_proof':pin(P/'review.md'),'source_files_and_sealed_artifacts_verified':True,'root_adjudicated':False,'automatic_promotions':0})
write('seal-v1.json',{'schema':'Theory382GeometryReviewSeal-v1','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':[pin(q) for q in sorted(P.iterdir()) if q.is_file() and q.name!='seal-v1.json'],'status':'COMPLETE-ADVISORY-REVIEW','root_adjudicated':False,'automatic_promotions':0})
print('SEALED geometry review: eight records, two services, 592 bindings, twelve source actions')
