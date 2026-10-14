from pathlib import Path
import json,hashlib,datetime,urllib.request
D=Path(__file__).parent
G=Path('campaign-code/theory412/geometry');M=Path('campaign-code/theory412/root/marking')
def read(p):return json.loads(Path(p).read_text())
def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def put(name,obj):(D/name).write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n')
def check(ref):
 actual=pin(ref['path']);assert actual['bytes']==ref['bytes'] and actual['sha256']==ref['sha256'],ref['path'];return actual
seals=[]
for p in [G/'seal-v1.json',M/'seal-v1.json']:
 d=read(p);refs=d['files']+([d['packet']] if 'packet' in d else []);[check(r) for r in refs];seals.append({'seal':pin(p),'verified_count':len(refs)})
source_rows=[]
for r in read(G/'source-read-pins-v1.json')['reads']:
 ref=check(r['pin']);source_rows.append({'pin':ref,'anchors_read':r['lines'],'mechanism':r['mechanism'],'disposition':'source-scoped mechanism and receiver hypotheses checked; no automatic transfer'})
for r in read(M/'exact-source-reads-v3.json')['rows']:
 actual=pin(r['local_read_cache']);assert actual['sha256']==r['sha256'] and actual['bytes']==r['bytes'];source_rows.append({'id':r['id'],'url':r['url'],'cache_pin':actual,'anchor_read':r['anchor'],'disposition':'primary source checked by web extractor; local cached full PDF digest verified; full PDF not redistributed'})
