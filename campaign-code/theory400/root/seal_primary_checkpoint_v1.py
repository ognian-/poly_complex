from pathlib import Path
import json,gzip,hashlib
R=Path.cwd();D=Path('campaign-code/theory400');cache={};checked=[]
def pin(p):
 b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def check(o):
 if isinstance(o,dict):
  if {'path','bytes','sha256'}<=o.keys() and isinstance(o['path'],str):
   p=Path(o['path']);p=p if p.is_absolute() else R/p
   key=str(p.resolve())
   if key not in cache:
    b=p.read_bytes();cache[key]=(len(b),hashlib.sha256(b).hexdigest())
   assert cache[key]==(o['bytes'],o['sha256']),('pin mismatch',o['path'],cache[key],o['sha256'])
  for v in o.values():check(v)
 elif isinstance(o,list):
  for v in o:check(v)
packets=[D/'analytic/advisory-packet-v1.json',D/'geometry/advisory-packet-v1.json',D/'integral-history/advisory-packet-v2.json',D/'root/cantor-advisory-packet-v1.json']
recordpaths=[D/'analytic/per-test-results-v1.json',D/'geometry/per-test-results-v1.json',D/'integral-history/proposed-records-v1.json',D/'root/cantor-candidate-results-v2.json']
allrecords=[]
for p in packets+recordpaths:
 x=json.loads(p.read_bytes());check(x);checked.append(pin(p))
 if p in recordpaths:allrecords+=x['records']
assert sorted(r['ordinal'] for r in allrecords)==list(range(1,76))
assert all(r['native_ports']==0 and type(r['native_ports']) is int and r['automatic_promotions']==0 for r in allrecords)
files=[]
for lane in ['analytic','geometry','integral-history','root']:
 for p in (D/lane).rglob('*'):
  if p.is_file():
   assert p.stat().st_size<100_000_000,(p,p.stat().st_size)
   files.append(dict(path=str(p),bytes=p.stat().st_size))
out=dict(schema='Theory400PrimaryResearchCheckpoint-v1',status='PASS-EVIDENCE-CHECKPOINT; MATHEMATICAL-REVIEW-AND-PUBLICATION-PENDING',automatic_promotions=0,packets=checked,distinct_pinned_files_checked=len(cache),test_count=75,original_binding_counts=[950,588,750],native_ports=0,max_individual_git_bytes=max(f['bytes'] for f in files),file_count=len(files),independent_review_lanes=['review-analytic-root','review-integral-root','review-geometry'],authority='Pins and scoped computation packets only; no atlas admission, closure or whole predicate completion inferred.')
p=D/'root/primary-checkpoint-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(json.dumps(out))
