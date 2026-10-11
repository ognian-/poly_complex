from pathlib import Path
import json,gzip,hashlib,datetime,subprocess
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
v=json.loads(gzip.decompress((OUT/'full-input-v1.json.gz').read_bytes()))
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def anchors(x):
 if isinstance(x,dict):
  if all(k in x for k in ('path','start_line','end_line')):yield x
  for z in x.values():yield from anchors(z)
 elif isinstance(x,list):
  for z in x:yield from anchors(z)
def pointed(x,p):
 for k in p.strip('/').split('/'):
  k=k.replace('~1','/').replace('~0','~');x=x[int(k)] if isinstance(x,list) else x[k]
 return x
questions=['singular prescribed fundamental group addressed cellular chain higher Ext radial whisker','original object EML Fold full history deck carry cocycle transition','integral exterior syzygy derived coefficient square torsion periodic','Work2 nonuniform full84 entropy period choice native group loop','general five seven filler pole phase shared face seam','prismatic filtered native Nygaard inverse limit thickness','recorder reachable machine whole box forcing initialized observer','signed cover elementary expansion attaching map historical bounded degree']
freeze=dict(schema='Theory377IntegralProspectiveQuestions-v1',created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),baseline='33ead6a379d00cad9d936cfc4f18e54f53876f8d',blind_seal=pin(ROOT/'campaign-code/theory377/blind/seal-v1.json'),questions=questions,constructor_selected=False,automatic_promotions=0)
(OUT/'before-construction-question-freeze-v1.json').write_text(json.dumps(freeze,indent=2)+'\n')
rows=[];cache={}
for a in v['source_actions']:
 native=a['literal_action']['full_root_retained_source_action']['action'];selected=[]
 for r in native.get('source_refs',[]):
  name=r['manifest']['path'];p=ROOT/name
  if name not in cache:
   b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==r['manifest']['sha256'];cache[name]=json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)
  obj=pointed(cache[name],r['json_pointer']);assert hashlib.sha256(json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()==r['canonical_sha256'];selected.append(dict(exact_ref=r,actual_source_mechanism=obj))
 spans=[];seen=set()
 for anchor in anchors([native,selected]):
  key=(anchor['path'],anchor['start_line'],anchor['end_line'])
  if key in seen:continue
  seen.add(key);p=ROOT/anchor['path'];b=p.read_bytes();assert anchor.get('sha256') in (None,hashlib.sha256(b).hexdigest());lines=b.decode().splitlines();text='\n'.join(lines[anchor['start_line']-1:anchor['end_line']]);spans.append(dict(anchor=anchor,actual_pin=pin(p),span=text,read_utc=datetime.datetime.now(datetime.timezone.utc).isoformat()))
 rows.append(dict(inventory_ordinal=a['inventory_ordinal'],commitment_id=a['commitment_id'],literal_action=native,source_refs=selected,spans=spans,automatic_promotions=0))
(OUT/'source-primary-spans-v1.json.gz').write_bytes(gzip.compress((json.dumps(rows,ensure_ascii=False,sort_keys=True)+'\n').encode(),mtime=0))
with (OUT/'source-primary-reading-v1.txt').open('w') as f:
 for row in rows:
  f.write('\nACTION '+str(row['inventory_ordinal'])+' '+row['commitment_id']+'\n')
  for s in row['spans']:f.write('\n'+str(s['anchor'])+'\n'+s['span']+'\n')
for i,q in enumerate(questions):
 cmd=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search.py','--config','theory376-search-current-v1.json','query',q,'--reviewed-only','--limit','4']
 r=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,timeout=60)
 (OUT/f'before-search-{i:02d}-v1.json').write_text(r.stdout)
 assert r.returncode==0,r.stderr
print(json.dumps(dict(actions=len(rows),spans=sum(len(r['spans']) for r in rows),queries=len(questions),finished_utc=datetime.datetime.now(datetime.timezone.utc).isoformat())))
