"""Actual new source/current feedback after the compact-ray entropy producer."""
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
query='Integer exact compact period k translation stabilizer tangential subgroup order divides k invariant countable orbit law Shannon minimum entropy gcd27 scalar cochain pullback retained choice fibre'
freeze=save('compact-ray-after-feedback-question-freeze-v1.json',dict(schema='Theory375CompactRayAfterFeedbackFreeze-v1',utc=now(),question=query,actual_new_feedback=pin(OUT/'entropy-scalar-profile-receipt-v1.json'),original_guards='Same324face integer cochains, puncture0 compact(k,0,0,0), G81 actualtranslations. Oppositevariance F_n*. No nativeVNentropy or arbitrary84solver.',automatic_promotions=0))
pool=read(OUT/'physical-source-pool-v1.json.gz')['rows'];idx=defaultdict(list)
def terms(x):return set(re.findall(r'[a-z][a-z0-9_]{2,}',json.dumps(x,ensure_ascii=False).lower()))
for i,r in enumerate(pool):
 for w in terms({k:r['source'].get(k)for k in('source_claim','inputs','operation','outputs','guards','atlas_hypotheses','cheap_test','residual')}):idx[w].append(i)
scores=Counter()
for w in terms(query):
 for i in idx.get(w,[]):scores[i]+=max(1,100000//(1+len(idx[w])))
order=sorted(scores.items(),key=lambda x:(-x[1],x[0]));reads=[]
for i,s in order[:3]:
 row=pool[i];spans=[]
 for a in row['source'].get('anchors',[]):
  p=ROOT/a['path']
  if not p.is_file()or p.suffix!='.tex':spans.append(dict(anchor=a,status='unread-nonTex-or-unavailable-primary'));continue
  b=p.read_bytes();lines=b.decode(errors='replace').splitlines();t='\n'.join(lines[a['start_line']-1:a['end_line']]);spans.append(dict(anchor=a,actual_pin=pin(p),span=t,span_sha256=hashlib.sha256(t.encode()).hexdigest(),read_utc=now()))
 reads.append(dict(physical_ordinal=i,literal_source_mechanism=row['source'],actual_primary_spans=spans,receiver_test='Require actual integer324cochain carrier,81boundary charges,27face compactslice and G81 action before importing an entropy bound. Source coding/divided-difference/replica laws alone have a different sample space and do not prove the stabilizer divisibility statement.',source_proof_imported=False))
source=save('compact-ray-after-feedback-complete-source-and-spans-v1.json.gz',dict(schema='Theory375CompactRayActualSourceFeedback-v1',freeze=freeze,pool=pin(OUT/'physical-source-pool-v1.json.gz'),physical_source_occurrences=len(pool),complete_positive_overlap_order=order,selected_actual_primary_reads=reads,first_origin='Internal mathematical extension first; this source feedback occurs afterward.',automatic_promotions=0))
C=runpy.run_path(str(ROOT/'campaign-code/theory368/postchange/current-watch-draft-common-v3.py'));old=C['read']('campaign-code/theory368/postchange/current-watch-draft-execution-plan-root-actual-v1.json');spec=C['pinned'](old['public_definition_spec']);assert C['definition_spec']()==spec;public=C['activate_public_metadata'](spec)
mr=read(ROOT/'campaign-code/theory375/root/metadata/receipt.json');snap=read(ROOT/mr['complete_row_snapshot']['path']);index=public['DeterministicTextIndex'](snap['rows'].values());assert public['seal'](index)==mr['final_complete_index_digest'];families=read(ROOT/'theory368-metadata-family-map-v1.json');lookup={rid:f for f in families['families']for rid in f['exact_metadata_ids']if rid in index.rows};metadata=public['metadata_query'](index,lookup,query,4);assert public['seal'](index)==mr['final_complete_index_digest']
Owner=runpy.run_path(str(ROOT/'apoly/reviewed_frontier_search.py'))['ReviewedFrontier'];owner=Owner(read(ROOT/'search-current.json'))
try:written=owner.query(query,4);owner.verify()
finally:owner.close()
result=save('compact-ray-after-feedback-current-queries-v1.json.gz',dict(schema='Theory375CompactRayActualCurrentFeedback-v1',utc=now(),freeze=freeze,metadata_index=mr['complete_row_snapshot'],metadata_digest=mr['final_complete_index_digest'],actual_complete_metadata_result=metadata,actual_complete_written383_result=written,written_implementation=pin(ROOT/'apoly/reviewed_frontier_search.py'),config=pin(ROOT/'search-current.json'),source_feedback=source,receiver_adjudication='All matches retain their exact original guards. The ray proof uses local stabilizer/cell arguments. No displayed written/native metadata record provides a changed native producer; no Source owner or constructor has run.',Source_instances=0,native_checker_calls=0,automatic_promotions=0))
print(json.dumps(dict(source_occurrences=len(pool),selected_primary_occurrences=[r['physical_ordinal']for r in reads],metadata_eligible=metadata['eligible_pool_count'],written_eligible=written['eligible_records'],receipt=result)))
