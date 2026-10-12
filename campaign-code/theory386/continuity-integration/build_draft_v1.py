"""Preserve literal evidence and normalize advisory applications; no authority inferred."""
from pathlib import Path
from hashlib import sha256
import json,gzip,collections
R=Path(__file__).resolve().parents[3];D='campaign-code/theory386/';O=D+'continuity-integration/'
cache={}
def read(p):
 if p not in cache:
  b=(R/p).read_bytes();cache[p]=json.loads(gzip.decompress(b) if p.endswith('.gz') else b)
 return cache[p]
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def ref(p,ptr=''):return dict(manifest=pin(p),json_pointer=ptr,full_record_preserved=True)
def save(p,x):
 b=(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode()
 if p.endswith('.gz'):b=gzip.compress(b,mtime=0)
 (R/(O+p)).write_bytes(b)
invp=D+'continuity-prep/generated/operative-inventory-v1.json'; inv=read(invp)
ctxp=D+'continuity-prep/generated/all-context-occurrences-v1.json';ctx=read(ctxp)['contexts']
entries={(r['commitment_id'],r['facet_id']):(i,r) for i,r in enumerate(inv['incidences'])}
specs={
 'geometry':('all592-binding-passes-v1.json.gz','rows','all200-facet-passes-v1.json.gz','rows','all_context_refs'),
 'analytic':('actual-binding-probes-v1.json.gz',None,'actual-facet-probes-v1.json',None,'full_historical_context_refs'),
 'integral-history':('all753-binding-passes-v1.json.gz','rows','all260-facet-passes-v1.json.gz','rows','all_context_refs')}
rows=[];counts={}
for lane,(bn,bk,fn,fk,ck) in specs.items():
 bp=D+lane+'/'+bn;fp=D+lane+'/'+fn;bdoc=read(bp);fdoc=read(fp);bs=bdoc[bk] if bk else bdoc;fs=fdoc[fk] if fk else fdoc
 fidx={r['facet_id']:(i,r) for i,r in enumerate(fs)}
 for j,b in enumerate(bs):
  key=(b['commitment_id'],b['facet_id']);i,original=entries[key];fi,f=fidx[key[1]]
  assert original['operative_assignment_required']
  assert b[ck]==[ctx[k] for k in original['context_indices']],key
  explanation=b.get('actual_evaluated_receiver_pass',b.get('actual_new_receiver_pass',b.get('parent_receiver_application',b.get('receiver_local_application',b.get('parent_local_application')))))
  residual=b.get('new_remaining_operand',b.get('exact_remaining_operand',b.get('parent_remaining_operand',b.get('latest_exact_root_remaining_operand',b.get('remaining_operand',f.get('remaining_operand'))))))
  assert explanation and residual,key
  if lane=='analytic':family='t386-analytic-receiver-group-%02d'%f['family_index']
  elif lane=='geometry':family='t386-geometry-receiver-groups-'+','.join(str(int(q['json_pointer'].rsplit('/',1)[1])) for q in f['new_family_refs'])
  else:family=b['shared_mathematical_family']
  rows.append(dict(commitment_id=key[0],facet_id=key[1],lane=lane,inventory_index=i,inventory_ref=ref(invp,'/incidences/'+str(i)),all_context_indices=original['context_indices'],context_index_document=pin(ctxp),literal_original_and_all_current_contexts_retained=True,primary_binding_pass=ref(bp,('/'+bk if bk else '')+'/'+str(j)),primary_facet_pass=ref(fp,('/'+fk if fk else '')+'/'+str(fi)),shared_mathematical_family=family,actual_receiver_application=explanation,current_residual=residual,supplemental_receiver_evidence=[],review_qualifications=[],status='ADVISORY-ROOT-MATHEMATICAL-REVIEW-REQUIRED',broader_parent_closed=False,facet_closed=False,automatic_promotions=0))
 counts[lane]=dict(bindings=len(bs),facets=len(fs),families=len({r['shared_mathematical_family'] for r in rows if r['lane']==lane}))
keys=[(r['commitment_id'],r['facet_id']) for r in rows];expected={k for k,(_,r) in entries.items() if r['operative_assignment_required']}
assert len(keys)==len(set(keys))==2298 and set(keys)==expected
assert len({f for c,f in keys})==557
aspec={'geometry':('all12-literal-source-action-passes-v1.json','rows','inventory_ordinal'),'analytic':('actual-source-action-probes-v1.json',None,'inventory_ordinal'),'integral-history':('all22-source-action-probes-v1.json.gz','rows','ordinal')}
actions=[]
for lane,(n,key,ik) in aspec.items():
 p=D+lane+'/'+n;x=read(p);rr=x[key] if key else x
 for j,r in enumerate(rr):actions.append(dict(inventory_ordinal=r[ik],commitment_id=r['commitment_id'],lane=lane,exact_action_and_probe=ref(p,('/'+key if key else '')+'/'+str(j)),all_source_anchors_retained=True,root_adjudicated=False,broader_parent_closed=False))
assert sorted(a['inventory_ordinal'] for a in actions)==list(range(46))
save('normalized-binding-coverage-draft-v1.json.gz',dict(root_adjudicated=False,automatic_promotions=0,rows=rows,counts=counts,independent_mathematical_results_not_binding_count=True))
save('source-action-coverage-draft-v1.json',dict(rows=sorted(actions,key=lambda r:r['inventory_ordinal']),automatic_promotions=0))
save('structural-conservation-v1.json',dict(status='PASS',bindings=len(rows),facets=557,parents=len({r['commitment_id'] for r in rows}),historical_contexts=len(ctx),source_actions=len(actions),lane_counts=counts,all_historical_context_refs_exact=True,root_mathematical_review_pending=True,automatic_promotions=0))
print(json.dumps(dict(status='ADVISORY-STRUCTURALLY-COMPLETE',lane_counts=counts,bindings=len(rows),source_actions=len(actions))))
