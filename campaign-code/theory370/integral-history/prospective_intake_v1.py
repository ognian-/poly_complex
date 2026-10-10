"""Freeze actual complete lexical proposals before local constructor choice."""
from pathlib import Path
import json,gzip,hashlib,runpy,sys
sys.dont_write_bytecode=True
R=Path.cwd(); O=Path(__file__).resolve().parent
def canonical(x): return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def literal_bytes(x): return x.encode() if isinstance(x,str) else canonical(x)
def pin(p):
 p=Path(p); b=p.read_bytes(); return dict(path=str(p.relative_to(R)) if p.is_relative_to(R) else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(p,x):
 p=O/p; p.parent.mkdir(parents=True,exist_ok=True); b=canonical(x)+b'\n'
 if p.suffix=='.gz': b=gzip.compress(b,mtime=0)
 with p.open('xb') as f: f.write(b)
 return pin(p)
A=json.load(open(R/'campaign-code/theory370/root/assignment-integral-history-v1.json'))
requests=[]
for q in A['parents']:
 requests.append(dict(id='parent.'+q['commitment_id'],kind='parent',query=q['question'],full_question=q['question'],completion_test=q['completion_test']))
for f in A['facets']:
 incidences=[dict(index=i,commitment_id=b['commitment_id'],guards_sha256=hashlib.sha256(literal_bytes(b['guards'])).hexdigest(),remaining_operand_sha256=hashlib.sha256(literal_bytes(b['remaining_operand'])).hexdigest()) for i,b in enumerate(A['incidences']) if b['facet_id']==f]
 requests.append(dict(id='facet.'+f,kind='facet',query=f.replace('-',' '),literal_facet=f,exact_binding_indices=incidences,question_note='Complete literal guards and remaining operands retained in assigned pinned file; lexical query exposes facet name without replacing its original question.'))
for i,s in enumerate(A['source_actions']):
 a=s['literal_action']['full_root_retained_source_action']['action']
 requests.append(dict(id='sourceaction.'+str(i),kind='sourceaction',query=(s['parent']+' '+str(a.get('next_action') or a.get('falsifier_next_actual_test') or a.get('action')))[:4096],literal_action_index=i,literal_action_sha256=hashlib.sha256(canonical(s)).hexdigest()))
freeze=save('before-constructor-question-freeze-v1.json',dict(schema='Theory370IntegralHistoryQuestionFreeze-v1',baseline='5b2af526b365d28151e7edc3e0c809cad55ec84a',assignment=pin(R/'campaign-code/theory370/root/assignment-integral-history-v1.json'),blind_packet=pin(R/'campaign-code/theory370/blind/advisory-v1.json'),search_current=pin(R/'search-current.json'),search_manual=pin(R/'search-manual.md'),automatic_promotions=0,constructors_selected=False,requests=requests))
C=runpy.run_path(str(R/'campaign-code/theory368/postchange/current-watch-draft-common-v3.py')); public=C['activate_public_metadata'](C['definition_spec']())
catalog={}; rows=[]; pins=[]
for p in sorted((R/'literature').glob('*/mechanisms/*.jsonl')):
 b=p.read_bytes(); pp=pin(p); pins.append(pp)
 for n,line in enumerate(b.splitlines(),1):
  if not line.strip(): continue
  d=json.loads(line); ident=d.get('mechanism_id')
  if not ident or ident in catalog: continue
  catalog[ident]=dict(source=d,file=pp,line=n,line_sha256=hashlib.sha256(line).hexdigest())
  rows.append(dict(id=ident,kind='literature-mechanism',name=d.get('source_claim',ident),text=' '.join(str(d.get(k,'')) for k in ['source_claim','inputs','operation','outputs','guards','residual','reopening_condition','paper_id'])))
snapshot=save('complete-source-mechanism-snapshot-v1.json.gz',dict(schema='Theory370PinnedSourceMechanismSnapshot-v1',rows=catalog,library_pins=pins,source_scoped=True))
index=public['DeterministicTextIndex'](rows); outputs=[]
sys.path.insert(0,str(R/'apoly')); from reviewed_frontier_search import ReviewedFrontier
owner=ReviewedFrontier(json.load(open(R/'search-current.json')))
try:
 for req in requests:
  q=public['seal'](index); proposal=index.search(req['query'],limit=len(index.rows)); assert public['seal'](index)==q
  reviewed=owner.query(req['query'],4)
  packet=dict(schema='Theory370IntegralHistoryCompleteProspectiveProposal-v1',request=req,source_snapshot=snapshot,complete_source_proposal=proposal,source_selected=[dict(id=x['id'],full_original_source=catalog[x['id']]) for x in proposal['portfolio'][:4]],current_written_proposal=reviewed,automatic_promotions=0,guard_certificates_supplied=False,constructors_selected=False)
  p=save('proposals/'+req['id']+'.json.gz',packet); outputs.append(dict(id=req['id'],pin=p,selected=[x['id'] for x in proposal['portfolio'][:4]],eligible_source=len(proposal['portfolio']),written_eligible=reviewed['eligible_records']))
finally: owner.close()
save('before-constructor-intake-receipt-v1.json',dict(schema='Theory370IntegralHistoryProspectiveIntakeReceipt-v1',status='PASS',freeze=freeze,complete_source_snapshot=snapshot,requests=outputs,request_count=len(outputs),source_mechanisms=len(catalog),automatic_promotions=0,native_calls=0,source_mirror_mutations=0,constructors_selected=False))
print(json.dumps(dict(status='PASS',requests=len(outputs),source_mechanisms=len(catalog))))
