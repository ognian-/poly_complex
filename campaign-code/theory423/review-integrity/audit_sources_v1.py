"""Independent source-body and canonical-identity checks for current423 applications."""
from pathlib import Path
from collections import defaultdict
import hashlib,json
ROOT=Path(__file__).resolve().parents[3];D=ROOT/'campaign-code/theory423';OWN=D/'review-integrity'
def h(b):return hashlib.sha256(b).hexdigest()
def pin(p):return dict(path=str(p.relative_to(ROOT)),bytes=p.stat().st_size,sha256=h(p.read_bytes()))
def walk(o):
 if isinstance(o,dict):
  if isinstance(o.get('path'),str) and isinstance(o.get('sha256'),str):yield o
  for v in o.values():yield from walk(v)
 elif isinstance(o,list):
  for v in o:yield from walk(v)
identity_path=D/'review-continuity/source-identity-applications-v5.json'
identity=json.loads(identity_path.read_text());groups=defaultdict(set);bodies={};errors=[];web=[]
geo=json.loads((D/'geometry/source-read-pins-v1.json').read_text())
source_bodies={r['source_id']:r for r in geo['rows']}
for filename in ['source-supplement-v1.json','source-ampleness-pin-v1.json']:
 r=json.loads((D/'geometry'/filename).read_text());sid=r.get('source_id','Stacks-'+r['url'].rsplit('/',1)[-1]);source_bodies[sid.lower()]=r
def resolve_bodies(row):
 literal=str(row['literal_source_identity'])
 if literal in source_bodies:return [source_bodies[literal]]
 if literal.lower() in source_bodies:return [source_bodies[literal.lower()]]
 return [p for p in walk(row['exact_source_body']) if not p['path'].endswith(('.json','.md'))]
for i,row in enumerate(identity['rows']):
 for p in resolve_bodies(row):
  # Root applications also carry executable/proof pins in this field; those are
  # dependencies, not paper bodies, and must not merge two source identities.
  if isinstance(row['exact_source_body'],list) and not p['path'].endswith('.pdf'):continue
  f=(ROOT/p['path']).resolve(); b=f.read_bytes(); actual=h(b)
  if actual!=p['sha256']:errors.append(dict(row=i,path=p['path'],kind='body hash'))
  if 'bytes' in p and len(b)!=p['bytes']:errors.append(dict(row=i,path=p['path'],kind='body bytes'))
  groups[actual].add(str(row['source_id']));bodies[actual]=p['path']
 if isinstance(row['exact_source_body'],dict) and 'url' in row['exact_source_body']:
  web.append(dict(row=i,source_id=row['source_id'],url=row['exact_source_body']['url']))
alias_checks=[]
aliasdoc=json.loads((D/'review-continuity/exact-source-body-alias-audit-v1.json').read_text())
for r in aliasdoc['rows']:
 p=r['exact_primary_body'];f=(ROOT/p['path']).resolve();actual=h(f.read_bytes())
 ref=r['historical_active_source'];v=json.loads((ROOT/ref['manifest']['path']).read_text())
 for k in ref['json_pointer'].split('/')[1:]:v=v[int(k)] if isinstance(v,list) else v[k]
 expanded=[v]
 # The historical Zarhin body is behind its explicit /read JSON-pointer reference.
 for value in list(v.values()):
  if isinstance(value,dict) and isinstance(value.get('manifest'),dict) and 'json_pointer' in value:
   w=json.loads((ROOT/value['manifest']['path']).read_text())
   for k in value['json_pointer'].split('/')[1:]:w=w[int(k)] if isinstance(w,list) else w[k]
   expanded.append(w)
 matches=[q for q in walk(expanded) if q['sha256']==actual]
 alias_checks.append(dict(alias=r['alias'],canonical=r['canonical'],actual_sha256=actual,
  current_hash_matches=actual==p['sha256'],historical_matching_body_pins=len(matches),
  historical_reference=ref))
 if not matches:errors.append(dict(alias=r['alias'],kind='historical body absent'))
spans=[]
for row in geo['rows']:
 raw=(ROOT/row['path']).read_bytes();lines=raw.decode().splitlines()
 for s in row['spans']:
  a,b=s['lines'];variants={'joined_no_final_newline':('\n'.join(lines[a-1:b])).encode(),
   'joined_final_newline':('\n'.join(lines[a-1:b])+'\n').encode(),
   'original_line_endings':b''.join(raw.splitlines(keepends=True)[a-1:b])}
  match=[k for k,v in variants.items() if h(v)==s['sha256']]
  spans.append(dict(source_id=row['source_id'],lines=s['lines'],matching_conventions=match))
  if not match:errors.append(dict(source_id=row['source_id'],lines=s['lines'],kind='geometry span hash'))
analytic=json.loads((D/'analytic/source-read-receipts-v1.json').read_text())
for row in analytic['rows']:
 if 'body_sha256' not in row:continue
 raw=(ROOT/row['path']).read_bytes();lines=raw.decode().splitlines();a,b=row['first_line'],row['last_line']
 variants={'joined_no_final_newline':('\n'.join(lines[a-1:b])).encode(),
  'joined_final_newline':('\n'.join(lines[a-1:b])+'\n').encode(),
  'original_line_endings':b''.join(raw.splitlines(keepends=True)[a-1:b])}
 match=[k for k,v in variants.items() if h(v)==row['body_sha256']]
 spans.append(dict(path=row['path'],lines=[a,b],matching_conventions=match))
 if not match:errors.append(dict(path=row['path'],lines=[a,b],kind='analytic span hash'))
collisions=[dict(sha256=k,path=bodies[k],canonical_ids=sorted(v)) for k,v in groups.items() if len(v)>1]
out=dict(schema='Theory423IndependentSourceIdentityAudit-v1',identity_input=pin(identity_path),
 application_rows=len(identity['rows']),unique_frozen_source_bodies=len(groups),
 duplicate_body_different_canonical_ids=collisions,exact_historical_aliases=alias_checks,
 exact_read_spans=spans,web_citations=web,
 web_citation_boundary={'transcription_and_version':pin(D/'analytic/sources/primary-read-v1.json'),
 'qualification':'DLMF1.2.8 equations and local proofs are pinned. Upstream response bytes were not frozen; failed TeX downloads are explicit. These are not new source identities.'},
 new_followup_ids=identity['new_ids'],new_corpus_paper_credit=0,errors=errors,
 status='PASS-WITH-WEB-CITATION-BOUNDARY' if not errors and not collisions else 'REVIEW',
 research_effort_credit=0,paper_to_execution_credit=0,automatic_promotions=0)
(OWN/'source-identity-audit-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps({k:out[k] for k in ['application_rows','unique_frozen_source_bodies','duplicate_body_different_canonical_ids','errors','status']},indent=2))
