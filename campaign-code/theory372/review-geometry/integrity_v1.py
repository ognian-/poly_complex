"""Containment, pin, literal source range and local debt review, no promotions."""
import json,pathlib,hashlib
P=pathlib.Path('campaign-code/theory372/geometry'); R=P.parent/'review-geometry'
def load(p): return json.loads(pathlib.Path(p).read_text())
def sha(p):
 h=hashlib.sha256()
 with pathlib.Path(p).open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
 return h.hexdigest()
def pinned(x):
 p=pathlib.Path(x['path']); assert p.is_file() and p.stat().st_size==x['bytes'] and sha(p)==x['sha256']; return p
seal=load(P/'seal-v1.json'); pinned(seal['advisory'])
for x in seal['artifacts']: pinned(x); assert x['bytes']<100_000_000
archive=load(P/'complete-facet-source-archive-manifest-v1.json')
parts=archive.get('ordered_parts',archive.get('parts'))
h=hashlib.sha256(); total=0
for part in parts:
 p=pinned(part)
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''): h.update(b); total+=len(b)
logical=archive.get('logical_original',archive.get('logical_archive',archive.get('logical_stream')))
if logical is None: logical=dict(bytes=archive['logical_bytes'],sha256=archive['logical_sha256'])
assert logical and logical['bytes']==total and logical['sha256']==h.hexdigest()
reads=load(P/'complete-facet-primary-source-reads-v1.json'); source_cache={}; line_checks=0
for row in reads['reads']:
 p=pinned(row['source'])
 if str(p) not in source_cache:
  raw=p.read_bytes()
  encoding='latin1' if row.get('literal_encoding','UTF8').lower().startswith('latin') else 'utf8'
  try: text=raw.decode(encoding)
  except UnicodeDecodeError: text=raw.decode('latin1')
  source_cache[str(p)]=text.splitlines()
 actual=source_cache[str(p)][row['start_line']-1:row['end_line']]
 assert actual==row['actual_literal_lines'], (str(p),row['start_line'])
 line_checks+=len(actual)
for row in reads['unavailable']:
 p=pinned(row['source']); assert p.read_bytes()[:5]==b'%PDF-'
scope=load(P.parent/'execution-scope-v1.json')
def pointer(d,p):
 for k in p.split('/')[1:]:
  k=k.replace('~1','/').replace('~0','~');d=d[int(k)] if isinstance(d,list) else d[k]
 return d
def canonical(x): return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
debt=load(P/'local-debt-transitions-v1.json'); bindings=0
for row in debt['completed_local_facets']:
 assert row['local_completion_not_broad_parent_closure'] and row['native_ports']==0
 for b in row['exact_old_bindings']:
  bindings+=1
  for ref in b['full_context_refs']:
   payload=canonical(pointer(scope,ref['json_pointer']))
   assert len(payload)==ref['canonical_bytes'] and hashlib.sha256(payload).hexdigest()==ref['canonical_sha256']
  # Literal remaining operands are also preserved in the pinned original context.
  old=pointer(scope,b['full_context_refs'][0]['json_pointer'])
  assert b['old_remaining_operand'] in json.dumps(old,ensure_ascii=False)
assignment=load(P.parent/'continuity-prep/assignment-geometry-v1.json')
receivers=load(P/'receiver-passes-v1.json')['rows']; fac=load(P/'facet-source-receiver-investigations-v1.json')['facets']
assert len(receivers)==445 and len(fac)==148
assert set(x['facet_id'] for x in receivers)==set(assignment['owned_facet_ids'])
assert len({(x['commitment_id'],x['facet_id']) for x in receivers})==445
assert len(load(P/'parent-passes-v1.json')['parent_rows'])==16
assert len(load(P/'source-action-passes-v1.json')['source_actions'])==12
assert bindings==7
out=dict(schema='Theory372FreshGeometrySkepticalIntegrity-v1',status='PASS',sealed_physical_artifacts=len(seal['artifacts']),all_individual_bytes_below_100MB=True,
 archive_reconstructed_bytes=total,archive_sha256=h.hexdigest(),primary_literal_ranges=len(reads['reads']),primary_literal_lines=line_checks,distinct_primary_files=len(source_cache),PDF_only_unexamined_ranges=len(reads['unavailable']),
 parents=16,facets=148,receiver_bindings=445,literal_actions=12,exact_local_completion_binding_refs=bindings,
 coverage_authority='Advisory per-facet source/native-guard investigations; not 445 independent constructor theorems or native executions.',
 root_manual_adjudication_required=True,automatic_promotions=0,native_ports=0,broad_parent_closures=0)
(R/'integrity-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
