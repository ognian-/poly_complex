"""New actual complete source and current metadata queries after mathematical feedback."""
from pathlib import Path
from collections import Counter,defaultdict
import datetime,gzip,hashlib,json,re,runpy,sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def read(p):
 b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x):
 p=OUT/n;assert not p.exists();b=(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode();p.write_bytes(gzip.compress(b,mtime=0)if p.suffix=='.gz'else b);return pin(p)
bindings=read(OUT/'all716-literal-binding-investigations-v1.json.gz')['rows'];parents=read(OUT/'all30-original-parent-investigations-v1.json');actions=read(OUT/'all22-literal-action-investigations-v1.json.gz');questions=[]
for b in bindings:questions.append(dict(id=b['request_id'],kind='binding',commitment_id=b['commitment_id'],facet_id=b['facet_id'],feedback=b['authored_new375_facet_test']+' '+b['authored_new375_original_parent_test'],complete_original_question_and_guards_ref=pin(OUT/'all716-literal-binding-investigations-v1.json.gz')))
for p in parents:questions.append(dict(id='parent.'+p['commitment_id'],kind='parent',feedback=p['authored_new375_original_receiver_test']))
for a in actions:questions.append(dict(id='action.'+str(a['inventory_ordinal']),kind='action',feedback=a['authored_new375_literal_role_test']))
extra=[
 ('power','Actual original grid scalar power n3 split injection phi_n ti->ti^n Laurent M cube support disjoint Rn primitive Yoneda four extension naturality twisted coefficient residue n4 versus ordinary H3rank4'),
 ('positive-channel','All-input324native face positive uniform-tracial Markov operators preserving81puncture signed incidence signatures forceidentity; nonpositive exact-coboundary matrixhostile retains all85periods'),
 ('entropy','Classical minimum invariant integer exact-period law Shannon log27 stabilizer tangential27face compactperiod1 orbit mixture equality native VNentropy different'),
 ('fine-radial','Original origin0 uncentered multiplication n actual inverse image centers1/(6n) finer3n grid radial square [n]r_n=r[n]; centered origin fails coarsecellguard evenn')]
for k,t in extra:questions.append(dict(id='frontier.'+k,kind='frontier',feedback=t))
freeze=save('after-feedback-question-freeze-v1.json.gz',dict(schema='Theory375IntegralHistoryAfterFeedbackQuestionFreeze-v1',utc=now(),questions=questions,exact_primary_receipts=[pin(OUT/n)for n in ('native-signed-semilinear-power-receipt-v1.json.gz','native-period-rigidity-entropy-receipt-v1.json')],literal_coverage=pin(OUT/'literal-coverage-receipt-v1.json'),automatic_promotions=0))
pool=read(OUT/'physical-source-pool-v1.json.gz')['rows'];idx=defaultdict(list);stop=set('the and or of to in for with actual native full retained source receiver original question guards mathematical pending automatic'.split())
def terms(x):return set(w for w in re.findall(r'[a-z][a-z0-9_]{2,}',json.dumps(x,ensure_ascii=False).lower())if w not in stop and len(w)<40 and not re.fullmatch('[a-f0-9]{20,}',w))
for i,r in enumerate(pool):
 s=r['source']
 for w in terms({k:s.get(k)for k in ('source_claim','inputs','operation','outputs','guards','atlas_hypotheses','cheap_test','residual')}):idx[w].append(i)
proposals=[];prim=[];cache={}
for q in questions:
 scores=Counter()
 for w in terms(q['feedback']):
  for i in idx.get(w,[]):scores[i]+=max(1,100000//(1+len(idx[w])))
 order=sorted(scores.items(),key=lambda z:(-z[1],z[0]));selected=[i for i,s in order[:3]];proposals.append(dict(request_id=q['id'],complete_positive_overlap_order=order,selected_primary_read_ordinals=selected,authority='lexical candidate only'))
 for i in selected:
  if i not in cache:
   reads=[]
   for a in pool[i]['source'].get('anchors',[]):
    p=ROOT/a['path']
    if not p.is_file():reads.append(dict(anchor=a,status='unavailable-primary-input'));continue
    if p.suffix!='.tex':reads.append(dict(anchor=a,status='non-TeX-anchor-unread; no source proof premise',actual_pin=pin(p)));continue
    b=p.read_bytes();lines=b.decode(errors='replace').splitlines();text='\n'.join(lines[a['start_line']-1:a['end_line']]);reads.append(dict(anchor=a,actual_pin=pin(p),digest_agrees=a.get('sha256')in(None,hashlib.sha256(b).hexdigest()),span=text,span_sha256=hashlib.sha256(text.encode()).hexdigest(),read_utc=now()))
   cache[i]=reads
  prim.append(dict(request_id=q['id'],physical_ordinal=i,literal_source_mechanism=pool[i]['source'],actual_afterfeedback_primary_spans=cache[i],original_parent_closed=False))
pp=save('all772-after-feedback-complete-source-proposals-v1.json.gz',dict(freeze=freeze,proposals=proposals,pool=pin(OUT/'physical-source-pool-v1.json.gz'),automatic_promotions=0));sp=save('all772-after-feedback-primary-spans-v1.json.gz',prim)
# Reconstruct exactly the frozen current complete metadata index, using the
# already reviewed function AST closure. No Source/owner imports or openings.
C=runpy.run_path(str(ROOT/'campaign-code/theory368/postchange/current-watch-draft-common-v3.py'));old=C['read']('campaign-code/theory368/postchange/current-watch-draft-execution-plan-root-actual-v1.json');spec=C['pinned'](old['public_definition_spec']);assert C['definition_spec']()==spec;public=C['activate_public_metadata'](spec)
mr=read(ROOT/'campaign-code/theory375/root/metadata/receipt.json');snap=read(ROOT/mr['complete_row_snapshot']['path']);index=public['DeterministicTextIndex'](snap['rows'].values());assert public['seal'](index)==mr['final_complete_index_digest'];families=read(ROOT/'theory368-metadata-family-map-v1.json');lookup={rid:f for f in families['families']for rid in f['exact_metadata_ids']if rid in index.rows}
mq=[]
for name,query in extra:
 result=public['metadata_query'](index,lookup,query,4);mq.append(dict(id=name,actual_query=query,full_complete_result=result,query_utc=now(),Source_instances=0,native_calls=0))
assert public['seal'](index)==mr['final_complete_index_digest'];mp=save('after-feedback-current-metadata-complete-v1.json.gz',dict(schema='Theory375IntegralHistoryNewCurrentMetadataFeedback-v1',freeze=freeze,pinned_original_index=mr['complete_row_snapshot'],index_digest=mr['final_complete_index_digest'],runtime='system Python3.14 pure reviewed AST definitions, exact frozen complete row reconstruction',queries=mq,Source_instances=0,native_calls=0,automatic_promotions=0))
save('after-feedback-search-receipt-v1.json',dict(schema='Theory375IntegralHistoryAfterActualFeedbackSearch-v1',status='PASS-ADVISORY',utc=now(),requests=len(questions),bindings=716,parents=30,actions=22,frontier=4,physical_source_occurrences=len(pool),selected_unique_primary_occurrences=len(cache),complete_source_proposals=pp,actual_primary_spans=sp,current_metadata=mp,current_metadata_queries=4,Source_instances=0,native_calls=0,mirror_mutations=0,automatic_promotions=0,first_origin_claimed=False,source_theorems_imported=0))
print(json.dumps(dict(status='PASS',requests=len(questions),source_occurrences=len(pool),current_metadata_queries=4,Source_instances=0,primary_occurrences=len(cache))))
