from pathlib import Path
from hashlib import sha256
import json,gzip,importlib.util
D=Path(__file__).resolve().parent;ROOT=D.parents[2];pc={};jc={}
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p
 if str(p)not in pc:
  b=p.read_bytes();name=str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p);pc[str(p)]=dict(path=name,bytes=len(b),sha256=sha256(b).hexdigest())
 return pc[str(p)]
def read(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p
 if str(p)not in jc:jc[str(p)]=json.loads(gzip.decompress(p.read_bytes())if p.suffix=='.gz'else p.read_bytes())
 return jc[str(p)]
def dump(n,x):
 p=D/n;p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');return pin(p)
role=read('campaign-code/theory412/opening-continuity/root-runtime-portfolio-v1.json');coverage=read(D/'runtime-literal-coverage-v1.json')['rows'];assert {r['current_array_index']for r in coverage}==set(role['literal_binding_obligations']['mandatory_literal_binding_indices']);assert len(coverage)==23
assert {(r['discovery_id'],r['consumer_test_ordinal'])for r in read(D/'discovery-consumer-passes-v1.json')['rows']}=={(r['discovery_id'],r['consumer_test_ordinal'])for r in role['complete_current_discovery_consumers']}
seen=set();bad=[];refs=0
def walk(x):
 global refs
 if type(x)is dict:
  if {'path','bytes','sha256'}<=x.keys():
   if pin(x['path'])!={k:x[k]for k in ['path','bytes','sha256']}:bad.append(x['path'])
   seen.add(x['path'])
  if {'manifest','json_pointer'}<=x.keys()and type(x['manifest'])is dict:
   z=read(x['manifest']['path'])
   for k in x['json_pointer'].lstrip('/').split('/'):z=z[int(k)]if type(z)is list else z[k]
   refs+=1
  for v in x.values():walk(v)
 elif type(x)is list:
  for v in x:walk(v)
for p in list(D.glob('*.json'))+list((D/'trajectory').glob('*.json')):walk(read(p))
assert not bad,bad
m=read(D/'publication-role-map-v3.json');mp=ROOT/'campaign-code/theory412/publication-prep/publication_evidence_v1.py';sp=importlib.util.spec_from_file_location('check412',mp);mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod);result=mod.trajectory_publication_view(read,pin,{'roles':m['roles']})
# Final uncached sweep of every referenced file; no atomic/ABA claim.
for path in seen:
 p=ROOT/path;b=p.read_bytes();assert pin(path)==dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest()),path
dump('final-validation-v1.json',dict(schema='Theory412RuntimeFinalValidation-v1',status='PASS',automatic_promotions=0,unique_evidence_pins=len(seen),semantic_references_resolved=refs,complete_literal_bindings=23,complete_discovery_consumers=5,trajectory_bridge=result[2],record_metadata_qualification=pin(D/'record-metadata-qualification-v1.json'),trajectory_metadata_qualification=pin(D/'trajectory/metadata-qualification-v1.json'),digest_labels=pin(D/'digest-control-label-qualification-v1.json'),runtime_no_authority_mutations=True,validation_read_consistency='Cached immutable-file checks with final uncached unique sweep; no atomic/ABA guarantee.'))
artifacts=[pin(p)for p in sorted(D.rglob('*'))if p.is_file()and'__pycache__'not in p.parts and p.name!='seal-v1.json'];assert all(p['bytes']<100000000 for p in artifacts)
dump('seal-v1.json',dict(schema='Theory412RuntimeSeal-v1',automatic_promotions=0,root_adjudicated=False,operative_advisory=pin(D/'advisory-packet-v3.json'),operative_role_map=pin(D/'publication-role-map-v3.json'),operative_proposed_records=pin(D/'proposed-records-v2.json'),artifacts=artifacts,artifact_count=len(artifacts),validation=pin(D/'final-validation-v1.json')))
print('SEALED',len(artifacts),'artifacts',len(seen),'unique pins',refs,'semantic refs')
for n in ['advisory-packet-v3.json','publication-role-map-v3.json','proposed-records-v2.json','seal-v1.json']:print(pin(D/n))
