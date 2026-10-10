"""Fresh full-order physical queries after receiver feedback, primary reads.
No source/model/native calls and no mirror mutation. Human authored roles stay separate.
"""
import pathlib,json,gzip,hashlib,re,datetime
P=pathlib.Path(__file__).parent
canonical=lambda x:json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def read(p):b=pathlib.Path(p).read_bytes();return json.loads(gzip.decompress(b)if b[:2]==b'\x1f\x8b'else b)
def digest(x):return hashlib.sha256(canonical(x)).hexdigest()
def pin(p):p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(n,x,gz=False):p=P/n;p.write_bytes(gzip.compress(canonical(x),mtime=0)if gz else canonical(x)+b'\n');return pin(p)
def terms(x):return set(re.findall(r'[a-z0-9][a-z0-9]{2,}',x.lower()))
B=read(P/'517-complete-literal-binding-passes-v1.json.gz')['bindings'];F=read(P/'172-authored-facet-receiver-tests-v1.json')['facets'];A=read(P/'12-complete-literal-action-passes-v1.json')['source_actions'];parents=read(P/'16-primary-parent-passes-v1.json')['parents'];prof=read(P/'authored-source-role-profiles-v1.json')['profiles'];catalog=read(P/'physical-source-catalog-v1.json.gz');R=catalog['records']
qs=[]
for b in B:qs.append(dict(id=f'after-binding-{b["binding_index"]}',literal_receiver=b['literal_current_remaining_operand'],literal_ref=b['literal_binding_ref'],question=b['authored_new_receiver_test'],source_role=b['applied_new_source_role'],changed_feedback=b['question_proposal_probe_feedback']['feedback']))
for f in F:qs.append(dict(id='after-facet-'+f['facet_id'],literal_ref=f['full_literal_receiver_ref'],question=f['authored_new_receiver_test'],source_role=f['source_role']))
for a in A:qs.append(dict(id=f'after-action-{a["inventory_ordinal"]}',literal_ref=a['full_action_ref'],question=a['individually_authored_new_source_receiver_pass'],source_role=a['source_profile_role']))
for p in parents:qs.append(dict(id='after-parent-'+p['commitment_id'],literal_ref=p['parent_ref'],question=p['authored_substantive_parent_pass']))
qs.extend([dict(id='after-CM19-six-support-subfield-norm',question='CM19 six-support Galois orbit stabilizer H order3, degree6 CM fixed subfield, rational descent trace basis and weight3 determinant/norm tensor; primitive type, polarization, ordered wedge signs; cycle algebraicity still missing.',source_role='cm19'),dict(id='after-CM15-local-Weil-phase-stabilizer',question='Actual full rank48 symplectic action, M1 Bruhat finite Gauss versus M2 normalized linear, additive character at finite places2,3,5,31, retained circle-splitting coefficients and numerical common congruence stabilizer. Arithmetic lattice stabilization is not actual theta H1 image or nonzero ordered surface period.',source_role='cmfinite')])
qpin=write('after-feedback-questions-v1.json.gz',dict(schema='Theory374GeometryAfterFeedbackQuestions-v1',time_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),before_constructor=pin(P/'before-constructor-seal-v1.json'),feedback_inputs=[pin(P/f)for f in ['CM15-finite-summary-v1.json','GF4-new-order-summary-v1.json','receiver-local-guards-v1.json','primitive-CM19-polarization-Hodge-supports-v1.json','CM19-six-support-rational-descent-v1.json','translated-Abel-Uc-bn-and-W5-v1.json']]+[pin('campaign-code/theory374/integral-history/higher-extension-and-integral-selector-receipt-v1.json')],queries=qs,automatic_promotions=0),True)
termsR=[terms(canonical(r['record']).decode())for r in R];orders=[];anchors={}
for pool in catalog['pools']:
 inds=[r['index']for r in R if r['path'].startswith(pool['library']+'/')]
 for q in qs:
  ts=terms(canonical(q['question']).decode()+' '+canonical(q.get('literal_receiver','')).decode());ranked=sorted(((len(ts&termsR[i]),i)for i in inds),key=lambda z:(-z[0],R[z[1]]['path'],R[z[1]]['line']));selected=[i for score,i in ranked[:2]if score]
  orders.append(dict(question_id=q['id'],library=pool['library'],question_sha256=digest(q),full_eligible_order=[[i,s]for s,i in ranked if s],selected_record_indices=selected))
  for i in selected:
   for an in R[i]['record'].get('anchors',[]):
    if all(k in an for k in ['path','start_line','end_line']):anchors.setdefault((an['path'],an['start_line'],an['end_line']),[]).append(dict(question_id=q['id'],catalog_index=i,expected_sha256=an.get('sha256'),role='post-feedback-ranked-proposal-primary-read'))
