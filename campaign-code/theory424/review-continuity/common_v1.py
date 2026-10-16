from pathlib import Path
from hashlib import sha256
from collections import defaultdict
import json,gzip
R=Path(__file__).resolve().parents[3]; O=Path(__file__).parent; D='campaign-code/theory424/'; P=str(O.relative_to(R))+'/'
_cache={};_pins={}
def canonical(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n').encode()
def path(p):return p['path']if isinstance(p,dict)else str(p)
def pin(p):
 s=path(p)
 if s in _pins:
  r=_pins[s]
  if isinstance(p,dict):assert p['bytes']==r['bytes']and p['sha256']==r['sha256'],('PIN',s)
  return dict(r)
 q=Path(s);q=(q if q.is_absolute()else R/q).resolve()
 if s not in _pins:
  b=q.read_bytes();_pins[s]=dict(path=str(q.relative_to(R))if q.is_relative_to(R)else s,bytes=len(b),sha256=sha256(b).hexdigest())
 r=_pins[s]
 if isinstance(p,dict): assert p['bytes']==r['bytes']and p['sha256']==r['sha256'],('PIN',s)
 return dict(r)
def read(p):
 s=pin(p)['path']
 if s not in _cache:
  b=(R/s).read_bytes();_cache[s]=json.loads(gzip.decompress(b)if s.endswith('.gz')else b)
 return _cache[s]
def ref(p,q=''):return dict(manifest=pin(p),json_pointer=q,full_record_preserved=True)
def resolve(r):
 j=read(r['manifest'])
 for k in r['json_pointer'].split('/')[1:]:j=j[int(k)]if isinstance(j,list)else j[k.replace('~1','/').replace('~0','~')]
 return j
def save(stem,j,gz=False):
 b=canonical(j);b=gzip.compress(b,mtime=0)if gz else b
 assert len(b)<100000000
 p=O/(stem+'.json'+('.gz'if gz else''));assert not p.exists()or p.read_bytes()==b,('IMMUTABLE',str(p));p.write_bytes(b);return pin(p)
def pair(r):return r['commitment_id'],r['facet_id']
def rows(p,key='rows'):return [(r,ref(p,'/'+key+'/'+str(i)))for i,r in enumerate(read(p)[key])]
def skey(r):
 sid=r.get('source_id',r.get('id'));kind='literal'if type(sid)is int or str(sid).isdecimal()else'supplemental';return kind,int(sid)if kind=='literal'else sid
RUNTIME_ROLE_MAP=D+'runtime/publication-role-map-v1.json'
RUNTIME_INPUTS={n:D+'runtime/'+n for n in ['runtime-literal-coverage-v1.json','discovery-consumer-passes-v1.json','source-consumer-passes-v1.json','discussion-consumer-passes-v1.json']}
LITERAL_FILES={
'analytic':[(D+'analytic/literal-results-v1.json.gz','rows')],
'integral-history':[(D+'integral-history/literal-facet-handoff-v1.json.gz','rows')],
'geometry':[(D+'geometry/complete-literal-passes-v1.json','rows')],
'root-marking':[(D+'root/marking/consumer-handoff-v1.json','watched_producer_passes')],
'root-octic':[(D+'root/octic/consumer-handoff-v1.json','watched_producer_passes')],
'root-runtime':[(RUNTIME_INPUTS['runtime-literal-coverage-v1.json'],'rows')]}
DISCOVERY_FILES=[D+'analytic/discovery-consumer-results-v1.json.gz',D+'integral-history/discovery-consumer-probes-v1.json.gz',D+'geometry/discovery-consumer-passes-v1.json',D+'root/marking/discovery-consumer-probes-v1.json',D+'root/octic/discovery-consumer-probes-v1.json',RUNTIME_INPUTS['discovery-consumer-passes-v1.json']]
SOURCE_FILES=[D+'analytic/source-action-results-v1.json',D+'integral-history/source-consumer-passes-v1.json',D+'geometry/source-consumer-passes-v1.json',D+'root/marking/source-consumer-probes-v1.json',D+'root/octic/source-consumer-probes-v1.json',RUNTIME_INPUTS['source-consumer-passes-v1.json']]
def opening():
 I=read(D+'root/opening/inventory-v1.json'); IN=I['complete_inputs'];S=read(D+'root/execution-scope-v1.json'); B=read(IN['complete_binding_handoff'])['rows'];T=read(IN['complete_receiver_routing'])['rows'];ctx=read(IN['complete_context_inventory'])['contexts'];V=read(IN['complete_literal_variants'])['rows'];by=defaultdict(list)
 for i,c in enumerate(ctx):by[pair(c)].append(i)
 op={tuple(x)for x in read(IN['operative_binding_view'])['operative_pairs']};assert len(B)==len(T)==2272 and len(op)==2272 and len(ctx)==5353 and len(V)==601
 assert all(pair(b)==pair(t)for b,t in zip(B,T));assert op=={pair(b)for b in B if not b['facet_closed']};assert sum(len(by[k])for k in op)==5067
 return I,IN,S,B,T,ctx,V,by,op

DISCUSSION_FILES=[D+'analytic/discussion-consumer-results-v1.json',D+'integral-history/discussion-consumer-passes-v1.json',D+'geometry/discussion-consumer-passes-v1.json',D+'root/marking/discussion-consumer-results-v1.json',D+'root/octic/discussion-consumer-results-v1.json',RUNTIME_INPUTS['discussion-consumer-passes-v1.json']]

# Exact current inventory, never guessed from campaign numbers.
OPENING_COUNTS=read(D+'root/opening/inventory-v1.json')['counts']

def discussion_id(r):
 if 'persistent_question_id' in r:return r['persistent_question_id']
 old=resolve(r.get('exact_inherited_discussion',r.get('exact_original_discussion_consumer',r.get('full_original_discussion_consumer'))))
 assert old['consumer_test_ordinal']==r['consumer_test_ordinal']
 return old['persistent_question_id']

