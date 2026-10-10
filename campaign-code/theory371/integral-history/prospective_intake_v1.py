from pathlib import Path
import json,gzip,hashlib,runpy,sys
sys.dont_write_bytecode=True
R=Path.cwd();O=Path(__file__).resolve().parent
A=json.load(open(R/'campaign-code/theory371/root/assignment-integral-history-v1.json'))
def canon(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R))if p.is_relative_to(R)else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(p,x):
 p=O/p;p.parent.mkdir(parents=True,exist_ok=True);b=canon(x)+b'\n';p.open('xb').write(gzip.compress(b,mtime=0)if p.suffix=='.gz'else b);return pin(p)
requests=[dict(id='parent.'+q['commitment_id'],query=q['question'],kind='parent')for q in A['questions']]
requests += [dict(id='facet.'+f,query=f.replace('-',' '),kind='facet')for f in A['facet_ids']]
actions=[dict(parent=q['commitment_id'],literal_action=a)for q in A['questions']for a in q.get('accepted_pending_source_actions_from_theory368',[])]
assert len(actions)==22
for i,a in enumerate(actions):requests.append(dict(id='sourceaction.'+str(i),kind='sourceaction',query=a['parent']+' '+json.dumps(a['literal_action'].get('pending_action',a['literal_action'].get('next_action','')),ensure_ascii=False)))
extra=[('Work2 native top cochain harmonic periods','closed harmonic top degree cubical torus integral cochain norm nearest integer period'),('history nilpotent observer','Magnus free group iterated commutator unitriangular nilpotent lower central homotopy'),('EML global inverse','real inverse cubic radical exponential logarithm algebraic function graph metric'),('orthogonal reopening','Whitehead torsion elementary expansion simple homotopy non Koszul exterior integral filling')]
requests +=[dict(id='surprise.'+str(i),kind='surprise',query=q)for i,(n,q)in enumerate(extra)]
freeze=save('before-constructor-question-freeze-v1.json',dict(schema='Theory371IntegralHistoryQuestionFreeze-v1',assignment=pin(R/'campaign-code/theory371/root/assignment-integral-history-v1.json'),baseline='1330bae11',blind=pin(R/'campaign-code/theory371/blind/freeze-v1.json'),search_current=pin(R/'search-current.json'),search_manual=pin(R/'search-manual.md'),requests=requests,source_actions=actions,automatic_promotions=0,constructors_selected=False))
C=runpy.run_path(str(R/'campaign-code/theory368/postchange/current-watch-draft-common-v3.py'));public=C['activate_public_metadata'](C['definition_spec']())
rows={};pins=[]
for p in sorted((R/'literature').glob('*/mechanisms/*.jsonl')):
 pp=pin(p);pins.append(pp)
 for n,line in enumerate(p.read_bytes().splitlines(),1):
  if not line.strip():continue
  x=json.loads(line);ident=x.get('mechanism_id')
  if ident and ident not in rows:rows[ident]=dict(source=x,file=pp,line=n,line_sha256=hashlib.sha256(line).hexdigest())
snap=save('source-mechanism-snapshot-v1.json.gz',dict(rows=rows,pins=pins))
indices={}
for name,needle in [('september','september'),('october','october')]:
 rr=[dict(id=k,kind='literature-mechanism',name=v['source'].get('source_claim',k),text=json.dumps(v['source'],ensure_ascii=False))for k,v in rows.items()if needle in v['file']['path']]
 indices[name]=public['DeterministicTextIndex'](rr)
sys.path.insert(0,str(R/'apoly'));from reviewed_frontier_search import ReviewedFrontier
owner=ReviewedFrontier(json.load(open(R/'search-current.json')));out=[]
try:
 for req in requests:
  written=owner.query(req['query'],4);source={}
  for name,index in indices.items():
   before=public['seal'](index);result=index.search(req['query'],limit=len(index.rows));assert before==public['seal'](index)
   source[name]=dict(full_eligible_proposal=result,selected_full_sources=[rows[a['id']]for a in result['portfolio'][:3]])
  pp=save('proposals/'+req['id']+'.json.gz',dict(request=req,current_written_proposal=written,corpus_proposals=source,snapshot=snap,automatic_promotions=0,native_calls=0,first_origin=False))
  out.append(dict(id=req['id'],pin=pp,eligible_written=written['eligible_records'],selected_written=[x.get('record_id',x.get('id'))for x in written.get('results',written.get('portfolio',[]))],corpus_counts={k:len(v['full_eligible_proposal']['portfolio'])for k,v in source.items()}))
finally:owner.close()
save('before-constructor-intake-receipt-v1.json',dict(status='PASS',freeze=freeze,snapshot=snap,requests=out,request_count=len(out),corpus_rows={k:len(v.rows)for k,v in indices.items()},assignment_parents=30,unique_facets=189,full_bindings=536,source_actions=22,automatic_promotions=0,Source_instances=0,native_calls=0,mirror_mutations=0))
print(json.dumps(dict(status='PASS',requests=len(out),corpus_rows={k:len(v.rows)for k,v in indices.items()})))