# Explicit authored profile guards are read again after the changed receivers.
for role,p in prof.items():
 for rec in p['source_records']:
  for an in rec['source_anchors']:
   anchors.setdefault((an['path'],an['start_line'],an['end_line']),[]).append(dict(authored_role=role,catalog_index=rec['catalog_index'],expected_sha256=an.get('sha256'),role='authored-exact-source-guard-after-feedback'))
 for an in p['all_extra_source_spans']:
  anchors.setdefault((an['source']['path'],an['start_line'],an['end_line']),[]).append(dict(authored_role=role,expected_sha256=an['source']['sha256'],role='explicit-primary-derivation-after-feedback'))
opin=write('after-feedback-source-orders-v1.json.gz',dict(schema='Theory374GeometryAfterFeedbackFullPhysicalOrders-v1',questions=qpin,catalog=pin(P/'physical-source-catalog-v1.json.gz'),query_results=orders,rank_rule='actual updated literal receiver plus authored changed-feedback probe; full positive-overlap eligible order beforecap2perpool',automatic_promotions=0),True)
reads=[];missing=[]
for (path,lo,hi),uses in sorted(anchors.items()):
 f=pathlib.Path(path)
 if not f.is_file():missing.append(dict(path=path,start_line=lo,end_line=hi,uses=uses));continue
 b=f.read_bytes()
 try:ls=b.decode().splitlines();enc='utf8'
 except UnicodeDecodeError:ls=b.decode('latin1').splitlines();enc='latin1lossless'
 assert hi<=len(ls),(path,hi,len(ls))
 pp=pin(f);match=all(not u.get('expected_sha256')or u['expected_sha256']==pp['sha256']for u in uses);assert match,path
 reads.append(dict(source=pp,start_line=lo,end_line=hi,literal_lines=ls[lo-1:hi],encoding=enc,uses=uses,digests_match=match))
rpin=write('after-feedback-primary-source-reads-v1.json.gz',dict(schema='Theory374GeometryActualPrimaryReadsAfterFeedback-v1',orders=opin,reads=reads,missing=missing,source_mirror_mutations=0,automatic_promotions=0),True)
receipt=dict(schema='Theory374GeometryPostFeedbackSourceReceipt-v1',status='complete-actual-primary-source-pass',question_freeze=qpin,complete_orders=opin,primary_reads=rpin,questions=len(qs),physical_query_calls=len(orders),full_literal_binding_queries=517,individually_authored_facet_queries=172,all16parent_queries=16,all12literal_action_queries=12,changed_focus_queries=2,source_pool_denominators=[p['total_records']for p in catalog['pools']],actual_primary_spans=len(reads),missing_primary_spans=len(missing),all_pin_checks_passed=True,ranked_proposals_not_source_applications=True,authored_profiles_are_receiver_local_applications=True,root_current_metadata=pin('campaign-code/theory374/root/metadata/receipt.json'),source_model_native_calls=0,automatic_promotions=0)
write('after-feedback-source-receipt-v1.json',receipt);print(json.dumps({k:receipt[k]for k in ['status','questions','physical_query_calls','actual_primary_spans','missing_primary_spans','source_pool_denominators']}))
