from pathlib import Path
import json,hashlib,datetime
D=Path(__file__).parent
def read(p):return json.load(open(p))
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
def ref(n,ptr):return dict(manifest=pin(D/n),json_pointer=ptr)
X=read(D/'family-results-v1.json');F=X['families'];M=X['test_families']
def consumers(ks):return [int(o)for o,fs in M.items()if set(fs)&set(ks)]
programs=[('probe_hyperelliptic_BT1_v1.py','hyperelliptic-BT1-output-v1.json',['hermitian','a5']),('probe_mixed_charts_v1.py','mixed-normal-charts-output-v1.json',['mixed']),('probe_same_W_cross_Atiyah_v1.py','same-W-cross-Atiyah-output-v1.json',['w']),('probe_CM19_RM_isogeny_v1.py','CM19-RM-isogeny-output-v1.json',['cm19']),('probe_CM15_projective_v1.py','CM15-projective-Kummer-output-v1.json',['cm15']),('probe_cubic_third_order_v1.py','cubic-third-order-output-v1.json',['cubic']),('probe_C11_higher_Bockstein_v1.py','C11-higher-Bockstein-output-v1.json',['c11']),('probe_node_cusp_Abel_v1.py','node-cusp-Abel-family-output-v1.json',['conductor']),('probe_CM11_arithmetic_HS_v1.py','CM11-arithmetic-HS-output-v1.json',['cm11'])]
er=[]
for prog,out,ks in programs:
 assert read(D/out)['status']=='PASS'
 er.append(dict(program=pin(D/prog),result=pin(D/out),invocation=['./campaign-code/theory361/run-python.sh',str(D/prog)],exit_code=0,status='PASS',family_ids=ks,classification='Separately callable bounded exact checker',mathematical_claims_require_written_derivation=True,root_adjudicated=False,automatic_promotions=0))
save('execution-v1.json',dict(schema='Theory417GeometryExecution-v1',rows=er,source_mirror_read_only=True,unchanged_replay_credit=0,native_ports=0,native_compositions=0,automatic_promotions=0))
source_rows=[]
raw=read(D/'source-read-pins-v1.json')['rows']
rowspec=[('2102.05016v3',['w'],'Finite-complex Atiyah cocycle and connection gauge homotopy on the actual same-W resolution; the cross-Ext algebra was conceived internally.',12),('1101.5847v2',['conductor'],'Same-curvature point-ideal matrix factorization and its parameter guard; no global Cech MF theorem is transferred to ordinary same-W RHom.',4),('2609.21287v1',['mixed'],'Actual fixed-ring descent on all 64 graph-quotient affine charts, invariant monomial multiplication, normality and free-action guard.',20),('2610.06518',['mixed','cm19'],'Actual polarized-lattice covolume (1,4,4) and CM19 correspondence degree through its Rosati norm. The source version is unresolved and the actual equations are independently derived.',15),('2609.23722v1',['conductor'],'Determinant exact-sequence calculation on the actual flat Abel family, retaining its constant line.',6),('Milne-LEC',['cm11'],'Finite-field cohomological dimension one, procyclic H1 coinvariants, and the actual divisible Frobenius-minus-one calculation in two separately specified cohomological degrees.',10)]
for sid,ks,mech,units in rowspec:
 if sid=='2609.23722v1':
  sp=read(D/'node-Abel-source-read-freeze-v1.json')['pins'][0];sh=sp['sha256'];rp=pin(D/'node-Abel-source-read-freeze-v1.json')
 elif sid=='Milne-LEC':
  sp=pin(D/'sources/Milne-LEC.pdf');sh=sp['sha256'];rp=pin(D/'sources/Milne-LEC-read-pin-v1.json')
 else:
  sp=next(x for x in raw if x['source_id']==sid);sh=sp['canonical_body_sha256'];rp=pin(D/'source-read-pins-v1.json')
 cid=sid.split('v')[0] if sid[0].isdigit()else sid
 source_rows.append(dict(source_id=sid,canonical_source_id=cid,aliases=sorted(set([sid,cid,'arXiv:'+cid]))if sid[0].isdigit()else['Milne-LEC','J.S. Milne Lectures on Etale Cohomology','https://www.jmilne.org/math/CourseNotes/LEC.pdf'],canonical_body_sha256=sh,source_pin=sp,read_manifest=rp,mechanism=mech,family_ids=ks,consumer_test_ordinals=consumers(ks),implementation_units_estimated=units,new_body_credit=0,root_canonical_body_dedup_required=True,source_read_alone_has_execution_credit=False,automatic_promotions=0))
save('source-mechanism-bindings-v1.json',dict(schema='Theory417GeometrySourceMechanisms-v1',rows=source_rows,canonical_aliases_are_one_body=True,body_credit_requires_root_global_dedup=True,internal_algebra_source_chronology=pin(D/'source-constructor-freeze-v1.json'),guards_only_reads=[pin(D/'CM15-source-choice-freeze-v1.json'),pin(D/'sources/inverse-source-reads-v1.json')],automatic_promotions=0))
follow=[]
for r in source_rows:
 ks=r['family_ids'];follow.append(dict(**{k:r[k]for k in ['source_id','canonical_source_id','aliases','canonical_body_sha256','mechanism','consumer_test_ordinals']},source_kind='exact-primary-source',read=r['read_manifest'],family_ids=ks,next_exact_test=' '.join(F[k]['remaining']for k in ks),guards=[F[k]['falsifier']for k in ks],new_body_credit=0,root_canonical_body_dedup_required=True,source_read_alone_has_execution_credit=False,full_original_source_predicate_closed=False,automatic_promotions=0))
