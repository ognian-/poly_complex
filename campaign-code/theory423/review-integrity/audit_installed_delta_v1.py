"""Independent installed ledger/delta audit; does not import the publication encoder."""
from pathlib import Path
from collections import defaultdict
import hashlib,json,gzip,datetime,subprocess
R=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode()
def pin(s):
 p=R/s;b=p.read_bytes();return dict(path=s,bytes=len(b),sha256=sha(b))
def unique_pairs(items):
 d={}
 for k,v in items:
  assert k not in d;d[k]=v
 return d
def parse(b):return json.loads(b,object_pairs_hook=unique_pairs,parse_constant=lambda x:(_ for _ in ()).throw(ValueError(x)))
def resolve(obj,pointer):
 for k in pointer.split('/')[1:]:
  k=k.replace('~1','/').replace('~0','~');obj=obj[int(k)] if isinstance(obj,list) else obj[k]
 return obj
errors=[];cache={};hashes={};pin_occurrences=0
def check(p):
 global pin_occurrences
 pin_occurrences+=1
 path=(R/p['path']).resolve()
 if path not in cache:
  raw=path.read_bytes();hashes[path]=(len(raw),sha(raw));cache[path]=raw
 n,h=hashes[path]
 assert h==p['sha256'] and ('bytes' not in p or p['bytes']==n),(p,n,h)
 return cache[path]
proposal_path='campaign-code/theory423/root/ledger-append-proposal-v1.json'
proposal_pin=pin(proposal_path);proposal=parse(check(proposal_pin))
ledger_path='discovery-frontier/commitments-v1.jsonl';raw=(R/ledger_path).read_bytes();n=99595167
prefix,suffix=raw[:n],raw[n:]
assert proposal['original_prefix']==dict(path=ledger_path,bytes=n,sha256=sha(prefix))
assert sha(prefix)=='f93d626563c1a92d0dbd77a6728eb2378d99ec88992aa31965bc56ae61812313'
assert prefix.endswith(b'\n') and suffix.endswith(b'\n')
old_count=prefix.count(b'\n');last_prefix=parse(prefix.rsplit(b'\n',2)[-2]);assert last_prefix['sequence']==old_count==4446
new=[parse(x) for x in suffix.splitlines()];full=proposal['events'];assert len(new)==len(full)==64
coverage_docs={};attempts=set();row_count=0
for i,(c,f) in enumerate(zip(new,full)):
 assert c['sequence']==f['sequence']==4447+i
 if f['event']!='attempt':assert i==0 and f['event']=='change' and c==f;continue
 assert f['commitment_id'] not in attempts;attempts.add(f['commitment_id'])
 assert f['outcome']=='partial' and f['full_parent_closed'] is False and f['automatic_promotions']==0
 # Independently reconstruct the exact compact shape from the immutable expanded row.
 expected={k:v for k,v in f.items() if k not in ['evidence','next_action','revisit_triggers']}
 dedup=[]
 for p in f['evidence']:
  bare={k:p[k] for k in ['path','bytes','sha256']}
  if bare not in dedup:dedup.append(bare)
  body=check(bare)
  if p['path'] not in coverage_docs:
   coverage_docs[p['path']]=parse(gzip.decompress(body) if p['path'].endswith('.gz') else body)
  row=resolve(coverage_docs[p['path']],p['json_pointer'])
  assert row['commitment_id']==f['commitment_id'];row_count+=1
 if proposal_pin not in dedup:dedup.append(proposal_pin)
 expected['evidence']=dedup
 for field in ['next_action','revisit_triggers']:
  ref=dict(manifest=proposal_pin,json_pointer=f'/events/{i}/{field}',full_record_preserved=True)
  assert resolve(proposal,ref['json_pointer'])==f[field];expected[field]=ref
 expected['exact_expanded_event']=dict(manifest=proposal_pin,json_pointer=f'/events/{i}',
  full_record_preserved=True,expanded_sha256=sha(canon(f)))
 assert c==expected,(i,c['commitment_id'])
 assert resolve(proposal,c['exact_expanded_event']['json_pointer'])==f
assert row_count==2272 and len(attempts)==63
assert suffix==b''.join(canon(x)+b'\n' for x in new)
assert len(raw)==99763283 and len(suffix)==168116 and len(raw)<100000000

