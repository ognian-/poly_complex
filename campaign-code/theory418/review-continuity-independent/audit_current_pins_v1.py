from pathlib import Path
import gzip,hashlib,json

ROOT=Path(__file__).resolve().parents[3];B=ROOT/'campaign-code/theory418';D=Path(__file__).resolve().parent
inputs=['analytic/advisory-packet-v2.json','geometry/advisory-packet-v2.json','integral/advisory-v1.json','runtime/publication-role-map-v2.json','root/marking/proposed-records-v1.json','root/octic/proposed-records-v1.json','review-math-a/advisory-packet-v1.json','review-math-b/advisory-v1.json']
seen=set();todo=[B/p for p in inputs];checked={};fail=[];jsonfiles=0
while todo:
 p=todo.pop().resolve()
 if p in seen:continue
 seen.add(p)
 if not p.exists():fail.append({'missing':str(p)});continue
 b=p.read_bytes()
 if not (p.suffix=='.json' or p.name.endswith('.json.gz')):continue
 x=json.loads(gzip.decompress(b) if p.suffix=='.gz' else b);jsonfiles+=1
 def walk(y):
  if isinstance(y,dict):
   if isinstance(y.get('path'),str) and isinstance(y.get('sha256'),str) and isinstance(y.get('bytes'),int):
    q=Path(y['path']);q=(q if q.is_absolute() else ROOT/q).resolve()
    # Current producer inputs: historical evidence remains pinned and is sampled by math reviews.
    if B.resolve() in q.parents:
     key=(str(q),y['sha256'],y['bytes'])
     if key not in checked:
      if q.exists():
       bb=q.read_bytes();ok=len(bb)==y['bytes'] and hashlib.sha256(bb).hexdigest()==y['sha256']
      else:ok=False
      checked[key]=ok
      if not ok:fail.append({'ref':y,'from':str(p.relative_to(ROOT))})
      if ok:todo.append(q)
   for v in y.values():walk(v)
  elif isinstance(y,list):
   for v in y:walk(v)
 walk(x)
out={'schema':'Theory418IndependentCurrentPinAudit-v1','advisory_only':True,'automatic_promotions':0,'roots':inputs,'current_json_documents_walked':jsonfiles,'unique_current_pins_checked':len(checked),'failures':fail,'status':'PASS' if not fail else 'QUALIFICATION-REQUIRED','scope':'Only current418 recursive exact path/bytes/SHA references. Historical mathematical inputs were independently sampled by the dedicated mathematical reviewers; this is not blanket proof validation.'}
(D/'current-pin-audit-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
