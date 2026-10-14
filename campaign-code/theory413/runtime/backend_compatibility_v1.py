from pathlib import Path
from hashlib import sha256
import json,sys
D=Path(__file__).resolve().parent;R=D.parents[2];sys.path.insert(0,str(R/'apoly'))
import checked_source_service as core
import checked_source_service_qualified as qualified

def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
cs=json.loads((D/'candidate-service-contract-proposals-v1.json').read_text());reg=json.loads((D/'proposed-service-registry-v1.json').read_text());cfg=json.loads((R/'theory412-search-current-v1.json').read_text());old=json.loads((R/cfg['checked_source_services']['manifest']['path']).read_text());assert reg['services'][:251]==old['services']and len(reg['services'])==255 and len({r['id']for r in reg['services']})==255
for s in reg['services']:
 for ref in[s['implementation'],*s['dependencies'],*s['evidence']]:assert core.read_pin(ref)==(R/ref['path']).read_bytes()
 assert s['capability']=='checked-instance'and s['native_source_port']is False and type(s['automatic_promotions'])is int and s['automatic_promotions']==0 and type(s['timeout_seconds'])is int and 1<=s['timeout_seconds']<=300 and s['arguments'].count('{input}')==1
rows=[]
for s in cs['services']:
 for kind in ['hostile']+([]if s['family']=='normalizer'else['positive']):
  z=qualified.strict_input((R/s[kind]['path']).read_bytes());out,code=core.execute(s,z);out=qualified.qualify_result(out,None);assert code==(2 if kind=='hostile'else 0)and out['status']==('guard-rejected'if kind=='hostile'else'checked')
  path=D/'responses'/('backend-'+s['family']+'-'+kind+'-v1.json');path.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');rows.append(dict(service=s['id'],kind=kind,response=pin(path),exit_code=code));print(s['family'],kind,'PASS',flush=True)
out=dict(schema='Theory413BackendCompatibility-v1',status='PASS',automatic_promotions=0,core_backend=pin('apoly/checked_source_service.py'),qualified_backend=pin('apoly/checked_source_service_qualified.py'),inherited_count=251,new_count=4,total=255,exact_inherited_prefix=True,all_registry_dependency_pins_verified=True,rows=rows,public_config_mutated=False,public_admission=False,scope='Actual current backend execute and qualification functions accept new strict request/response contracts. Root-admitted public config remains a later required activation check; no fabricated root authority.')
(D/'backend-compatibility-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
