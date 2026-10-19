"""Bounded postactivation default-alias smoke. Frozen reviews are unchanged."""
from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import importlib.util,json,gzip,subprocess
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
def pin(path):
 b=path.read_bytes();return dict(path=str(path.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
old_manifest=pin(HERE/'manifest-final-v1.json')
for row in json.loads((HERE/'manifest-final-v1.json').read_bytes())['artifacts']:assert pin(ROOT/row['path'])==row
assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory440-search-current-v2.json').read_bytes()
assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory440-search-manual-v2.md').read_bytes()
aliases=[pin(ROOT/'search-current.json'),pin(ROOT/'search-manual.md')]
config=json.loads((ROOT/'search-current.json').read_bytes())
assert config['immutable_configuration']=='theory440-search-current-v2.json'
assert config['immutable_manual']==config['manual']=='theory440-search-manual-v2.md'
assert config['current_runtime_validation']==pin(HERE/'configured-public-review-v1.json')
assert config['current_configuration_verification_pending'] is False
assert json.loads((HERE/'configured-public-review-v2.json').read_bytes())['configuration']==pin(ROOT/'theory440-search-current-v2.json')
spec=importlib.util.spec_from_file_location('t440_final_alias_binding',ROOT/'campaign-code/theory440/runtime/split_route_v1.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
bound,ref,policy,view=m.bindings('search-current.json','/home/ogi-agent/github/poly_complex-theory439-independent-v2')
assert ref==aliases[0] and bound==config
cases=[('default-reviewed-get',['python3','-B','apoly/reviewed_frontier_qualified_435.py','get','t440-moving-full-e-integral-multiple4096']),('default-changed-service',['python3','-B','apoly/checked_source_service_context_429.py','execute','t440-k3-finite-count-checked-v1','--input','campaign-code/theory440/root/k3/inputs/changed.json'])]
def run(case):
 name,args=case;p=subprocess.run(args,cwd=ROOT,capture_output=True,timeout=180)
 for channel in ('stdout','stderr'):(HERE/(name+'-alias-output-'+channel+'.gz')).write_bytes(gzip.compress(getattr(p,channel),mtime=0))
 assert p.returncode==0,(name,p.returncode,p.stderr)
 d=json.loads(p.stdout);assert d['automatic_promotions']==0
 if name=='default-reviewed-get':assert d['found'] is True and d['identifier']=='t440-moving-full-e-integral-multiple4096' and d['library_records']==4380
 else:
  assert d['status']=='checked' and d['native_source_port'] is False and d['atlas_mutated'] is False
  assert d['configuration']['sha256']==aliases[0]['sha256']
  assert d['output']['child_output']['parameter']==json.loads((ROOT/args[-1]).read_bytes())['parameter']
 return dict(case=name,argv=args,status='PASS',returncode=p.returncode,stdout=pin(HERE/(name+'-alias-output-stdout.gz')),stderr=pin(HERE/(name+'-alias-output-stderr.gz')))
with ThreadPoolExecutor(max_workers=2)as pool:results=list(pool.map(run,cases))
assert pin(HERE/'manifest-final-v1.json')==old_manifest
for row in aliases:assert pin(ROOT/row['path'])==row
out=dict(schema='Theory440CurrentAliasReview-v1',status='PASS-POSTACTIVATION-DEFAULT-ALIASES',configuration=aliases[0],manual=aliases[1],immutable_configuration=pin(ROOT/'theory440-search-current-v2.json'),immutable_manual=pin(ROOT/'theory440-search-manual-v2.md'),exact_alias_bytes=True,configured_v1_receipt_pointer_valid=True,separate_configured_v2_runtime_receipt=pin(HERE/'configured-public-review-v2.json'),root_admitted_alias_binding_verified=True,verified_inherited_view=view,results=results,frozen_review_manifest_unchanged=old_manifest,unchanged_Source_query_replayed=False,authority='Bounded default alias smoke only; no mathematical/closure promotion.',automatic_promotions=0)
(HERE/'alias-review-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(pin(HERE/'alias-review-v1.json')))
