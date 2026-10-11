"""Resolve every literal GLOBAL action's original pinned candidate and primary bytes."""
import json,gzip,hashlib,pathlib
P=pathlib.Path(__file__).resolve().parent;ROOT=P.parents[2]
def canon(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def pin(p):p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def resolve(r):
 ref=r['manifest'];p=ROOT/ref['path'];b=p.read_bytes();assert len(b)==ref['bytes']and hashlib.sha256(b).hexdigest()==ref['sha256'];x=json.loads(gzip.decompress(b)if b[:2]==b'\x1f\x8b'else b)
 for k in r['json_pointer'].lstrip('/').split('/'):x=x[int(k)]if isinstance(x,list)else x[k.replace('~1','/').replace('~0','~')]
 if r.get('canonical_sha256'):assert hashlib.sha256(canon(x)).hexdigest()==r['canonical_sha256']
 return x
A=json.loads((P/'inventory-exposure-v1.json').read_bytes());cards=[];reads=[]
for i,a in enumerate(A['source_actions']):
 for r in a['literal_action'].get('selected_candidate_refs',[]):
  c=resolve(r);cards.append(dict(action_index=i,ref=r,full_card=c))
  for an in c.get('anchors',[]):
   f=(ROOT/an['path']).resolve();b=f.read_bytes();assert hashlib.sha256(b).hexdigest()==an['sha256'];lines=b.decode().splitlines();reads.append(dict(action_index=i,source=pin(f),start_line=an['start_line'],end_line=an['end_line'],literal_lines=lines[an['start_line']-1:an['end_line']],purpose=an.get('purpose'),original_card_guard=c.get('guards'),mechanism_id=c.get('mechanism_id')))
out=dict(schema='Theory375LiteralGLOBALActionOriginalSourceReads-v1',action_count=12,global_ordinals=[0,1,2,9,10,11,31,35,36,37,41,42],actual_resolved_source_cards=cards,actual_primary_reads=reads,mirror_mutations=0,source_applicability_not_inferred=True,automatic_promotions=0)
(P/'literal-action-original-primary-reads-v1.json.gz').write_bytes(gzip.compress(canon(out),mtime=0));print(json.dumps(dict(status='PASS',cards=len(cards),primary_spans=len(reads),actions=12)))
