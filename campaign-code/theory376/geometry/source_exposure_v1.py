"""Actual prospective retrieval and read-only primary-source exposure."""
import datetime,gzip,hashlib,json,pathlib,re,sys,subprocess
P=pathlib.Path(__file__).resolve().parent;ROOT=P.parents[2]
sys.path.insert(0,str(ROOT/'apoly'))
from reviewed_frontier_search import ReviewedFrontier
def canon(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def pin(p):p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def read(p):b=pathlib.Path(p).read_bytes();return json.loads(gzip.decompress(b)if b[:2]==b'\x1f\x8b'else b)
def write(n,x):p=P/n;assert not p.exists(),p;b=canon(x);p.write_bytes(gzip.compress(b,mtime=0)if n.endswith('.gz')else b+b'\n');return pin(p)
def terms(s):return set(re.findall('[a-z0-9][a-z0-9]{2,}',s.lower()))
A=read(P/'inventory-exposure-v1.json.gz');Q=read(P/'question-proposal-v1.json.gz')['records'];questions=[]
for q in Q:
 # Full original/current question remains pinned; the literal query includes its complete operand.
 s=canon({k:v for k,v in q.items()if k in ['id','commitment_id','facet_id','question','literal_question','literal_action','original_operative_row','current_context']}).decode()
 questions.append(dict(id=q['id'],literal_query=s))
catalog=[];pools=[]
for folder in ['literature/september-2026/mechanisms','literature/october-2026-high-value/mechanisms']:
 ids=[];pins=[]
 for f in sorted((ROOT/folder).glob('*.jsonl')):
  pins.append(pin(f))
  for ln,s in enumerate(f.read_text().splitlines(),1):
   if s.strip():ids.append(len(catalog));catalog.append(dict(index=len(catalog),path=str(f),line=ln,record=json.loads(s)))
 pools.append(dict(folder=folder,ids=ids,pins=pins))
tokens=[terms(canon(c['record']).decode())for c in catalog];orders=[];anchors={}
for q in questions:
 qt=terms(q['literal_query'])
 for pool in pools:
  rank=sorted([(len(qt&tokens[i]),i)for i in pool['ids']],key=lambda z:(-z[0],catalog[z[1]]['path'],catalog[z[1]]['line']))
  ids=[i for s,i in rank[:2]if s];orders.append(dict(question_id=q['id'],pool=pool['folder'],eligible_order=[[i,s]for s,i in rank if s],selected=ids))
  for idx in ids:
   for an in catalog[idx]['record'].get('anchors',[]):
    if all(k in an for k in ['path','start_line','end_line']):anchors.setdefault((an['path'],an['start_line'],an['end_line']),[]).append(dict(question_id=q['id'],catalog_index=idx,expected_sha256=an.get('sha256')))
cache={}
def resolve(r):
 ref=r['manifest'];path=ROOT/ref['path'];key=(str(path),ref['sha256'])
 if key not in cache:
  b=path.read_bytes();assert len(b)==ref['bytes'] and hashlib.sha256(b).hexdigest()==ref['sha256'];cache[key]=read(path)
 x=cache[key]
 for k in r['json_pointer'].lstrip('/').split('/'):
  if k:x=x[int(k)]if isinstance(x,list)else x[k.replace('~1','/').replace('~0','~')]
 if r.get('canonical_sha256'):assert hashlib.sha256(canon(x)).hexdigest()==r['canonical_sha256']
 return x
actioncards=[]
for a in A['source_actions']:
 for r in a['literal_action'].get('selected_candidate_refs',[]):
  c=resolve(r);actioncards.append(dict(GLOBAL_ordinal=a['inventory_ordinal'],source_ref=r,full_card=c))
  for an in c.get('anchors',[]):
   if all(k in an for k in ['path','start_line','end_line']):anchors.setdefault((an['path'],an['start_line'],an['end_line']),[]).append(dict(question_id='GLOBAL-'+str(a['inventory_ordinal']),original_action=True,expected_sha256=an.get('sha256')))
reads=[];missing=[]
for (path,lo,hi),uses in sorted(anchors.items()):
 f=(ROOT/path).resolve()
 if not f.is_file():missing.append(dict(path=path,start_line=lo,end_line=hi,uses=uses));continue
 b=f.read_bytes();lines=b.decode(errors='replace').splitlines();assert all(not u.get('expected_sha256')or u['expected_sha256']==hashlib.sha256(b).hexdigest()for u in uses)
 reads.append(dict(source=pin(f),start_line=lo,end_line=hi,literal_lines=lines[lo-1:hi],uses=uses))
cm=pathlib.Path('/home/ogi-agent/github/openai/math/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-September-30-2026/build/sections')
for f in sorted(cm.glob('*.tex')):
 lines=f.read_text().splitlines();reads.append(dict(source=pin(f),start_line=1,end_line=len(lines),literal_lines=lines,uses=[dict(question_id='cm19-cycle-frontier'),dict(question_id='cm15-phase-frontier')],full_bytes_exposed=True))
cp=write('physical-catalog-v1.json.gz',dict(records=catalog,pools=pools));op=write('physical-query-orders-v1.json.gz',dict(questions=questions,catalog=cp,orders=orders,rank='Literal full question token overlap, cap2 per source pool; no authority inferred.'));rp=write('primary-reads-v1.json.gz',dict(reads=reads,missing=missing,original_action_cards=actioncards,mirror_mutations=0,full_semantic_review_of_every_exposed_line_claimed=False))
config=json.loads((ROOT/'theory375-search-current-v1.json').read_bytes());owner=ReviewedFrontier(config,root=ROOT);queries=[]
for q in questions:queries.append(dict(question_id=q['id'],result=owner.query(q['literal_query'],4)))
owner.verify();owner.close();wp=write('written-reviewed-queries-v1.json.gz',dict(actual_queries=queries,library_records=458,native_ports=0,automatic_promotions=0))
cmd=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search.py','--config','theory375-search-current-v1.json','query','proper CH2 CM19 elliptic correspondence determinant seed algebraic projector','--reviewed-only','--limit','4']
r=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True);cli=write('current-cli-before-constructor-v1.json',dict(command=cmd,returncode=r.returncode,stdout=r.stdout,stderr=r.stderr));assert r.returncode==0
seal=write('before-constructor-seal-v1.json',dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),question_proposal_seal=pin(P/'question-proposal-seal-v1.json'),questions=len(questions),bindings=609,facets=205,parents=16,actions=12,physical_queries=len(orders),primary_spans=len(reads),missing_primary_spans=len(missing),catalog=cp,queries=op,primary_reads=rp,written=wp,current_cli=cli,constructor_selected=False,automatic_promotions=0))
print(json.dumps(dict(status='SEALED-SOURCE-FIRST',seal=seal,questions=len(questions),source_spans=len(reads))))
