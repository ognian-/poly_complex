#!/usr/bin/env python3
"""Source-origin audit from frozen metadata and selected-source role packets.

No Source replay, corpus download, source theorem promotion, or score-as-truth.
"""
from pathlib import Path
import hashlib,json,gzip,re,collections,datetime
ROOT=Path(__file__).resolve().parents[3];OUT=ROOT/'campaign-code/theory366/recurrent'
def read(p):
 p=ROOT/p;return json.load(gzip.open(p,'rt') if str(p).endswith('.gz') else p.open())
def pin(p):
 p=ROOT/p if not Path(p).is_absolute() else Path(p);b=p.read_bytes();return {'path':str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
def walk(d):
 if isinstance(d,dict):
  yield d
  for v in d.values():yield from walk(v)
 elif isinstance(d,list):
  for v in d:yield from walk(v)
def paper(p):
 m=re.search(r'/arxiv/(\d{4}\.\d{4,5}(?:v\d+)?)',p)
 if m:return m.group(1)
 m=re.search(r'/openai/math/preprints/([^/]+)',p)
 if m:return 'openai-math:'+m.group(1)
 return None
def family(p):return re.sub(r'v\d+$','',p)
records=[
'campaign-code/theory366/geometry/source-selection-v1.json',
'campaign-code/theory366/geometry/source-selection-genus2-feedback-v1.json',
'campaign-code/theory366/geometry/source-selection-plane-addendum-v1.json',
'campaign-code/theory366/geometry/source-selection-projector-addendum-v1.json',
'campaign-code/theory366/clock-object/source-physical-pins-v3.json',
'campaign-code/theory366/higher-history/source-before-constructor-v1.json',
'campaign-code/theory366/higher-history/prospective-source-selection-v1.json',
'campaign-code/theory366/orthogonal/source-selection-v1.json',
'campaign-code/theory366/orthogonal/external-primary-sources-v1.json',
'campaign-code/theory366/recurrent/surprise-question-proposal-freeze-v1.json']
retrieved=collections.defaultdict(set);origins=collections.defaultdict(list);branches=collections.Counter()
for p in (ROOT/'campaign-code/theory366/discovery-prep/runs/prospective-v1/queries').rglob('*.json.gz'):
 d=json.load(gzip.open(p,'rt'));branches[d['branch']]+=1
 for o in walk(d.get('actual_query')):
  if o.get('paper_id') and o.get('mechanism_id'):
   pid=o['paper_id'];pid=re.sub(r'^openai-math:\d+:','openai-math:',pid)
   retrieved[family(pid)].add(d['frozen_proposal']['request_id'])
  if o.get('source_ref') and isinstance(o['source_ref'],dict):
   pid=paper(o['source_ref'].get('path',''))
   if pid:retrieved[family(pid)].add(d['frozen_proposal']['request_id'])
selected={};external={}
for name in records:
 d=read(name)
 for o in walk(d):
  p=o.get('canonical_path',o.get('path',''))
  if not isinstance(p,str) or not o.get('sha256'):continue
  pid=paper(p)
  if pid:
   k=(p,o['sha256']);selected.setdefault(k,{'paper_version':pid,'primary_path':p,'sha256':o['sha256'],'source_selection_records':[]})['source_selection_records'].append(name)
  elif o.get('url'):
   external[(p,o['sha256'])]={'path':p,'sha256':o['sha256'],'url':o['url'],'record':name}
for row in selected.values():
 row['source_selection_records']=sorted(set(row['source_selection_records']))
 row['matched_actual_prospective_requests']=sorted(retrieved.get(family(row['paper_version']),set()))
 row['origin_class']='selected source appears in actual frozen retrieval portfolio; chronology still established by cited role freeze' if row['matched_actual_prospective_requests'] else 'manual selected primary supplement; no attribution to actual frozen retrieval'
manifest={'schema':'Theory366FreshCorpusObservatoryAdvice-v1','status':'ADVISORY','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'roles_ran':{'exact_source':'Fresh geometry, clock/object and higher/history readers pinned exact primary spans before constructors. Root orthogonal sources separately pinned.','atlas_adapter':'Each mathematical role tested actual named receiver maps, coefficients and realization guards; admission remains root only.','cross_paper_surprise':'Fresh recurrent skeptic independently applied recalled ordinary-zero SNC motivic formula from 2610.00289 to actual CM7 nodal model; preserved H1-versus-full-nearby distinction.'},'blind_freeze':pin('campaign-code/theory366/blind/freeze-manifest-v1.json'),'source_role_records':[pin(p) for p in records],'actual_prospective_branches':dict(branches),'retrieved_paper_metadata_families':len(retrieved),'selected_primary_files':sorted(selected.values(),key=lambda x:(x['paper_version'],x['primary_path'])),'selected_primary_file_count':len(selected),'selected_primary_paper_versions':sorted({x['paper_version'] for x in selected.values()}),'manual_external_foundations':list(external.values()),'source_origin_boundary':'Appearing in a retrieval portfolio does not establish that retrieval was its first discovery; the original role question/source freeze determines first-origin chronology. Manual primary supplements are not counted as retrieved discoveries.','new_surprise_packet':{'freeze':pin('campaign-code/theory366/recurrent/surprise-question-proposal-freeze-v1.json'),'proof':pin('campaign-code/theory366/recurrent/CM7-motivic-nearby-normalization-proof-v1.md'),'controls':pin('campaign-code/theory366/recurrent/motivic-strata-controls-v1.json'),'hypothesis':'Full nearby normalization on the new nodal CM7 model preserves C7, while raw central class adds L.','guards':['ordinary-zero smooth total space','SNC multiplicity one and actual closed boundary','absolute pushforward distinct from relative class','Euler realization cannot provide degreewise integral/cycle identity','singular triplebase receiver needs regular resolution'],'remaining_receiver_question':'Construct the actual regular toric/DVR resolution for t=t1*t2²*t3³, track multiplicities and Kummer covers, then compare full nearby and raw strata.','root_promotion':'pending independent review/root adjudication','full_parent_closed':False},'source_mirror_mutations':0,'downloads_of_mirrored_corpus':0,'new_Source_instances':0,'native_checker_calls':0,'automatic_promotions':0,'unsupported_claims':['No whole paper is declared fully absorbed from bounded span reading.','No source-scoped theorem is automatically transported.','Candidate frequency or source proximity is not mathematical progress.','No standing benchmark is discharged by this observatory packet.']}
p=OUT/'corpus-observatory-advisory-v1.json'
if p.exists():raise FileExistsError(p)
p.write_text(json.dumps(manifest,indent=2,sort_keys=True)+'\n')
print(json.dumps({'packet':pin(p),'selected_primary_files':len(selected),'distinct_versions':len(manifest['selected_primary_paper_versions']),'actual_queries':sum(branches.values())}))
