"""Prepare the reviewed v3 route, including exact existing read-only intake caches.

Optional reuse copies only an already verified v3 historical view and overlays
the bounded439 namespace. No mirror, cache, old view or old admission is edited.
Each new view drops inherited private-review labels and names its direct source
configuration hash, while the historical source manifest remains unchanged.
"""
import argparse,importlib.util,json,os,subprocess
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
spec=importlib.util.spec_from_file_location('policy438',ROOT/'campaign-code/theory438/policy-migration/policy_bound_search_438_v3.py')
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)
CACHE='campaign-code/theory438/review-runtime/readonly-intake-cache-pins-v1.json'
CACHE_SHA='637c4680cb8d71d580ecc00367d5199a7b8156edcf5db269aed94e1d96c91cfd'
def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--config',required=True);ap.add_argument('--directory',required=True);ap.add_argument('--reuse')
 args=ap.parse_args();p.policy();v=p.migration_validator()
 if p.digest(p.ROOT/CACHE)!=CACHE_SHA:raise ValueError('Changed reviewed cache manifest')
 caches=json.loads((p.ROOT/CACHE).read_bytes())
 for ref in caches:v.checked(ref)
 target=p.location(args.directory);config=Path(args.config).resolve()
 if target.exists():raise ValueError('Use a new view directory')
 if not config.is_relative_to(p.ROOT):raise ValueError('Contained repository config required')
 frontend,wrapper=p.configuration_binding(config)
 value=json.loads(config.read_bytes())
 helper='campaign-code/theory439/runtime/prepare_indexed_view_v1.py'
 if value['policy_bound_native_search'].get('preparation_helper')!=p.file_pin(p.ROOT/helper):
  raise ValueError('Configuration must bind this exact additive439 preparation helper')
 source=None;before=None;paths=set()
 if args.reuse:
  source=p.location(args.reuse);before=p.verify(source)
  old=before['configuration']
  if not any(old.startswith('campaign-code/theory'+str(n)+'/') or Path(old).name.startswith('theory'+str(n)+'-') for n in (438,439)):
   raise ValueError('Reuse requires a verified438 or439 configuration')
  for base in [p.ROOT/'campaign-code/theory439',p.ROOT/'atlas-deltas/theory439']:
   if base.exists():paths.update(str(x.relative_to(p.ROOT)) for x in base.rglob('*') if x.is_file() and '__pycache__' not in x.parts)
  paths.update(str(x.relative_to(p.ROOT)) for x in p.ROOT.glob('theory439-*') if x.is_file())
  paths.update([str(config.relative_to(p.ROOT)),helper,p.WRAPPER,p.MIGRATION_VALIDATOR])
 else:
  p.prepare(target,config)
 paths.update(ref['path'] for ref in caches);paths.discard('AGENTS.md')
 for name in paths:
  f=p.ROOT/name
  if not f.is_file() or f.is_symlink() or not f.resolve().is_relative_to(p.ROOT):raise ValueError('Contained regular overlay input required')
 if source:subprocess.run(['cp','-al','--',str(source),str(target)],check=True)
 for name in sorted(paths):
  dst=target/name;dst.parent.mkdir(parents=True,exist_ok=True)
  if dst.exists():dst.unlink()
  os.link(p.ROOT/name,dst)
 meta=dict(before) if source else p.verify(target)
 # Review-scope labels belong to the immutable source view, not this target.
 meta.pop('independent_private_review_only',None)
 if source:
  meta.update(directory=str(target),configuration=str(config.relative_to(p.ROOT)),configuration_sha256=p.digest(config),qualified_entrypoint=frontend,policy_wrapper=wrapper,native_entrypoint_sha256=frontend['sha256'],launcher_sha256=p.digest(p.ROOT/p.LAUNCHER),reuse_source=str(source),reuse_source_configuration_sha256=before['configuration_sha256'],reused_files=before['files'],overlaid_paths=len(paths),files=before['files']+sum(not(source/name).exists() for name in paths))
 meta['readonly_intake_cache_pins']=caches
 meta['preparation_helper']=p.file_pin(p.ROOT/helper)
 # Never write through metadata hardlinked from an existing view.
 (target/p.MANIFEST).unlink();(target/p.MANIFEST).write_text(json.dumps(meta,indent=2,sort_keys=True)+'\n')
 for ref in caches:
  v.checked(ref)
  if p.digest(target/ref['path'])!=ref['sha256']:raise ValueError('Changed target cache')
 if source and p.verify(source)!=before:raise ValueError('Source view changed')
 if p.verify(target)!=meta:raise ValueError('Target view changed')
 print(json.dumps(meta,indent=2,sort_keys=True))
if __name__=='__main__':main()
