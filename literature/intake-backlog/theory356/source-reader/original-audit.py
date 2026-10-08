import sys,json,hashlib,collections
from pathlib import Path
R=Path('/home/ogi-agent/github/poly_complex');sys.path.insert(0,str(R/'apoly'));import september_intake as I
O=Path('/tmp/theory356-backlog')
def pin(p):
 p=Path(p);return {'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
def load(root):
 root=R/root; manifests=I.load_shard_manifests(root);rr,cc=I.load_recorded_rows(root,manifests); rh=I.resolve_revisions(rr,'paper_id','reading');ch=I.resolve_revisions(cc,'mechanism_id','mechanism');am=I.read_json(root/'assignments-manifest.json');ass={};sources={}
 for p in am['assignments']:
  a=I.read_json(p['path']); ass[a['assignment_id']]=a;sources.update({s['paper_id']:s for s in a['sources']})
 return {'root':str(root),'manifests':manifests,'raw_readings':rr,'raw_cards':cc,'reads':rh,'cards':ch,'sources':sources,'assignments':ass}
libs={n:load('literature/'+n) for n in ['september-2026','october-2026-high-value']};S=libs['september-2026'];T=libs['october-2026-high-value']
ikm=I.read_json(R/'literature/september-2026/snapshots/phase-ik-manifest.json');ikledger=I.read_jsonl(R/'literature/september-2026/snapshots/phase-ik-reading-ledger.jsonl');ikreads={r['paper_id']:r for r in ikledger if r['status']!='pending'};ikcards={r['mechanism_id']:r for r in I.read_jsonl(R/'literature/september-2026/snapshots/phase-ik-mechanism-backlog.jsonl')}
IK=I.digest(S['manifests'][:471])==ikm['validated_shard_manifest_digest']; assert IK
new_ids=set(S['reads'])-set(ikreads)
combined=dict(S['cards']);combined.update({k:c for k,c in T['cards'].items() if k not in combined})
def stat(d,read_ids=None):
 rh=d['reads'];ch=d['cards'];src=d['sources'];ids=set(rh) if read_ids is None else set(read_ids);ch={k:c for k,c in ch.items() if c['paper_id'] in ids}; bypaper=collections.defaultdict(list)
 for c in ch.values():bypaper[c['paper_id']].append(c)
 rows=[]
 for p in sorted(ids):
  r=rh[p];cs=bypaper[p];s=src[p]; rows.append({'paper_id':p,'assignment_id':r['assignment_id'],'title':s.get('title'),'reading_depth':r['reading_depth'],'reading_sha256':I.digest(r),'source_collection':s.get('collection'),'family_id':s.get('family_id'),'main_results':len(r['main_results']),'proof_map':len(r['proof_map']),'cards':len(cs),'contact_rows':sum(len(c['atlas_hypotheses']) for c in cs),'limitations':r['limitations'],'unread_parts':r['unread_parts']})
 cnt=lambda pred:sum(pred(r) for r in rows)
 return {'records':len(rows),'depths':dict(sorted(collections.Counter(r['reading_depth'] for r in rows).items())),'cards':len(ch),'contact_rows':sum(len(c['atlas_hypotheses']) for c in ch.values()),'papers_with_cards':cnt(lambda r:r['cards']>0),'papers_without_cards':cnt(lambda r:r['cards']==0),'papers_without_contacts':cnt(lambda r:r['contact_rows']==0),'papers_zero_cards_with_results':cnt(lambda r:r['cards']==0 and r['main_results']>0),'papers_zero_cards_with_proof_map':cnt(lambda r:r['cards']==0 and r['proof_map']>0),'papers_cards_without_contacts':cnt(lambda r:r['cards']>0 and r['contact_rows']==0),'papers_one_card':cnt(lambda r:r['cards']==1),'papers_one_card_multi_results':cnt(lambda r:r['cards']==1 and r['main_results']>1),'papers_cards_less_than_results':cnt(lambda r:r['cards']<r['main_results']),'papers_cards_less_than_proof_map':cnt(lambda r:r['cards']<r['proof_map']),'rows':rows}
sets={'september_current':stat(S),'september_phase_ik_pending_now_read':stat(S,new_ids),'october_current':stat(T),'october_new_exact_ids':stat(T,set(T['reads'])-set(S['reads']))}
changed_ik_readings=[p for p,r in ikreads.items() if r['reading_receipt_sha256']!=I.digest(S['reads'][p])]
changed_ik_cards=[k for k,r in ikcards.items() if I.digest(r)!=I.digest(S['cards'][k])]
wave_ids={p for p,s in T['sources'].items() if not p.startswith('openai-math:')};openai_ids=set(T['reads'])-wave_ids
sets['october_waves']=stat(T,wave_ids);sets['october_openai']=stat(T,openai_ids)
summary={'repo_commit':'9982cc20a3544dde6f7e84f5b74e48cdcbd57c6c','phase_ik_prefix_471_digest_matches':IK,'phase_ik':{'reading_count':len(ikreads),'cards':len(ikcards),'contact_rows':sum(len(c['atlas_hypotheses']) for c in ikcards.values())},'current_reading_keys_by_library':len(S['reads'])+len(T['reads']),'current_unique_paper_ids':len(set(S['reads'])|set(T['reads'])),'overlap_paper_ids':len(set(S['reads'])&set(T['reads'])),'unique_ids_after_ik':len((set(S['reads'])|set(T['reads']))-set(ikreads)),'distinct_cards_current':len(combined),'distinct_cards_new_after_ik':len(set(combined)-set(ikcards)),'changed_phase_ik_reading_heads':len(changed_ik_readings),'changed_phase_ik_card_heads':len(changed_ik_cards),'combined_contact_rows':sum(len(c['atlas_hypotheses']) for c in combined.values()),'libraries':{n:{'validated_manifests':len(d['manifests']),'validated_manifests_sha256':I.digest(d['manifests']),'reading_heads_sha256':I.digest([d['reads'][k] for k in sorted(d['reads'])]),'card_heads_sha256':I.digest([d['cards'][k] for k in sorted(d['cards'])]),'raw_readings':len(d['raw_readings']),'raw_cards':len(d['raw_cards'])} for n,d in libs.items()},'partitions':{k:{a:b for a,b in v.items() if a!='rows'} for k,v in sets.items()},'boundary_pin':pin(R/'literature/september-2026/snapshots/phase-ik-manifest.json'),'schema_pin':pin(R/'apoly/september_intake.py')}
(O/'coverage-summary.json').write_text(json.dumps(summary,indent=2,sort_keys=True)+'\n')
(O/'coverage-rows.json').write_text(json.dumps({k:v['rows'] for k,v in sets.items()},indent=2,sort_keys=True)+'\n')
(O/'changed-phase-ik.json').write_text(json.dumps({'reading_ids':changed_ik_readings,'card_ids':changed_ik_cards},indent=2)+'\n')
print(json.dumps(summary,indent=2,sort_keys=True))
