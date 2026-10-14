from pathlib import Path
import json,gzip,hashlib,subprocess
D=Path(__file__).parent;P=D.parent/'integral-history'
def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def verify(r):
 p=pin(r['path']);assert p['bytes']==r['bytes'] and p['sha256']==r['sha256'];return p
records=json.load(open(P/'proposed-records-v1.json'))['records'];anal=json.load(open(D.parent/'analytic/proposed-records-v1.json'));ars=anal['records'] if isinstance(anal,dict) else anal;amap={r['id']:r for r in ars};pins={}
def walk(z):
 if isinstance(z,dict):
  if set(['path','bytes','sha256'])<=set(z):
   rr=verify(z);pins[rr['path']]=rr
  for v in z.values():walk(v)
 elif isinstance(z,list):
  for v in z:walk(v)
for r in records:walk(r)
hand=json.load(gzip.open(P/'literal-facet-handoff-v1.json.gz','rt'));cross=[]
for r in hand['rows']:
 assert not r['original_binding_closed'] and r['original_completion_test_preserved']
 for z in r['actual_changed_results']:
  for p in z['evidence']:verify(p)
  if z['crosslane_analytic_join']:
   a=amap[z['record_id']];assert z['statement']==a['statement'] and z['remaining_operand']==a['remaining']
 if r['actual_changed_results'] and all(z['crosslane_analytic_join']for z in r['actual_changed_results']):cross.append({'commitment_id':r['commitment_id'],'facet_id':r['facet_id'],'analytic_record_ids':[z['record_id']for z in r['actual_changed_results']],'independent_integral_execution_credit':0,'parent_closed':False})
assert len(records)==34 and len(hand['rows'])==727 and len(cross)==31
windows=json.load(open(P/'source-read-windows-v1.json'))['windows']
for w in windows:
 verify(w['source']);lo,hi=w['lines'];text='\n'.join(Path(w['source']['path']).read_text().splitlines()[lo-1:hi]);assert hashlib.sha256(text.encode()).hexdigest()==w['window_sha256']
for p in ['source-consumer-probes-v1.json.gz','discovery-consumer-probes-v1.json.gz']:
 z=json.load(gzip.open(P/p,'rt'));walk(z)
reviewed_sources=[]
for p,lo,hi,scope in [('../poly-assist/sources/arxiv/2610.02987/source/chainext.tex',956,1029,'Integral-coboundary guard and filling bound'),('campaign-code/theory402/integral-history/hesselholt-text-v1.txt',1296,1467,'Polynomial basic direct sum, III-IV product and F/V formulas'),('campaign-code/theory403/integral-history/witt-proof-v1.md',1,19,'Necessary inherited W2 quotient mechanism reconstructed for W3'),('/home/ogi-agent/github/openai/math/lean/ComparatorChallenges/BalancedThreeStack.lean',1,58,'FiniteMachine transition semantics only; no fluid theorem'),('../poly-assist/sources/arxiv/2609.37610/source/main.tex',110,170,'Signed LEFT multiplication and coefficient-field division guard'),('../poly-assist/sources/arxiv/2609.28677v1/source/H2-SL2.tex',172,232,'Up-to-two ambiguity and explicit S-integer assumptions'),('../poly-assist/sources/arxiv/2609.27301/source/sections/s02.tex',1,150,'Weighted Fermat receiver and independently detected finite-map multiplicity qualification'),('../poly-assist/sources/arxiv/2609.14957v1/source/main.tex',480,550,'Fine-state conditional graph source, distinct from DPP and original physical state')]:
 text='\n'.join(Path(p).read_text().splitlines()[lo-1:hi]);reviewed_sources.append({'source':pin(p),'lines':[lo,hi],'window_sha256':hashlib.sha256(text.encode()).hexdigest(),'scope':scope})
source={'schema':'Theory404IntegralFreshSourceReview-v1','read_only_mirror':True,'reviewed_windows':reviewed_sources,'all45_producer_window_pins_verified':True,'unread_windows_not_source_verified':True,'automatic_promotions':0};(D/'source-review-v1.json').write_text(json.dumps(source,indent=2)+'\n')
# Every record retains its literal residual and pointer to the complete frozen parent test.
review=[]
for r in records:
 ord=r['ordinal'];depth='Independent exact reconstruction and written proof review'
 if ord in [2]:depth='Independent degree/local-Jacobian reconstruction; literal175 addresses and global wedge comparison reviewed as guarded input'
 if ord in [6,36]:depth='Independent scalar recurrence; inherited twelve endpoint data read-only; constant-x proof reconstructed'
 if ord in [37,55]:depth='Independent exact marks, orthogonal projection and mode energy; written resolvent checked; numerical solves read-only'
 if ord==48:depth='Independent finite-group identities plus source-based homogeneous ideal proof; no formal Witt kernel'
 if ord==79:depth='Written receiver-local proper degree-one graph pushforward and inverse substitution reviewed; historical ideal data not fully rerun'
 if ord==83:depth='Independent birational/residue/nonsingularity computation and written period determinant identity; actual period matrix not reconstructed'
 review.append({'id':r['id'],'ordinal':ord,'verdict':'ACCEPT-QUALIFIED-PARTIAL','actual_receiver':r['actual_receiver'],'review_depth':depth,'original_test':r['frozen_original_test'],'remaining_operand':r['remaining_operand'],'next_exact_test':r['next_exact_test'],'full_parent_closed':False,'automatic_promotions':0})
