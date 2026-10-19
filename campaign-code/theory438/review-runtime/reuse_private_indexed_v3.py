"""One bounded cross-version view clone for independent private tests only."""
from pathlib import Path
import importlib.util,json,os,subprocess
ROOT=Path(__file__).resolve().parents[3]
BASE=ROOT/'campaign-code/theory438/policy-migration'
def load(version):
 spec=importlib.util.spec_from_file_location('private_review_wrapper'+str(version),BASE/f'policy_bound_search_438_v{version}.py');p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p);return p
old,new=load(3),load(3)
source=old.location(ROOT.parent/'poly_complex-theory438-policy-independent-v3')
target=new.location(ROOT.parent/'poly_complex-theory438-policy-independent-indexed-v3')
before=old.verify(source)
config=BASE/'candidate-config-v3.json';front,wrapper=new.configuration_binding(config)
assert not target.exists(),'A new private view is required'
paths=set(['literature/september-2026/search.sqlite','literature/october-2026-high-value/search.sqlite'])
validator=new.migration_validator()
cache_pins=[validator.pin(path) for path in sorted(paths)]
for ref in cache_pins:validator.checked(ref)
(ROOT/'campaign-code/theory438/review-runtime/readonly-intake-cache-pins-v1.json').write_text(json.dumps(cache_pins,sort_keys=True,indent=2)+'\n')
for name in ['campaign-code/theory438','atlas-deltas/theory438']:
 base=ROOT/name
 if base.exists():paths.update(str(p.relative_to(ROOT)) for p in base.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
paths.update(str(p.relative_to(ROOT)) for p in ROOT.glob('theory438-*') if p.is_file())
for name in paths:
 path=ROOT/name;assert path.is_file() and not path.is_symlink() and path.resolve().is_relative_to(ROOT)
subprocess.run(['cp','-al','--',str(source),str(target)],check=True)
for name in sorted(paths):
 dst=target/name;dst.parent.mkdir(parents=True,exist_ok=True)
 if dst.exists():dst.unlink()
 os.link(ROOT/name,dst)
meta=dict(before);meta.update(directory=str(target),configuration=str(config.relative_to(ROOT)),configuration_sha256=new.digest(config),qualified_entrypoint=front,policy_wrapper=wrapper,native_entrypoint_sha256=front['sha256'],launcher_sha256=new.digest(ROOT/new.LAUNCHER),reuse_source=str(source),reuse_source_configuration_sha256=before['configuration_sha256'],reused_files=before['files'],overlaid_paths=len(paths),files=before['files']+sum(not (source/name).exists() for name in paths),independent_private_review_only=True,extra_overlay_pins=cache_pins)
(target/new.MANIFEST).unlink();(target/new.MANIFEST).write_text(json.dumps(meta,sort_keys=True,indent=2)+'\n')
assert old.verify(source)==before and new.verify(target)==meta
(ROOT/'campaign-code/theory438/review-runtime/view-reuse-indexed-v3.json').write_text(json.dumps(meta,sort_keys=True,indent=2)+'\n')
print(json.dumps(dict(status='PREPARED-PRIVATE-CANDIDATE',directory=str(target),overlaid=len(paths))))
