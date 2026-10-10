import json,pathlib,hashlib,datetime,gzip,urllib.request
P=pathlib.Path('campaign-code/theory369/geometry');qs=json.load(open(P/'operative-inputs-v1.json'))
def pin(p):
 b=pathlib.Path(p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
rows=[]
for q in qs:
 for w in q.get('accepted_pending_source_actions_from_theory368',[]):
  a=w['full_root_retained_source_action']['action'];anchors=list(a.get('source_anchors',[]))
  for ref in a.get('source_refs',[]):
   p=ref['manifest']['path'];z=json.load(gzip.open(p,'rt')if p.endswith('.gz')else open(p))
   for k in ref['json_pointer'].strip('/').split('/'):z=z[int(k)]if isinstance(z,list)else z[k]
   anchors+=z.get('anchors',[])
  passages=[]
  for anchor in anchors:
   p=pathlib.Path(anchor['path']);b=p.read_bytes();sha=hashlib.sha256(b).hexdigest();assert sha==anchor['sha256'],(p,sha)
   lines=b.decode().splitlines();passages.append(dict(anchor=anchor,bytes=len(b),verified_sha256=sha,literal_lines=lines[anchor['start_line']-1:anchor['end_line']]))
  rows.append(dict(commitment_id=q['commitment_id'],full_action=a,passages=passages,source_guard_to_be_tested=a.get('receiver_specific_guard',a.get('falsifier_next_actual_test'))))
external=[dict(url='https://dlmf.nist.gov/23.3',web_open_succeeded=True,purpose='Primary half-period root and differential-equation identities; source page inspected with web before construction',local_download_status='HTTP403; no local content digest asserted'),dict(url='https://dlmf.nist.gov/23.6',web_open_succeeded=True,purpose='Primary theta/Weierstrass function relation; no quoted passage or new theorem imported',local_download_status='not downloaded')]

d=dict(schema='Theory369GeometryExactSourceSelection-v1',timestamp_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),frozen_questions_proposals=pin(P/'questions-proposals-frozen-v1.json'),before_constructor=True,source_actions=rows,external_primary_sources=external,mirror_mutated=False,Source_owners_opened=0,automatic_promotions=0)
(P/'selected-source-before-construction-v1.json').write_text(json.dumps(d,indent=2)+'\n');print('source actions',len(rows),'anchors',sum(len(r['passages'])for r in rows))
