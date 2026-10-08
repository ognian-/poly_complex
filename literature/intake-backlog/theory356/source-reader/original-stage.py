exec(open('/tmp/theory356-backlog/audit.py').read().split('summary=')[0])
import os
from datetime import datetime,timezone

def head_locations(d,kind,idfield):
 out={};seen=set()
 for m in d['manifests']:
  for shard in m['shards']:
   key=(shard['path'],shard['sha256'])
   if shard['kind']!=kind or key in seen:continue
   seen.add(key)
   for line,raw in enumerate(Path(shard['path']).read_text().splitlines(),1):
    if not raw.strip():continue
    row=json.loads(raw);out[row[idfield]]={'kind':kind,'path':str(Path(shard['path']).relative_to(R)),'sha256':shard['sha256'],'line':line,'record_sha256':I.digest(row),'validated_sequence':m['sequence']}
 return out
locs={n:{'reads':head_locations(d,'readings','paper_id'),'cards':head_locations(d,'mechanisms','mechanism_id')} for n,d in libs.items()}
entries=[];zero=[];recover=[]
for n,ids in [('september-2026',new_ids),('october-2026-high-value',set(T['reads'])-set(S['reads']))]:
 d=libs[n]
 for p in sorted(ids):
  read=d['reads'][p];source=d['sources'][p];cards=[d['cards'][k] for k in read['mechanism_ids']]
  bucket='has-preserved-mechanisms' if cards else 'zero-card-anchored-proof-map' if read['proof_map'] else 'zero-card-statement-only'
  entry={'schema':'Theory356PostTakeoverSourceEntry-v1','paper_id':p,'library_root':str(Path(d['root']).relative_to(R)),'assignment_id':read['assignment_id'],'title':source.get('title'),'collection':source.get('collection'),'family_id':source.get('family_id'),'entry_kind':bucket,'canonical_reading':locs[n]['reads'][p],'reading_depth':read['reading_depth'],'source_assignment_pin':pin(Path(d['root'])/'assignments'/f"{read['assignment_id']}.json"),'mechanism_refs':[locs[n]['cards'][k] for k in read['mechanism_ids']],'main_result_count':len(read['main_results']),'proof_map_count':len(read['proof_map']),'card_count':len(cards),'contact_rows':sum(len(c['atlas_hypotheses']) for c in cards),'gap_cardinality_flags':{'more_results_than_cards':len(read['main_results'])>len(cards),'more_proof_moves_than_cards':len(read['proof_map'])>len(cards)},'automatic_promotions':0,'fresh_source_reading_claimed':False,'mathematical_completeness_claimed':False,'next_step':'Inspect existing main_results/proof_map semantically against preserved card heads; recover an omitted source relation only with original statement, proof and guard anchors. Cardinalities and contact absence are prioritizers, not semantic verdicts.' if cards else 'Inspect retained anchored local proof relation and original guards; determine candidate mechanism or supported bounded abstention.' if read['proof_map'] else 'Retain the recorded source assertion as a guarded relation question; inspect an actual proof passage only when needed. No proof mechanism or whole-source read is attested by this inventory.'}
  entries.append(entry)
  if not cards:
   q={'schema':'Theory356ZeroCardRelationQuestion-v1','paper_id':p,'source_entry_id':p,'canonical_reading':locs[n]['reads'][p],'current_reading_depth':read['reading_depth'],'original_main_results':read['main_results'],'original_proof_map':read['proof_map'],'original_source_anchors':read['source_anchors'],'original_limitations':read['limitations'],'original_unread_parts':read['unread_parts'],'original_disposition':read['disposition'],'original_reopening_condition':read['reopening_condition'],'source_pin_refs':source['source_files'],'next_step':entry['next_step'],'status':'records-grounded-recovery-question' if read['proof_map'] else 'bounded-source-assertion-with-proof-producer-unread','authority':'advisory-source-scoped-records-audit','automatic_promotions':0,'composable':False,'fresh_source_reading_claimed':False,'independent_verification_claimed':False}
   zero.append(q)
   if read['proof_map']:recover.append(q)
assert len(entries)==2852 and len(zero)==1430 and len(recover)==151
for name,rows in [('post-takeover-entries.jsonl',entries),('zero-card-relation-questions.jsonl',zero),('proof-map-recovery-questions.jsonl',recover)]:
 out=O/name;out.write_bytes(b''.join(I.canonical_bytes(r)+b'\n' for r in rows));os.chmod(out,0o444)
manifest={'schema':'Theory356PostTakeoverCoverageAdvisoryManifest-v1','repository_commit':'9982cc20a3544dde6f7e84f5b74e48cdcbd57c6c','source_byte_reads_for_this_staging':0,'records_not_source_receipts':True,'phase_ik_boundary_sequence':471,'phase_ik_boundary':pin(R/'literature/september-2026/snapshots/phase-ik-manifest.json'),'recovery_boundary':pin(R/'literature/september-2026/reviews/resume-20261003-baseline.json'),'counts':{'entries':len(entries),'zero_cards':len(zero),'zero_cards_anchored_proof_map':len(recover),'zero_cards_without_proof_map':len(zero)-len(recover),'existing_card_sources':len(entries)-len(zero)},'partitions':dict(collections.Counter(e['entry_kind'] for e in entries)),'artifacts':[pin(O/n) for n in ['post-takeover-entries.jsonl','zero-card-relation-questions.jsonl','proof-map-recovery-questions.jsonl','coverage-summary.json','coverage-rows.json','changed-phase-ik.json']],'code_pins':[pin(O/'audit.py'),pin(O/'stage.py'),pin(R/'apoly/september_intake.py')],'original_shards_unchanged':True,'automatic_promotions':0,'composable':False,'proposed_next_pass':'Map retained result/proof moves to existing card IDs by semantic review; create distinct guarded source-assertion, mechanism and adapter question records. Preserve explicit source failure and unread-geometry abstentions. Unreviewed mappings remain queued rather than called complete.'}
(O/'entry-manifest.json').write_text(json.dumps(manifest,indent=2,sort_keys=True)+'\n');os.chmod(O/'entry-manifest.json',0o444)
print(json.dumps(manifest,indent=2,sort_keys=True))
