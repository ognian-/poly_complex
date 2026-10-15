from pathlib import Path
from hashlib import sha256
import json,datetime
D=Path(__file__).resolve().parent; ROOT=D.parents[2]
def pin(p):
 p=Path(p); b=p.read_bytes();return {'path':str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),'sha256':sha256(b).hexdigest(),'bytes':len(b)}
seal=json.load(open(ROOT/'campaign-code/theory417/analytic/seal-v1.json')); checked=[]
for row in seal['files']:
 p=Path(row['path']); b=p.read_bytes(); assert sha256(b).hexdigest()==row['sha256'] and len(b)==row['bytes'];checked.append(row['path'])
records=json.load(open(ROOT/'campaign-code/theory417/analytic/proposed-records-v1.json'))['records']
assert len(records)==25
families={
 'physical':'peer-integral-input; original quadratic-y guards retained; no independent physical reproof here',
 'observer':'independent Hessian/contraction reconstruction; changed inverse outputs and tail bounds reviewed; nonblocking stale radius comment',
 'mellin':'Gamma/Tonelli/tail reconstruction and fresh changed three-offset public service controls',
 'bits':'quantile/prefix/law-guard review and changed alpha7/4 nesting control',
 'recorder':'peer integral source-program input only; finite fresh bits do not prove infinite iid real names',
 'npt':'CORRECTION_REQUIRED: inherited nonunit trace; normalized selected414--417 endpoints independently positive/NPT/strict descending; no normalized full-gradient claim',
 'quantum':'Hiai primary theorem verified; arbitrary normal spatial ancillary proof reconstructed; fresh current service controls',
 'cable':'independent exact modular spectral gcd/rank proof for actual B/G; inherited cable obstruction kept separate',
 'boundary':'valuation-stratum all-forward proof reconstructed; exact changed powers5,17,64; inverse defect rank3',
 'witt':'independent tensor-product absolute W1 kernels/boundaries; source-scoped positive-length identities retain dt',
 'bidomain':'independent192bit whole-interval Bernstein certificate with alternative infinity-norm remainder and semigroup argument',
 'af':'nine fresh actual same-grade cross-corner coherence controls at amplitude1/3',
 'metric':'peer marking input; no claim that metric refinements override exact B/G clock obstruction',
 'proportional':'inherited changed-generator comparison; unchanged B/G receiver still obstructed',
 'period':'actual target curve substitution independently checked; declared-character cut marking, cup2J/index4 reconstructed; no original marking comparison'}
coverage=[]
for r in records:
 assert r['full_parent_closed'] is False and r['remaining']
 coverage.append({'ordinal':r['ordinal'],'record_id':r['id'],'families':r['semantic_family_ids'],'family_review':[families[x] for x in r['semantic_family_ids']],'disposition':'accept-only-with-NPT-normalization-and-gradient-qualification' if 'npt'in r['semantic_family_ids'] else 'support-reviewed-analytic-components-with-existing-guards-and-peer-input-boundaries','remaining_preserved':r['remaining'],'full_parent_closed':False,'source_record_sha256':sha256(json.dumps(r,sort_keys=True,separators=(',',':')).encode()).hexdigest()})
(D/'coverage-v1.json').write_text(json.dumps({'schema':'Theory417IndependentAnalyticCoverage-v1','rows':coverage,'tests':25,'mathematical_families':15,'independent_experiment_per_consumer':False,'automatic_promotions':0},indent=2)+'\n')
source_freeze=json.load(open(ROOT/'campaign-code/theory417/analytic/source-proposal-freeze-v1.json'));sources=[]
for w in source_freeze['source_windows']:
 p=Path(w['path']);b=p.read_bytes();assert sha256(b).hexdigest()==w['sha256'];sources.append({'path':w['path'],'sha256':w['sha256'],'body_windows_reviewed':w['lines'] if 'lines'in w else 'pinned Hesselholt polynomial Witt body; F4.2-IV/V4.3-II'})
