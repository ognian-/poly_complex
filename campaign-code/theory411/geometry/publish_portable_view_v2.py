from pathlib import Path
import hashlib,json,os
ROOT=Path(__file__).resolve().parents[3]
D=Path(__file__).resolve().parent
prefix=str(ROOT)+'/'
def pin(p):
 p=Path(p);data=p.read_bytes()
 return {'path':os.path.relpath(p,ROOT),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()}
def portable(o):
 if isinstance(o,dict):return {k:portable(v) for k,v in o.items()}
 if isinstance(o,list):return [portable(x) for x in o]
 if isinstance(o,str) and o.startswith(prefix):return o[len(prefix):]
 return o
def save(name,o):(D/name).write_text(json.dumps(o,indent=2)+'\n')
oldrecords=D/'proposed-records-v1.json';oldpacket=D/'advisory-packet-v1.json'
records=portable(json.loads(oldrecords.read_text()))
records['schema']='Theory411GeometryProposedRecords-v2'
records['publication_view']={'source':pin(oldrecords),'change':'Repository-relative path view only; mathematical claims, guards and authority unchanged.'}
save('proposed-records-v2.json',records)
pathview={'schema':'Theory411GeometryCanonicalPathView-v2','source_packet':pin(oldpacket),'source_seal':pin(D/'seal-v1.json'),'rules':[{'literal_prefix':prefix,'canonical_prefix':'','scope':'Paths inside pinned historical and current geometry manifests; resolve relative to repository root.'}],'semantics':'Path normalization identifies the same bytes. Preserve each original SHA256 and JSON pointer. It does not rewrite pinned source payloads or authorize a claim. External read-only corpus paths keep their existing relative spellings.','large_consumer_payloads_reused':True,'automatic_promotions':0}
save('canonical-path-view-v2.json',pathview)
qualification='''# Geometry publication view v2\n\nThis append-only view preserves the sealed v1 research packet and all its claims, guards, residuals, source pins and authority levels. `proposed-records-v2.json` and `advisory-packet-v2.json` use repository-relative paths. The canonical path map lets readers resolve absolute paths embedded in reused v1 consumer payloads without copying or changing those payloads. Content digests and JSON pointers remain authoritative. No mathematical result or benchmark predicate is promoted by this normalization.\n\nThe source v1 seal remains valid for its original 51 files. The v2 publication seal separately pins these additional view files.\n'''
(D/'publication-qualification-v2.md').write_text(qualification)
packet=portable(json.loads(oldpacket.read_text()))
packet['schema']='Theory411GeometryAdvisoryPacket-v2'
packet['records']=pin(D/'proposed-records-v2.json')
packet['source_v1_packet']=pin(oldpacket)
packet['canonical_path_view']=pin(D/'canonical-path-view-v2.json')
packet['publication_qualification']=pin(D/'publication-qualification-v2.md')
save('advisory-packet-v2.json',packet)
files=['publish_portable_view_v2.py','proposed-records-v2.json','canonical-path-view-v2.json','publication-qualification-v2.md','advisory-packet-v2.json']
save('publication-seal-v2.json',{'schema':'Theory411GeometryPublicationSeal-v2','source_v1_seal':pin(D/'seal-v1.json'),'files':[pin(D/n)for n in files],'automatic_promotions':0})
# Validate both sealed views and portable references without changing either.
for seal in ['seal-v1.json','publication-seal-v2.json']:
 for r in json.loads((D/seal).read_text())['files']:
  p=Path(r['path']);p=p if p.is_absolute()else ROOT/p
  assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256'],p
for name in ['proposed-records-v2.json','advisory-packet-v2.json']:
 data=json.loads((D/name).read_text())
 def check(o):
  if isinstance(o,dict):
   if {'path','sha256'}<=o.keys():
    p=Path(o['path']);assert not p.is_absolute(),p
    assert hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==o['sha256'],p
   for v in o.values():check(v)
  elif isinstance(o,list):
   for v in o:check(v)
 check(data)
print('PASS: v1 seal preserved; v2 portable references and all content digests valid')
