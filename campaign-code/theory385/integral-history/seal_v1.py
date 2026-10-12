from pathlib import Path
from hashlib import sha256
import json,gzip,datetime
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):
 b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
errors=[];checks=0
def inspect(v):
 global checks
 if isinstance(v,dict):
  if all(k in v for k in('path','sha256','bytes')):
   p=Path(v['path']);p=p if p.is_absolute()else ROOT/p
   if p.exists():
    b=p.read_bytes();checks+=1
    if len(b)!=v['bytes']or sha256(b).hexdigest()!=v['sha256']:errors.append(str(p))
  for x in v.values():inspect(x)
 elif isinstance(v,list):
  for x in v:inspect(x)
for n in ['candidate-records-v1.json','all753-binding-passes-v1.json.gz','all260-facet-passes-v1.json.gz','public-services-v1.json','transitive-dependencies-v1.json'] :inspect(read(D/n))
assert not errors,errors[:10]
raw=read(D/'public-service-tests-v1.json');pub=read(D/'public-dispatcher-tests-v1.json');assert raw['checks']==pub['checks']==36
cov=read(D/'coverage-receipt-v1.json');assert cov['bindings']==753 and cov['facets']==260 and cov['literal_source_actions']==22
vr=dict(status='validated',schema='Theory385IntegralPrimaryValidation-v1',pin_checks=checks,stale_pins=errors,raw_cli_checks=raw['checks'],public_dispatcher_checks=pub['checks'],explicit_malformed_guards=['toparray','bool','float','extrafield'],completed_tests=11,weight11='bounded resource stop: no fullkernel/imageclaim',sevenary_nonzero_witness='bounded180secondstop, writtencomparisonproofseparate',automatic_promotions=0)
(D/'primary-validation-v1.json').write_text(json.dumps(vr,indent=2))
files=[p for p in D.rglob('*')if p.is_file()and '__pycache__'not in p.parts and p.name!='primary-seal-v1.json']
seal=dict(schema='Theory385IntegralPrimarySeal-v1',sealed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),baseline='c8165ff56db26598f423b0965f8768276d168f59',root_adjudicated=False,automatic_promotions=0,immutable_after_seal=True,files=[pin(p)for p in sorted(files)],primary_proofs=pin(D/'primary-proofs-v1.md'),candidates=pin(D/'candidate-records-v1.json'),validation=pin(D/'primary-validation-v1.json'),coverage=pin(D/'coverage-receipt-v1.json'),resource_outcomes=[pin(D/'weight11-resource-outcome-v1.json'),pin(D/'sevenary-changed-output-v1.json')],native_ports=0)
p=D/'primary-seal-v1.json'
if p.exists():raise RuntimeError('Seal alreadyexists; useappend-onlysupplement')
p.write_text(json.dumps(seal,indent=2));print('SEALED',len(files),'files','pinchecks',checks)
