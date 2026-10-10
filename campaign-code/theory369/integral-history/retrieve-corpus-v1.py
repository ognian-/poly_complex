from pathlib import Path
from hashlib import sha256
import json,gzip,runpy,sys
sys.dont_write_bytecode=True
R=Path.cwd();O=R/'campaign-code/theory369/integral-history';C=runpy.run_path(str(R/'campaign-code/theory368/postchange/current-watch-draft-common-v3.py'));ns=C['activate_public_metadata'](C['definition_spec']())
rows=[];catalog={};pins=[]
for p in sorted((R/'literature').glob('*/mechanisms/*.jsonl')):
 raw=p.read_bytes();pins.append(dict(path=str(p.relative_to(R)),bytes=len(raw),sha256=sha256(raw).hexdigest()))
 for n,line in enumerate(raw.splitlines(),1):
  if not line.strip():continue
  d=json.loads(line);ident=d.get('mechanism_id')
  if not ident:continue
  if ident in catalog:continue
  catalog[ident]=dict(source=d,file=pins[-1],line=n,line_sha256=sha256(line).hexdigest());fields=['source_claim','inputs','operation','outputs','guards','residual','reopening_condition','paper_id'];rows.append(dict(id=ident,kind='literature-mechanism',name=d.get('source_claim',ident),text=' '.join(str(d.get(k,'')) for k in fields)))
idx=ns['DeterministicTextIndex'](rows);freeze=json.load(open(O/'prospective-retrieval-freeze-v1.json'));out=[];(O/'corpus-queries').mkdir(exist_ok=True)
for q in freeze['requests']:
 a=idx.search(q['query'],limit=len(idx.rows));pool=a['portfolio'];selected=[dict(id=c['id'],score=c.get('score'),full_original_source=catalog[c['id']]) for c in pool[:4]];p=O/'corpus-queries'/(q['id']+'.json.gz');p.write_bytes(gzip.compress(json.dumps(dict(request=q,actual_public_query=a,selected=selected,source_scoped=True,receiver_guard_passed=False,automatic_promotions=0),sort_keys=True,ensure_ascii=False).encode(),mtime=0));out.append(dict(id=q['id'],path=str(p.relative_to(R)),sha256=sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size,selected=[x['id'] for x in selected],eligible=len(pool)))
(O/'corpus-retrieval-receipt-v1.json').write_text(json.dumps(dict(schema='Theory369IntegralHistoryFreshCorpusRetrieval-v1',status='PASS',requests=out,request_count=len(out),source_library_pins=pins,mechanism_count=len(catalog),mirror_read_only=True,automatic_promotions=0,native_constructor_calls=0,constructor_choice_after_retrieval=True),indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status='PASS',requests=len(out),mechanisms=len(catalog))))