# Check current publication roots and their direct pins, without reopening the
# historical archive or duplicating the final public semantic/runtime review.
roots=['theory423-scoped-math-publication-v1.json','theory423-work-evidence-manifest-v1.json',
 'theory423-coordinate-delta.json','theory423-source-context-manifest-v1.json',
 'campaign-code/theory423/trajectory/publication-manifest-v1.json',
 'campaign-code/theory423/root/input-versions-v1.json']
checked_roots=[]
def walk(o):
 if isinstance(o,dict):
  if isinstance(o.get('path'),str) and isinstance(o.get('sha256'),str):yield o
  for v in o.values():yield from walk(v)
 elif isinstance(o,list):
  for v in o:yield from walk(v)
for s in roots:
 doc=parse((R/s).read_bytes());checked_roots.append(pin(s))
 for p in walk(doc):check(p)
for s in ['atlas-deltas/theory423/atlas/manifest.json','atlas-deltas/theory423/grammar-manifest.json']:
 doc=parse((R/s).read_bytes());checked_roots.append(pin(s))
 for p in walk(doc):check(p)
 if 'delta_path' in doc:assert sha((R/doc['delta_path']).read_bytes())==doc['delta_sha256']
assert (R/'search-current.json').read_bytes()==(R/'theory423-search-current-v1.json').read_bytes()
assert (R/'search-manual.md').read_bytes()==(R/'theory423-search-manual-v1.md').read_bytes()

# Snapshot file sizes of campaign additions and installed output roots. This
# deliberately avoids working-tree-wide Git rehash while the public view exists.
paths=set()
for base in ['campaign-code/theory423','atlas-deltas/theory423','planning/after-theory423']:
 paths.update(p for p in (R/base).rglob('*') if p.is_file())
paths.update(R.glob('theory423-*'));paths.update(R/f'work-{i}.md' for i in range(42577,42583))
paths.update(R/s for s in ['next-campaign-after-theory423-v1.md','search-current.json','search-manual.md',
 'research-frontier-current.json','global-relation-complex-roadmap.md',ledger_path])
changed=subprocess.check_output(['git','diff','--name-only','814c8a7c9a430d93366f1bd6040e7a1f8df35ca2','HEAD','--'],cwd=R).decode().splitlines()
paths.update(R/s for s in changed)
sizes=sorted([dict(path=str(p.relative_to(R)),bytes=p.stat().st_size) for p in paths if p.is_file()],key=lambda x:-x['bytes'])
over=[x for x in sizes if x['bytes']>=100000000];assert not over,over
out=dict(schema='Theory423IndependentInstalledDeltaIntegrity-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
 status='PASS-INSTALLED-DELTA',automatic_promotions=0,root_adjudicated=False,
 independent_of_publication_encoder=True,encoder_imported=False,full_historical_replay=False,
 ledger=pin(ledger_path),preserved_prefix=proposal['original_prefix'],prefix_line_count=old_count,
 full_proposal=proposal_pin,appended_events=64,attempt_events=63,ordinary_change_events=1,
 exact_expanded_event_comparisons=64,coverage_row_pointers_checked=row_count,
 suffix_bytes=len(suffix),suffix_sha256=sha(suffix),all_original_fields_losslessly_reconstructed=True,
 final_event_sequence=4510,decimal100MB_headroom=100000000-len(raw),
 installed_publication_roots=checked_roots,direct_publication_pin_occurrences_checked=pin_occurrences,
 unique_current_dependency_files_hashed=len(hashes),search_configuration_alias_equal=True,search_manual_alias_equal=True,
 inspected_file_sizes=len(sizes),largest_files=sizes[:12],files_at_or_above100MB=over,
 authoritative_publication_frozen=True,final_public_semantic_review_separate=True,
 later_commit_blob_check_required=True,own_directory_only=True,substantive_research_minutes=0,paper_to_execution_minutes=0)
(O/'installed-delta-audit-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps({k:out[k] for k in ['status','appended_events','coverage_row_pointers_checked','decimal100MB_headroom','direct_publication_pin_occurrences_checked','unique_current_dependency_files_hashed','inspected_file_sizes','files_at_or_above100MB']},indent=2))