hiai=ROOT/'campaign-code/theory417/analytic/hiai-1805.02050v1.pdf'
source={'schema':'Theory417IndependentAnalyticSources-v1','Hiai':{'url':'https://arxiv.org/pdf/1805.02050v1','pin':pin(hiai),'primary_pdf_verified':True,'anchors':['v1 version5May2018','Example3.6 relative entropy specialization','Theorem4.1(ii) joint convexity','Theorem4.1(iv) normal unital Schwarz monotonicity'],'receiver_guards':['normal positive functionals','general von Neumann algebra','operator-convex f=tlogt','normal UCP residual and spatial tensor extension'],'no_hyperfinite_ancilla_assumption':True},'pinned_other_sources':sources,'read_only_mirror':True,'reading_alone_execution_credit':0,'automatic_promotions':0}
(D/'source-verification-v1.json').write_text(json.dumps(source,indent=2)+'\n')
effort={'schema':'Theory417IndependentAnalyticEffort-v1','unit':'estimated actual substantive agent-minutes; retrospective, not wall-clock or planned duration','estimate_uncertainty':'approximately +/-30%; excludes reading alone, administration, waiting and repeated family bindings','rows':[{'task':'B81 Bernstein and modular spectral obstruction independent implementation','total':2.0,'protected_source_to_execution':0.0},{'task':'Mellin source-kernel/tail reconstruction and changed guarded public probes','total':1.25,'protected_source_to_execution':1.0},{'task':'Hiai CP-floor tensor adapter reconstruction and changed rate controls','total':1.0,'protected_source_to_execution':0.5},{'task':'W1 tensor-complex reconstruction and coefficient correction checker','total':1.5,'protected_source_to_execution':1.5},{'task':'AF actual changed cross-corner pinching controls','total':0.75,'protected_source_to_execution':0.75},{'task':'NPT independent evaluator, defect localization and normalized414--417 repair','total':5.0,'protected_source_to_execution':0.0},{'task':'Observer Hessian, actual cover marking and projective recurrence reconstruction','total':2.0,'protected_source_to_execution':0.0},{'task':'NonintegerGamma quantile law/nesting and current service guards','total':0.75,'protected_source_to_execution':0.0}],'reading_alone':0,'admin':0,'waiting':0,'duplicate_consumer_bindings':0,'automatic_promotions':0}
effort['actual_total']=sum(r['total']for r in effort['rows']);effort['actual_protected']=sum(r['protected_source_to_execution']for r in effort['rows']);effort['protected_fraction']=effort['actual_protected']/effort['actual_total']
(D/'effort-v1.json').write_text(json.dumps(effort,indent=2)+'\n')
required=['independent-exact-receipt-v1.json','independent-quantum-receipt-v2.json','historical-normalized-npt-receipt-v1.json','trace-origin-receipt-v1.json','service-controls-receipt-v1.json']
for name in required:assert json.load(open(D/name))['status'].startswith('PASS') if 'status'in json.load(open(D/name)) else True
packet={'schema':'Theory417IndependentAnalyticReview-v1','status':'complete-advisory-review-with-required-NPT-correction','automatic_promotions':0,'native_composable':False,'full_parent_closures':0,'review_baseline_commit':'43e2b3082c155f0efe962351ec29009ebcaa73a7','reviewed_analytic_seal':pin(ROOT/'campaign-code/theory417/analytic/seal-v1.json'),'all_sealed_input_hashes_verified':len(checked),'reviewed_records':pin(ROOT/'campaign-code/theory417/analytic/proposed-records-v1.json'),'coverage':pin(D/'coverage-v1.json'),'written_review':pin(D/'written-review-v1.md'),'source_verification':pin(D/'source-verification-v1.json'),'effort':effort,'independent_receipts':[pin(D/n) for n in required],'blocking_for_unqualified_original_claims':[{'family':'npt','tests':[9,45],'error':'Inherited raw mass7200061/7200000 violates normalized-state claim','first_introducer':'Theory411 population scaling by fixed reference masses rather than actual corner masses','replacement':'Exact normalized fixed-direction positiveNPT strict descent; final417quotient2.619922939816220471833294268807861080899172795853295984','historical414_416':'Selected endpoints repaired and strictly descending; raw receipts preserved','retained_debt':['Recompute actual normalized-objective full1457direction gradient','Stationarity/global optimum','Full spatial variations','M54 offdiagonal reset extension','Other historical411--413 and unselected search-point claims not exhaustively reaudited']}],'nonblocking_notes':[{'family':'observer','detail':'forward-code comment mentions1e-11 while actual changed tests use1e-10; independent tail bound review supports the larger local radius'}],'peer_input_authority':['physical quadratic-y proof','fullprincipal catalog proof','secondarymetric witnesses','44instruction source allocator'],'root_adjudication_required':True,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
(D/'advisory-packet-v1.json').write_text(json.dumps(packet,indent=2)+'\n')
files=[pin(p) for p in sorted(D.iterdir()) if p.is_file() and p.name!='seal-v1.json']
(D/'seal-v1.json').write_text(json.dumps({'schema':'Theory417IndependentAnalyticReviewSeal-v1','automatic_promotions':0,'files':files,'exclusions':['seal-v1.json self-reference'],'utc':datetime.datetime.now(datetime.timezone.utc).isoformat()},indent=2)+'\n')
print('SEALED',len(files),'files;',len(records),'record coverage;',len(checked),'input seal hashes checked; substantive minutes',effort['actual_total'],'protected',effort['actual_protected'])
