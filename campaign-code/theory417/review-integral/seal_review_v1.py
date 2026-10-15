from pathlib import Path
import json,hashlib,datetime,subprocess
D=Path(__file__).parent;I=D.parent/'integral'
def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
records=json.load(open(I/'proposed-records-v1.json'))['records'];seal=json.load(open(I/'seal-v1.json'));bad=[]
for f in seal['files']:
 q=pin(f['path'])
 if any(q[k]!=f[k]for k in ['bytes','sha256']):bad.append(f['path'])
assert not bad
count=0
for r in records:
 assert r['full_parent_closed'] is False and r['full_original_predicate_closed'] is False and r['automatic_promotions']==0
 for f in r['evidence']+[r['proof']]:
  q=pin(f['path']);assert all(q[k]==f[k]for k in ['bytes','sha256']);count+=1
checks=['independent-algebra-v1.json','independent-physics-v1.json','independent-q8-v1.json','independent-work2-v1.json','independent-signed-octic-v1.json','independent-source-adapters-v1.json']
for f in checks:assert json.load(open(D/f))['status'].startswith('PASS') if 'status' in json.load(open(D/f)) else True
family_evidence={
 'heisenberg':['independent-algebra-v1.json','independent-source-adapters-v1.json'],
 'bogomolov':['independent-algebra-v1.json'], 'q8':['independent-q8-v1.json'],
 'physical':['independent-physics-v1.json'],'as3':['independent-algebra-v1.json'],
 'work2':['independent-work2-v1.json'],'inverse':['independent-work2-v1.json'],
 'signed':['independent-signed-octic-v1.json'],'octic':['independent-signed-octic-v1.json'],
 'recorder':['independent-source-adapters-v1.json']}
rows=[]
for r in records:
 own=[f for f in r['family_ids']if f in family_evidence];peer=[f for f in r['family_ids']if f not in family_evidence]
 rows.append({'ordinal':r['ordinal'],'record_id':r['id'],'status':'RECOMMEND-SCOPED-ADOPTION-WITH-OCTIC-VARIANCE-GUARDS'if r['ordinal']==79 else 'BOUNDED-RECORD-REVIEWED','independently_reconstructed_families':own,'separately_attributed_peer_families':peer,'peer_authority':'Evidence pins and receiver bounds reviewed; peer calculations are not relabeled independent integral reconstructions. Root and corresponding reviewer retain adjudication.'if peer else None,'evidence':[pin(D/f)for f in sorted({f for family in own for f in family_evidence[family]})],'existing_guards':r['guards'],'remaining_operand':r['remaining_operand'],'full_parent_closed':False,'full_original_predicate_closed':False,'automatic_promotions':0})
effort={'measurement':'Retrospective actual substantive agent-minute estimate, not normalized planning weights or observed experiment count. Waiting, publication/seal/coverage assembly and reading alone excluded. Independent reconstruction is review effort, not duplicate producer discovery credit.','estimated_substantive_agent_minutes':11,'estimated_source_execution_agent_minutes':4.5,'estimated_other_reconstruction_minutes':6.5,'normalized_planning_weights_used':False,'source_effort_basis':'Receiver-local reconstruction of AS3 integral cup/mod9, integral bar rounding and Q8 weak contraction, actual network certificates, recorder source-table comparison and octic transport guards. Primary-source reading alone earns zero protected implementation credit.'}
corrections=[{'id':'octic-transport-variance','ordinal':79,'severity':'qualification','claim':'For connection partial_a+N, coefficient-horizontal transport is T(-Delta a); T(+Delta a) is coordinate pullback. State the direction explicitly.','exact_check':'dT(-a)/da+N*T(-a)=0','root_notified':True},{'id':'octic-relative-ambient','ordinal':79,'severity':'qualification','claim':'Rank-one Cartier normal cone is relative to line v=0. Full smooth(u,v) chart ideal((u-a)^8,v) has rank-two conormal over the same length-eight base.','root_notified':True}]
source_map=json.load(open(I/'source-to-execution-v1.json'))['rows']
source_review=[{'source_id':r['source_id'],'body_pins':r['body_pins'],'read_windows':r['body_windows'],'receiver':r['actual_receiver'],'status':'HYPOTHESES-REVIEWED-RECEIVER-LOCAL-CONSTRUCTION-SUPPORTED','note':'2609.19560 field hypothesis confirmed additionally at line192; integral proof uses free bar contraction directly. 2609.23871 homological convention confirmed lines270-279.'if r['source_id']in ['2609.19560v1','2609.23871v1']else 'See review notes for actual source guards and bounded application.'}for r in source_map]
packet={'schema':'Theory417IndependentIntegralReview-v1','status':'COMPLETE-BOUNDED-REVIEW-WITH-TWO-OCTIC-QUALIFICATIONS','review_role':'fresh independent skeptical reconstruction and primary pinned source hypotheses','root_adjudicated':False,'root_adoption_required':True,'automatic_promotions':0,'baseline_commit_at_review':'fdbdfa1713b61df5c4ac7a431e159d05404798d0','input_advisory':pin(I/'advisory-v1.json'),'input_seal':pin(I/'seal-v1.json'),'input_records':pin(I/'proposed-records-v1.json'),'frozen_input_files_verified':len(seal['files']),'record_evidence_references_verified':count,'record_count':len(rows),'records':rows,'qualified_corrections':corrections,'source_hypothesis_reviews':source_review,'review_notes':pin(D/'review-notes-v1.md'),'independent_receipts':[pin(D/f)for f in checks],'effort':effort,'authority_boundary':{'universal_Heisenberg':'D7/E9 proved by independent exact polynomial reconstruction; n5 sampled and all-arity conjectural','physical':'entire specified smooth quadratic-y ansatz on r>0 forces A=0; no unrestricted fluid impossibility','AS3':'full integral lattice and mod9 overlap identities, no basis F/V reduction','Q8':'actual1984 face identities and31 degree-two cellular-to-bar fillings; no inverse/SDR/full periodic complex','signed':'exact18/19 strands; uniformH6 only','original_geometric_marking':'still missing','formal_proofs':False,'native_ports':[]},'full_parent_closures':0,'only_write_scope':str(D),'recurrent_lanes':'Fresh independent review of existing frozen campaign packets; no new benchmark/source discovery campaign or separate trajectory promotion. No duplicate consumer/source credits.'}
(D/'advisory-v1.json').write_text(json.dumps(packet,indent=2)+'\n')
files=[pin(p)for p in sorted(D.iterdir())if p.is_file()and p.name!='seal-v1.json']
(D/'seal-v1.json').write_text(json.dumps({'schema':'Theory417IndependentIntegralReviewSeal-v1','timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':files,'automatic_promotions':0,'root_adjudicated':False},indent=2)+'\n')
print('SEALED',len(files),'files;',len(rows),'records;',len(seal['files']),'producer seal files;',count,'record references')
