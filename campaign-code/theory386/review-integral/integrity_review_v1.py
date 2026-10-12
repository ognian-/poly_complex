from pathlib import Path
from hashlib import sha256
from collections import Counter
import json,gzip
D=Path(__file__).resolve().parent;ROOT=D.parents[2];P=D.parent/'integral-history'
def read(p):
 p=Path(p);return json.loads(gzip.open(p,'rt').read()if p.suffix=='.gz'else p.read_text())
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()
def save(n,z):(D/n).write_text(json.dumps(z,indent=2)+'\n')
def pointer(d,p):
 for part in p.split('/')[1:]:d=d[int(part)]if isinstance(d,list)else d[part.replace('~1','/').replace('~0','~')]
 return d
pinchecks=[];seen=set();mismatch=[];doccache={}
def check_pin(x):
 key=x['path'],x['sha256']
 if key in seen:return
 seen.add(key);p=Path(x['path']);p=p if p.is_absolute()else ROOT/p
 if not p.exists():mismatch.append(dict(path=x['path'],kind='missing'));return
 b=p.read_bytes();ok=sha256(b).hexdigest()==x['sha256']and ('bytes'not in x or len(b)==x['bytes']);pinchecks.append(dict(path=x['path'],ok=ok))
 if not ok:mismatch.append(dict(path=x['path'],kind='digest-or-size',expected=x['sha256'],actual=sha256(b).hexdigest()))
def walk(x):
 if isinstance(x,dict):
  if 'path'in x and 'sha256'in x:check_pin(x)
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
assert sha256((P/'primary-seal-v1.json').read_bytes()).hexdigest()=='4db18c82a3d2294bf97a62e2d23512033422d0b8cd276c4bece65040693c248f'
names=['primary-seal-v1.json','candidate-records-v1.json','successor-tests-v1.json','input-versions-v1.json','all30-parent-passes-v1.json.gz','all260-facet-passes-v1.json.gz','all753-binding-passes-v1.json.gz','all-context-passes-v1.json.gz','all22-source-action-probes-v1.json.gz','all19-completed-input-uses-v1.json.gz','public-services-v1.json','dependency-manifest-v1.json'];data={n:read(P/n)for n in names}
for x in data.values():walk(x)
parents=data['all30-parent-passes-v1.json.gz']['rows'];facets=data['all260-facet-passes-v1.json.gz']['rows'];bindings=data['all753-binding-passes-v1.json.gz']['rows'];contexts=data['all-context-passes-v1.json.gz']['rows'];sources=data['all22-source-action-probes-v1.json.gz']['rows'];completed=data['all19-completed-input-uses-v1.json.gz']['rows']
assert [len(x)for x in [parents,facets,bindings,contexts,sources,completed]]==[30,260,753,1899,22,19]
assert len({(x['commitment_id'],x['facet_id'])for x in bindings})==753
assert {x['facet_id']for x in facets}=={x['facet_id']for x in bindings}
assert {x['commitment_id']for x in parents}=={x['commitment_id']for x in bindings}
assert {x['context_index']for x in contexts}==set(sum((x['all_context_indices']for x in bindings),[]))
assert not any(x['full_parent_closed']for x in parents)and not any(x['full_facet_closed']for x in facets)
assert all(x['literal_current_operand']and x['receiver_local_application']and x['remaining_operand']for x in bindings)
assert not any(x['status_changed']for x in completed)
docs=data['input-versions-v1.json']['current_documents'];canonical_count=0;referrors=[]
def check_refs(x):
 global canonical_count
 if isinstance(x,dict):
  if 'canonical_sha256'in x and 'document'in x and 'json_pointer'in x:
   doc=x['document']
   if doc in docs:
    p=docs[doc]['path']
    if p not in doccache:doccache[p]=read(ROOT/p)
    raw=canonical(pointer(doccache[p],x['json_pointer']));canonical_count+=1
    if sha256(raw).hexdigest()!=x['canonical_sha256']or len(raw)!=x.get('canonical_bytes',len(raw)):referrors.append({k:x[k]for k in ['document','json_pointer','canonical_sha256']})
  for v in x.values():check_refs(v)
 elif isinstance(x,list):
  for v in x:check_refs(v)
for n in ['all30-parent-passes-v1.json.gz','all753-binding-passes-v1.json.gz','all-context-passes-v1.json.gz']:check_refs(data[n])
spanchecks=[]
for row in read(P/'source-exact-reads-v1.json.gz'):
 for s in row['spans']:
  p=ROOT/s['path'];b=p.read_bytes();actual='\n'.join(b.decode().splitlines()[s['start_line']-1:s['end_line']]);assert sha256(b).hexdigest()==s['sha256']and actual.strip()==s['text'].strip();spanchecks.append(dict(ordinal=row['ordinal'],path=s['path'],start_line=s['start_line'],end_line=s['end_line'],sha256=s['sha256']))
for row in read(P/'additional-source-exact-reads-v1.json'):
 b=(ROOT/row['path']).read_bytes();assert sha256(b).hexdigest()==row['sha256']
 for s in row['spans']:
  assert '\n'.join(b.decode().splitlines()[s['start_line']-1:s['end_line']]).strip()==s['text'].strip();spanchecks.append(dict(path=row['path'],start_line=s['start_line'],end_line=s['end_line'],sha256=row['sha256']))
save('integrity-and-coverage-v1.json',dict(status='checked-with-explicit-mismatches'if mismatch or referrors else'checked',primary_seal_sha256='4db18c82a3d2294bf97a62e2d23512033422d0b8cd276c4bece65040693c248f',pinchecks=pinchecks,pin_mismatches=mismatch,canonical_reference_checks=canonical_count,canonical_reference_mismatches=referrors,parents=30,facets=260,bindings=753,contexts=1899,source_actions=22,completed_inputs=19,all_assigned_rows_structurally_preserved=True,source_spans=spanchecks,corpus_mutations=0,automatic_promotions=0))
print('checked',len(pinchecks),'pins',canonical_count,'canonical references',len(spanchecks),'source spans','mismatches',len(mismatch),len(referrors),flush=True)