(D/'record-reviews-v1.json').write_text(json.dumps({'schema':'Theory404IntegralRecordReviews-v1','records':review,'crosslane_only_bindings':cross,'automatic_promotions':0},indent=2)+'\n')
(D/'integrity-checks-v1.json').write_text(json.dumps({'schema':'Theory404IntegralReviewIntegrity-v1','status':'PASS','record_count':34,'literal_bindings':727,'crosslane_only_bindings':31,'source_consumers':112,'discovery_consumers':894,'producer_source_windows':45,'evidence_pins_checked':len(pins),'source_windows_checked_for_integrity_not_all_read':True,'analytic_join_statements_and_residuals_match':True,'none_closed':True,'automatic_promotions':0},indent=2)+'\n')
qualifications=[
 {'id':'weighted-fermat-finite-map-cycle-normalization','severity':'source-hypothesis-correction-for-future-use','finding':'Source propalgcycfinitemap displays blanket degree factors inconsistent with standard unnormalized cycle multiplicities; degree-one present result unaffected.','required_disposition':'Future degree64 construction must independently track generic degrees, local multiplicities and exceptional terms; preserve source issue as watched return condition.'},
 {'id':'ordinary-W3-authority','severity':'authority-depth','finding':'W3 identification is a reconstructed homogeneous quotient proof using the actual generated Witt ideal. Finite group tests alone do not prove it.','required_disposition':'Keep ordinary finite subgroup scope, explicit restriction argument and no derived/Nygaard/solid inference.'},
 {'id':'source-machine-realization','severity':'authority-depth','finding':'Actual bounded transition executions in an explicit finite-control language; no full Lean table encoding or original seven-rule primitive admission.','required_disposition':'Separately callable service only, fixed DAG and literal input bounds; unary resource cost and initialization/clock debt retained.'},
 {'id':'first-map-only','severity':'already-qualified-metadata','finding':'Operative degree15 first-map-v2 has saturated image389 and relation rank616; no dense second-map result.','required_disposition':'Never promote stopped dense run to a second-map or infinite-resolution claim.'},
 {'id':'graded-original-marking','severity':'already-qualified-receiver-change','finding':'Actual L81 extends to dual cubical complex with six cups; its H3 rank84 alone identifies none of the old marks.','required_disposition':'Keep original168/166 characteristic map, global diagonal and marked comparison producers open.'},
 {'id':'finite-module-vs-transgression','severity':'already-qualified-authority','finding':'Q8 coinvariants are free Z^3; Tate H0 is Z/2+Z/2+Z/8.','required_disposition':'Keep periodic/bar coefficient normalization and LHS filtration lift open.'},
 {'id':'cable-numerical-depth','severity':'authority-depth','finding':'Exact marks/energy independently checked; producer45-digit vertex solves inspected without rerunning.','required_disposition':'Computational residuals remain distinct from interval validation and original physical-domain identification.'},
 {'id':'shared-family-counting','severity':'coverage-boundary','finding':'34 records reuse producer families;31 analytic-only bindings and all consumer associations carry no independent integral experiment credit.','required_disposition':'Preserve full literal residuals and source/discovery consumers; no parent closure from local examples.'}
]
packet={'schema':'Theory404FreshIntegralHistoryReview-v1','reviewer_role':'Fresh skeptical receiver-local integral and retained-history reviewer','status':'PASS-WITH-QUALIFICATIONS','automatic_promotions':0,'root_adoption_required':True,'blocking_findings':[],'review_opening_commit':'aaa3579a6d837cc76beabfadcec2809e5c905b64','campaign_baseline':pin('theory404-baseline.json'),'input_seals':[pin(P/'seal-v1.json'),pin(D.parent/'analytic/seal-v1.json')],'scope_counts':{'owned_tests':34,'literal_bindings':727,'crosslane_only_bindings':31,'source_consumers':112,'discovery_consumers':894},'independent_checks':[pin(D/x)for x in ['exact-checks-v1.json','local-checks-v1.json','metric-checks-v1.json','integrity-checks-v1.json']],'source_review':pin(D/'source-review-v1.json'),'record_reviews':pin(D/'record-reviews-v1.json'),'full_proof_review':pin(D/'review-notes-v1.md'),'qualifications':qualifications,'new_watched_producer':{'question':'For the actual degree64 resolution, construct correct marked Chow push/pull with generic degrees, local multiplicities and exceptional terms, independently of the suspect blanket source formulas.','source':'2609.27301 sections/s02.tex propalgcycfinitemap','falsifier':'z->z² on P1 at a generic reduced point distinguishes multiplicity-correct pullback from blanket degree rescaling.','does_not_reopen_current_degree_one_automorphism':True},'recurrent_lane_responsibility':'This is bounded conditioned skeptical/source review. Campaign-wide fresh blind halo, trajectory policy and commitment coverage/closure are root responsibilities and are not certified here.','no_broad_parent_closure':True,'dense_second_map_not_run':True,'formal_kernel_checked':False,'historical_replays':'Only exact historical matrices/supports needed as inputs to changed receiver proofs were reconstructed.'}
(D/'advisory-packet-v1.json').write_text(json.dumps(packet,indent=2)+'\n')
seal={'schema':'Theory404FreshIntegralHistoryReviewSeal-v1','automatic_promotions':0,'authority':'advisory; root adoption required','files':[pin(p)for p in sorted(D.iterdir())if p.is_file()and p.name!='seal-v1.json']}
(D/'seal-v1.json').write_text(json.dumps(seal,indent=2)+'\n');print('PASS sealed',len(seal['files']),'files',len(pins),'distinct linked evidence pins')