save('new-source-followups-v1.json',dict(schema='Theory417GeometrySourceFollowups-v1',followups=follow,automatic_promotions=0))
tasks=[('Actual mixed invariant charts, multiplication and polarization',33,27,['2609.21287v1','2610.06518']),('Actual same-W cross Ext and local Atiyah/gauge cocycles',25,12,['2102.05016v3']),('Actual A5/J7 full de Rham modules and embedded source kernel',18,0,[]),('Actual CM19 quotient correspondence and degree',12,8,['2610.06518']),('Actual CM15 complete projective Kummer source',10,0,[]),('Actual cubic full mixed third-order obstruction',10,0,[]),('Actual C11 higher Bockstein coordinate probes',8,0,[]),('Actual CM11 arithmetic Hochschild-Serre kernel',12,10,['Milne-LEC']),('Actual node/cusp flat Abel family, curvature and theta',12,10,['1101.5847v2','2609.23722v1']),('Cross-lane receiver comparisons and inverse criterion guards',4,0,[])]
total=sum(t[1]for t in tasks);protected=sum(t[2]for t in tasks)
save('effort-ledger-v1.json',dict(schema='Theory417GeometryEffort-v1',planned=dict(total=150,protected=75),actual_estimate_unit='Estimated substantive mathematical research and implementation task unit, not wall-clock minutes',tasks=[dict(task=t,substantive_units=n,paper_to_execution_units=p,sources=s)for t,n,p,s in tasks],total_substantive_units=total,paper_to_execution_units=protected,paper_fraction=protected/total,excluded=['Reading and queries alone','Administrative assembly and repeated consumer rows','Peer/root computations and the source-surprise determinant probe','Completed predecessor inputs','Mathematics developed internally before a nearby source was read','New source-body credit before root canonical deduplication'],allocation_note='Prospective 75 source units became 67 actual estimated implementation units. Source/read chronology and mechanism attribution are explicit; internal BT1, cross-Ext, CM15, cubic and Bockstein algebra receives no retrospective source credit.',automatic_promotions=0))
qr=[]
for k,f in F.items():
 qr.append(dict(id='t417-geometry-'+k,question=f['remaining'],proposal=f['result'],fresh_discovery_queries=pin(D/'discovery-query-manifest-v1.json'),source_freeze=pin(D/'source-constructor-freeze-v1.json'),source_ids=[r['source_id']for r in source_rows if k in r['family_ids']],actual_receiver_consumer_test_ordinals=consumers([k]),probe_evidence=f['evidence'],feedback=dict(result=f['result'],remaining=f['remaining'],falsifier=f['falsifier']),peer_only=f['peer_only'],independent_execution_credit=0 if f['peer_only']else'one mathematical family; not one sample per consumer',automatic_promotions=0))
save('question-proposal-probe-feedback-v1.json',dict(schema='Theory417GeometryFeedback-v1',rows=qr,source_and_literature_reading_are_not_promotions=True,automatic_promotions=0))
save('service-candidates-v1.json',dict(schema='Theory417GeometryServiceCandidates-v1',native_ports=0,native_compositions=0,services=[],bounded_reusable_checker_programs=[pin(D/p)for p,_,_ in programs],public_invocations=pin(D/'execution-v1.json'),classification='Separately callable bounded checkers; no exposed runtime services or native composition.',automatic_promotions=0))
tr=[]
for k in ['hermitian','mixed','w','cm19','cm11','conductor','cubic']:
 f=F[k];tr.append(dict(id='t417-geometry-trajectory-'+k,family_id=k,question=f['remaining'],proposed_action=f['result'],actual_probe_evidence=f['evidence'],guard_and_hostile=f['falsifier'],consumer_test_ordinals=consumers([k]),independent_family_count=1,canonical_origin_campaign='theory417',root_manual_adjudication_required=True,training_example_count_not_equal_consumer_count=True,automatic_promotions=0))
save('trajectory-candidates-v1.json',dict(schema='Theory417GeometryTrajectoryAdvisory-v1',families=tr,policy_training_performed=False,reinforcement_readiness_gate=False,root_owns_holdout_and_leakage_evaluation=True,automatic_promotions=0))
save('orthogonal-surprise-comparison-v1.json',dict(schema='Theory417GeometrySurpriseComparison-v1',peer_packet=pin('campaign-code/theory417/source-surprise/advisory-v2.json'),peer_probes=pin('campaign-code/theory417/source-surprise/exact-probes-v1.json'),literal_inverse_retrieval=pin('campaign-code/theory417/source-surprise/literal-retrieval-feedback-v1.json'),geometry_comparisons=[dict(family_id=k,result=F[k]['result'],guard=F[k]['falsifier'])for k in ['w','moment','conic']],peer_execution_credit_in_geometry=0,automatic_promotions=0))
print('metadata ready',total,protected)
