import json,hashlib,re
from pathlib import Path
from copy import deepcopy
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
def write(p,x):
 q=R/p;assert not q.exists(),p;q.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
sources=[]
for old in read('campaign-code/theory364/rdic-density/source-physical-pins-v1.json')['sources']:
 q=deepcopy(old);p=q['physical_primary'];assert pin(p['path'])['sha256']==p['sha256']
 for a in q['anchors']:
  raw=b''.join((R/p['path']).read_bytes().splitlines(keepends=True)[a['start_line']-1:a['end_line']]);assert hashlib.sha256(raw).hexdigest()==a['excerpt_sha256'];a['primary_sha256']=p['sha256']
 sources.append(q)
for old in read('campaign-code/theory364/work2-fold/source-pins-v2.json')['sources']:
 q=deepcopy(old);p=q['primary'];assert pin(p['path'])['sha256']==p['sha256'];raw=b''.join((R/p['path']).read_bytes().splitlines(keepends=True)[q['start_line']-1:q['end_line']]);assert raw==(R/q['passage']['path']).read_bytes()
 match=re.search(r'arxiv/([^/]+)/',p['path']);q['paper_id']=match.group(1)if match else 'openai-math:376:'+Path(p['path']).name;sources.append(q)
for old in read('campaign-code/theory364/geometry/source-feedback-and-selection-v2.json')['source_rows']:
 q=deepcopy(old);p=q['primary'];assert pin(p['path'])['sha256']==p['sha256'];raw=b''.join((R/p['path']).read_bytes().splitlines(keepends=True)[q['start_line']-1:q['end_line']]);assert raw==(R/q['excerpt']['path']).read_bytes()
 q['paper_id']={'looijenga-character-residues':'1005.1733','andre-nilpotence-accepted':'Andre-Bourbaki929-2005','oai-gale-return-character':'openai-math:329:gale'}.get(q['id'],q['id']);sources.append(q)
old=read('theory363-source-context-manifest-v1.json')
parentpaths=old['retained_parent_primary_paths']+old['selected_current_primary_paths']
write('theory364-source-context-manifest-v1.json',dict(schema='Theory364AppendOnlySourceContext-v1',parent_manifest=pin('theory363-source-context-manifest-v1.json'),retained_parent_primary_paths=parentpaths,new_sources=sources,new_primary_paths=[q.get('physical_primary',q.get('primary'))['path']for q in sources],current_selected_source_entries=len(sources),selected_current_primary_paths=len({str((R/q.get('physical_primary',q.get('primary'))['path']).resolve())for q in sources}),count_boundary='Selected rows include reused necessary foundations and multiple spans/files; not unique new papers or independent samples.',root_receiver_reviews=[pin('theory364-main-integration.md')],source_navigation_qualification=pin('campaign-code/theory364/work2-fold/source-navigation-v1.json'),adjudicated_by='root',automatic_promotions=0,mirrors_read_only=True,source_paper_theorems_are_not_receiver_maps=True))
cards=deepcopy(read('theory363-external-sourcecards-v2.json'));cards.update(schema='Theory364ReviewedExternalSourceCards-v1',parent_inventory=pin('theory363-external-sourcecards-v2.json'),root_receiver_review=pin('theory364-main-integration.md'),selected_source_manifest=pin('theory364-source-context-manifest-v1.json'),source_reader_packet=pin('campaign-code/theory364/rdic-density/manifest-v2.json'),activation_review_pending=False)
for pid,title,op,guard in [('2607.07997v2','Normal-state Araki data processing','Apply normal-UCP relative entropy data processing with the supplied actual spatial conditional expectation; construct any reset locally.','Normal states and channels; finite initial entropy for informative bound; no trace-production formula on arbitrary states.'),('Bakry-Qian2000','Negative Ricci compact Harnack premise','Use actual Ricci and diameter bounds in the compact Harnack inequality and normalized-volume heat floor.','Actual full metric and positive time; this source does not supply the receiver geometry, optimal rate or native spectral port.')]:
 s=next(q for q in sources if q['paper_id']==pid);ref=s['physical_primary'];description=title+'; '+op+' Guard: '+guard
 cards['cards'].append(dict(id='t364-external-'+pid,name=title,paper_id=pid,collection='reviewed-external-source-card',text=description,source_ref=ref,selected_passages=[],selected_primary_anchors=s.get('anchors',[])or[s.get('exact_anchor')],operation=op,guards=[guard,'Actual mathematical receiver required; no automatic native promotion'],receiver_adapter_obligation='Supply and verify actual geometry/channel/state/field/domain before receiver-local use.',input_sort='SourceCard',executable=False,semantic_executable=False,authority='Pinned primary foundation; root actual receiver proof separate',automatic_promotions=0,source_identity=dict(primary=pid,mirrored=pid.startswith('2607'))))
cards['card_count']=len(cards['cards']);assert len(cards['cards'])==9 and all(type(c['text'])is str and c['text']for c in cards['cards'])
write('theory364-external-sourcecards-v1.json',cards)
print('Root primary byte/spans checked:',len(sources),'rows;9 guarded external cards with index text')