u='https://www.math.uni-bonn.de/people/huybrech/ErratumK3.html';b=urllib.request.urlopen(u,timeout=30).read();assert b'H^{1,1}' in b
source_rows.append({'url':u,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'anchor':'Math item 2, p111, H11 is not a holomorphic subbundle','disposition':'The reviewed argument uses local exponential sequence and the holomorphic Hodge filtration, avoiding the erroneous subbundle step.'})
put('source-check-v1.json',{'schema':'Theory412IndependentGeometrySourceCheck-v1','status':'PASS','sealed_primary_integrity':seals,'rows':source_rows,'source_quotes_reproduced':False,'automatic_promotions':0})
family=read(G/'family-results-v1.json')['families'];records=read(G/'proposed-records-v1.json')['records']+read(M/'proposed-records-v1.json')['records']
basequals=['Receiver-local written proof and exact computation only; root adjudication is required. No automatic promotion, native composition, formal Lean authority or broad-parent closure.','Inherited completed operands are inputs, not independent discovery credit.']
q={
'w':'The q<=2 Ext truncation is justified only on the computed codimension-two Cohen–Macaulay completed charts. Support dimension alone gives no global truncation; local extension length8 and torsion20 give no global Ext dimension.',
'hermitian':'The later Frobenius-square control supersedes the raw candidate-degree label: b=0 and degree1323 are established on the actual inherited circulant receiver. Expanded half-map/kernel/delta7/detector remain.',
'moment':'The rank64 formula requires a nonzero integer vector (g>0). At g=0 the trivial system has free rank128. The32 torsion summands are nonzero only for g>1; g=1 gives none. Original ambient Floer/brane/Novikov data are not supplied.',
'mixed':'Current late-peer input completes the mixed congruence image, index36, polarization(1,1,1,3,12), and the intersection equal to full Eplus[2] of order4. The missing operand is its named geometric torsion graph/marking, descent and global comparison; do not reopen the intersection order. Separate breadth review is required for the mixed lattice/analytic operands.',
'conic':'The all-order original-a local result is now a completed input. It uses the exact rho18 premise, not a generic lower bound or finite-jet inference. The base excludes0,+1,-1 and the selected etale branch is retained; global monodromy/action and relative18/special84/integral134 remain.',
'chow':'The fixed36-divisor relation lattice has22 explicit principal-function basis recipes. The old24-input service is historical and does not delimit this new36-input service. Neither service constructs arbitrary CH2 or all174 catalog relations.',
'pd':'The peer PD/Cartier and AS3 statements are source-and-interface checked here only. Their actual independent mathematical reconstruction is the sibling breadth review; smooth CM lattices cannot replace singular Witt/AS3/solid receivers.',
'cm11':'The28 A1 points are geometric, not28 closed finite-field centers. Zero exceptional CH1 push does not determine higher Gysin terms, a Bockstein preimage or the55-term detector.',
'a5':'Integral splitting idempotents and actual Hodge characters justify valuation exponents; unit coefficients and the original marked integral basis are not supplied by the rational comparison source.',
'c11':'The exact formula is on the smooth J11 crystal after unramified splitting, with arithmetic semilinear convention and actual Hodge type; it does not identify original singular W4 or AS3 lattices.',
'cm15':'Full norm-one Hodge torus and divisor generation concern powers of the actual primitive X15 only. Universal push-zero concerns the specified balanced A10 enlargement and surjective homomorphisms, not arbitrary mixed correspondences.',
'cm19':'The all-height conclusion is a limitation of any finite set of these congruence filters. It is not a global donor exclusion and the progression points are not asserted to carry characteristic-zero CM factors.',
'conductor':'The local basis change and nonzero first-jet extension are completed; simultaneous global rigidification, determinant-theta transitions and universal15/6 comparisons remain. This curve is not W.',
'octic':'The Segre degree8 and toric divisors belong to the actual transverse(q,z8) receiver. They are not identified with original globally marked octic leaf charts or exceptional labels.',
'cubic':'The selected component is weak del Pezzo of degree2, with an actual(-2) conic. Its old cohomology class remains in span; no new H4 generator follows.'}
family_evidence={k:['families-output-v1.json','proof-notes-v1.md'] for k in family}
family_evidence.update({'hermitian':['weighted-trace-output-v1.json','proof-notes-v1.md'],'conic':['marking-output-v1.json','proof-notes-v1.md'],'chow':['marking-output-v1.json','service-output-v1.json','proof-notes-v1.md'],'mixed':['marking-output-v1.json','divisor-poles-output-v1.json','proof-notes-v1.md'],'pd':['source-check-v1.json','proof-notes-v1.md']})
familydepth={k:'fresh independent exact family reconstruction plus written proof and receiver/source-hypothesis audit' for k in family}
familydepth['hermitian']='one full offdiagonal pair (four deck trace sums), one full Frobenius-square component, independent chart implementation; other primary pairs code/proof audited'
familydepth['cm19']='independent progression proof and exact cyclotomic predicates from supplied trace operand; full F571² census code-reviewed, not rerun'
familydepth['mixed']='independent actual dual transfer, order9 kernel and order81 graph proof; mixed Eplus/PD/AS3 peer components require sibling breadth review'
familydepth['pd']='peer evidence pins, source guards and interface review only; sibling breadth review supplies exact reconstruction'
rows=[]
for r in records:
 n=r['ordinal'];fs=r.get('family_ids',{83:['mixed'],88:['chow'],89:['conic']}[n] if n in [83,88,89] else [])
 stmt=r['statement']
 if 'moment' in fs:stmt='Assume the unipotent coefficient vector is nonzero (g>0); torsion Z/g factors are nonzero only for g>1. '+stmt
 if 'mixed' in fs:stmt+=' The operative late-peer statement also identifies the mixed image congruences and its full Eplus[2] intersection; named geometric labels and descent remain.'
 residual=' '.join(family[k]['remaining'] for k in fs) if n not in [83,88,89] else r['remaining_operand']
 if not isinstance(residual,str):residual=json.dumps(residual,ensure_ascii=False)
 residual=residual.replace('Mixed 2-primary gluing, full134','Named geometric2-torsion graph/marking, descent, full134')
 nxt=r['next_exact_test'].replace('Mixed 2-primary gluing, full134','Named geometric2-torsion graph/marking, descent, full134')
 if n==83:nxt='The full Eplus[2] intersection order4 is completed. '+nxt
 evnames=sorted(set(x for k in fs for x in family_evidence[k]));ev=[pin(D/x) for x in evnames]+[pin(G/'mathematical-precedence-v1.json'),pin(G/'late-peer-producer-precedence-v1.json')]
 rows.append({'ordinal':n,'record_id':r['id'],'classification':'scoped' if len(fs)>1 or n in [83,88,89] else 'accepted-with-explicit-guards','qualified_statement':stmt,'current_residual':residual,'next_exact_test':nxt,'qualifications':basequals+[q[k] for k in fs],'evidence':ev,'primary_evidence':r['evidence'],'independent_review_depth':{k:familydepth[k] for k in fs},'all_source_and_parent_scope_guards_retained':True,'whole_parent_closed':False,'automatic_promotions':0})
