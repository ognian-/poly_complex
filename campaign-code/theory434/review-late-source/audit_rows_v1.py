import json,hashlib,collections
from pathlib import Path
R=Path('/home/ogi-agent/github/poly_complex');D=R/'campaign-code/theory434/review-late-source';p=R/'campaign-code/theory434/continuity-engineering/paper-templates-v1/paper-facet-root-review-template.json';data=json.loads(p.read_text());rows=data['rows'];cache={};issues=[];orig=[];passes=0;passage=collections.Counter()
def read(p):
 p=Path(p)
 if not p.is_absolute():p=R/p
 if str(p) not in cache:cache[str(p)]=p.read_bytes()
 return cache[str(p)]
for i,r in enumerate(rows):
 for pin in r['evidence']:
  b=read(pin['path'])
  if hashlib.sha256(b).hexdigest()!=pin['sha256']:issues.append([i,'evidence-digest',pin['path']])
 locs=r['source_statement_location'];locs=locs if isinstance(locs,list) else [locs]
 for pin in locs:
  b=read(pin['path'])
  if hashlib.sha256(b).hexdigest()!=pin['sha256']:issues.append([i,'source-digest',pin['path']])
  if 'line_start' in pin and 'line_end' in pin:
   lines=b.decode(errors='replace').splitlines();seg='\n'.join(lines[pin['line_start']-1:pin['line_end']]);h=pin.get('selected_passage_sha256',pin.get('passage_sha256'))
   if h:
    match=next((k for k,s in [('no-newline',seg),('newline',seg+'\n')] if hashlib.sha256(s.encode()).hexdigest()==h),None)
    passage[match or 'mismatch']+=1
    if not match:issues.append([i,'passage-digest',pin['path']])
 a=r['original_advisory'];bb=read(a['manifest']['path'])
 if hashlib.sha256(bb).hexdigest()!=a['manifest']['sha256']:issues.append([i,'original-manifest-digest'])
 if 'line' in a:o=json.loads(bb.decode(errors='replace').splitlines()[a['line']-1])
 else:
  o=json.loads(bb)
  for s in a['json_pointer'].split('/')[1:]:o=o[int(s)] if isinstance(o,list) else o[s]
 if o['facet_id']!=r['facet_id']:issues.append([i,'original-facet-id'])
 if o.get('receiver_local_assessment')!=r['receiver_local_assessment']:orig.append([i,r['facet_id'],'assessment-changed'])
 passes+=1
out={'schema':'Theory434Independent270RowsPinAudit-v1','template_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'rows':passes,'kinds':dict(collections.Counter(r['kind'] for r in rows)),'issues':issues,'passage_checks':dict(passage),'assessment_changes_from_original':orig,'automatic_promotions':0}
(D/'270-rows-pin-audit-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
