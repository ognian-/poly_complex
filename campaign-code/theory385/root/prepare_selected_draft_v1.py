"""Normalize advisory candidates for root review; never confers admission."""
from pathlib import Path
from hashlib import sha256
import copy,gzip,json
R=Path(__file__).resolve().parents[3];D=Path('campaign-code/theory385')
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b) if str(p).endswith('.gz') else b)
def pin(p):
 p=Path(p);p=p.relative_to(R) if p.is_absolute() else p;b=(R/p).read_bytes()
 return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def norm(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():
   p=Path(x['path'])
   # Advisory source pins may point at an explicitly read-only external mirror;
   # preserve those separately rather than pretending they are repo artifacts.
   if p.is_absolute() and not p.is_relative_to(R):return x
   q=pin(p);assert (q['bytes'],q['sha256'])==(x['bytes'],x['sha256']),p
   return dict(x,**q)
  return {k:norm(v) for k,v in x.items()}
 if isinstance(x,list):return [norm(v) for v in x]
 return x
rows=[]
for lane in ['geometry','integral-history','analytic','root']:
 p=D/lane/('candidate-records-v2.json' if lane=='geometry' else 'candidate-records-v1.json');doc=read(p)
 if isinstance(doc,list):rs=doc
 else:rs=doc.get('scoped',doc.get('records',doc.get('candidates',doc.get('rows'))))
 assert isinstance(rs,list),(lane,list(doc))
 for old in rs:
  q=norm(copy.deepcopy(old));q['id']=q.get('id',q.get('record_id',q.get('candidate_id')))
  q['parents']=q.get('parents',q.get('parent_ids'));assert q['parents'],q['id']
  q['watched_facets']=q.get('watched_facets',q.get('facet_ids',q.get('existing_facets',[])))
  if not q['watched_facets']:
   q['watched_facets']=sorted({x['facet_id'] for x in q.get('existing_bindings',[])})
  assert q['watched_facets'],q['id']
  q.setdefault('evidence',[]);q['evidence'].append(pin(p))
  if isinstance(q.get('proof',q.get('written_proof')),dict):q['evidence'].append(q.get('proof',q.get('written_proof')))
  q['remaining_operand']=q.get('remaining_operand',q.get('residual'))
  assert q['remaining_operand'],q['id']
  if isinstance(q['remaining_operand'],list):q['remaining_operand']=' '.join(q['remaining_operand'])
  q.update(schema='ReviewedTypedMathematics-v1',campaign='Theory385',integration_lane=lane,
   record_kind='scoped-result',authority_class='root-review-pending',status='candidate-awaiting-root-admission',
   root_adjudicated=False,root_adjudication_required=True,semantic_executable=False,native_ports=0,
   native_input_inferred=False,receiver_scope_binding=False,full_parent_closed=False,
   original_completion_tests_pending=True,automatic_promotions=0)
  if isinstance(q.get('guards'),str):q['guards']=[q['guards']]
  q.setdefault('guards',[]).append('Only the stated receiver-local clause is proposed; every broader original completion test and historical guard remains operative.')
  rows.append(q)
assert len(rows)==len({r['id'] for r in rows})
inv=read(D/'continuity-prep/generated/operative-inventory-v1.json')['incidences']
operative={(x['commitment_id'],x['facet_id']) for x in inv if x['operative_assignment_required']}
for r in rows:assert any((p,f) in operative for p in r['parents'] for f in r['watched_facets']),r['id']
out=dict(records=rows,root_adjudicated=False,automatic_promotions=0,selection_status='draft for manual root and independent review; no publication authority')
p=R/D/'root/selected-records-draft-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2,sort_keys=True,ensure_ascii=False)+'\n')
print(json.dumps(dict(status='ROOT-SELECTION-DRAFT',records=len(rows))))