assert len(rows)==30 and len({r['ordinal'] for r in rows})==30
put('per-record-review-v1.json',{'schema':'Theory412IndependentGeometryPerRecordReview-v1','records':rows,'record_count':30,'automatic_promotions':0,'root_adoption_required':True})
put('consumer-qualifications-v1.json',{'schema':'Theory412GeometryConsumerQualifications-v1','rows':[{'family':k,'affected_ordinals':[r['ordinal'] for r in records if k in r.get('family_ids',{83:['mixed'],88:['chow'],89:['conic']}.get(r['ordinal'],[]))],'qualification':v} for k,v in q.items()],'automatic_promotions':0})
questions=[]
for p in [G/'new-discoveries-v1.json',M/'new-discoveries-v1.json']:
 for r in read(p)['questions']:questions.append({'id':r['id'],'question':r['question'],'disposition':'retain-pending','qualification':'Completed local operands are inputs; no broader parent closure. For mixed2-primary work, only named graph/marking/descent remains after the full Eplus[2] intersection result.','source_packet':pin(p)})
put('new-question-review-v1.json',{'schema':'Theory412GeometryNewQuestionReview-v1','questions':questions,'automatic_promotions':0})
put('effort-v1.json',{'schema':'Theory412IndependentGeometryReviewEffort-v1','unit':'retrospective bounded review work-unit estimate, not elapsed minutes','review_units':42,'allocation':{'fresh_independent_exact_implementations_and_hostiles':18,'receiver_local_proof_review':12,'exact_source_and_hypothesis_review':6,'record_qualification_and_sealing':6},'primary_discovery_credit':0,'primary_paper_to_execution_credit_claimed':0,'note':'Fresh requested validation of new campaign producers, not unchanged trust replay. Root reconciles review effort separately; repeated consumer applications add no mathematical-family count.','automatic_promotions':0})
checks=['families-output-v1.json','marking-output-v1.json','divisor-poles-output-v1.json','weighted-trace-output-v1.json','service-output-v1.json']
assert all(read(D/x)['status']=='PASS' for x in checks)
put('advisory-review-v1.json',{'schema':'Theory412IndependentGeometryAdvisoryReview-v1','status':'sealed-advisory-review-complete','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'baseline_commit':'07182a66fcb5303cf1746ae851e5e5b76b43e08d','role':'fresh skeptical independent geometry and root-marking mathematical review','record_count':30,'conclusion':'Changed receiver-local core mathematics passes independent reconstruction. The unipotent vector must be nonzero for the rank64 formula; operative degree1323, local-only Ext truncation and completed Eplus[2] intersection must override raw historical labels. Peer PD/AS3 and mixed analytic operands require the sibling breadth review before root integration.','per_record_review':pin(D/'per-record-review-v1.json'),'consumer_qualifications':pin(D/'consumer-qualifications-v1.json'),'new_question_review':pin(D/'new-question-review-v1.json'),'source_evidence':pin(D/'source-check-v1.json'),'proof_notes':pin(D/'proof-notes-v1.md'),'effort':pin(D/'effort-v1.json'),'exact_checks':{x:pin(D/x) for x in checks},'reviewed_guard_corrections':['Nonzero unipotent vector required; g=0 is trivial rank128, g=1 has no nonzero torsion.','Raw CM11 candidate degree superseded by b=0 and degree1323.','Same-W q<=2 is local CM/codimension2, not global support-dimension truncation.','Eplus[2] intersection/order and mixed congruences completed; named graph/marking/descent remains.'],'independent_review_limits':['One complete weighted pair and one square component recomputed; remaining pairs inspected.','CM19 new exact trace predicates reconstructed; full F571² character census not rerun.','Old rho18 and etale-chart premises are admitted inputs; no reproof credit.','Peer PD/Cartier, AS3 and full mixed Eplus require sibling breadth review.'],'automatic_promotions':0,'native_ports':0,'root_adoption_required':True,'no_global_files_changed':True,'no_commits_or_push':True,'full_parent_closed':False})
files=[pin(p) for p in sorted(D.iterdir()) if p.is_file() and p.name!='seal-v1.json']
put('seal-v1.json',{'schema':'Theory412IndependentGeometryReviewSeal-v1','advisory':pin(D/'advisory-review-v1.json'),'files':files,'automatic_promotions':0})
print(json.dumps({'status':'PASS','records':len(rows),'advisory':pin(D/'advisory-review-v1.json'),'seal':pin(D/'seal-v1.json')},indent=2))
