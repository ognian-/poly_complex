"""Respect reviewed-query 4096-character guard after physical full-query pass."""
import datetime,gzip,hashlib,json,pathlib,sys,subprocess
P=pathlib.Path(__file__).resolve().parent;ROOT=P.parents[2];sys.path.insert(0,str(ROOT/'apoly'))
from reviewed_frontier_search import ReviewedFrontier
def canon(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def pin(p):p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def read(p):b=pathlib.Path(p).read_bytes();return json.loads(gzip.decompress(b)if b[:2]==b'\x1f\x8b'else b)
def write(n,x):p=P/n;assert not p.exists();b=canon(x);p.write_bytes(gzip.compress(b,mtime=0)if n.endswith('.gz')else b+b'\n');return pin(p)
Q=read(P/'question-proposal-v1.json.gz')['records'];owner=ReviewedFrontier(read(ROOT/'theory375-search-current-v1.json'),root=ROOT);rows=[]
for q in Q:
 if q['id'].startswith('binding-'):
  v=q['original_operative_row']['remaining_operand']
  if isinstance(v,str)and v[:1]=='{':
   try:
    d=json.loads(v);v=d.get('exact_primary_remaining_operand',d.get('original_remaining_operand',d))
   except ValueError:pass
  if isinstance(v,dict):v=v.get('original_remaining_operand',v.get('inherited_typed_remaining_operand',v))
  text=q['facet_id']+' '+(v if isinstance(v,str)else json.dumps(v,ensure_ascii=False))
 elif q['id'].startswith('parent-'):text=q['literal_question']['question']+' '+q['literal_question']['completion_test']
 elif q['id'].startswith('GLOBAL-'):
  a=q['literal_action']['literal_action']['full_root_retained_source_action']['action'];text=json.dumps(a,ensure_ascii=False)
 else:text=q['question']+' '+q['proposal']
 # Long literal operands are exposed through multiple exact bounded windows,
 # never silently truncated and never treated as guard discharge.
 chunks=[text[i:i+4096]for i in range(0,len(text),4096)]
 results=[dict(literal_query=s,character_offset=4096*i,result=owner.query(s,4))for i,s in enumerate(chunks)]
 rows.append(dict(question_id=q['id'],query_projection='facet identity plus literal original remaining operand; structured wrappers unwrapped, all full guards remain pinned in question and physical query',actual_queries=results))
owner.verify();owner.close();wp=write('written-reviewed-queries-v1.json.gz',dict(actual_queries=rows,library_records=458,initial_full_payload_rejected='ValueError: Supply a nonempty question of at most4096 characters; physical literal queries/primary reads completed before this rejection. No bounded search result inferred from the exception.',native_ports=0,automatic_promotions=0))
cmd=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search.py','--config','theory375-search-current-v1.json','query','proper CH2 CM19 elliptic correspondence determinant seed algebraic projector','--reviewed-only','--limit','4'];r=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True);cp=write('current-cli-before-constructor-v1.json',dict(command=cmd,returncode=r.returncode,stdout=r.stdout,stderr=r.stderr));assert r.returncode==0
reads=read(P/'primary-reads-v1.json.gz');seal=write('before-constructor-seal-v1.json',dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),question_proposal_seal=pin(P/'question-proposal-seal-v1.json'),questions=len(Q),bindings=609,facets=205,parents=16,actions=12,physical_queries=2*len(Q),primary_spans=len(reads['reads']),missing_primary_spans=len(reads['missing']),catalog=pin(P/'physical-catalog-v1.json.gz'),queries=pin(P/'physical-query-orders-v1.json.gz'),primary_reads=pin(P/'primary-reads-v1.json.gz'),written=wp,current_cli=cp,CM19_local_source_seal=pin(P/'CM19-local-source-before-constructor-v1.json'),chronology='CM19 constructor used its earlier local source seal while full literal corpus exposure completed. Remaining source-probe profiles follow this bulk seal.',automatic_promotions=0))
print(json.dumps(dict(status='SEALED-SOURCE-EXPOSURE',seal=seal,questions=len(Q),primary_spans=len(reads['reads']))))
