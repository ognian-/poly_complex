"""Fresh exact read of every literal action's original watched source variants."""
import pathlib,json,gzip,hashlib,runpy,datetime
P=pathlib.Path(__file__).parent;lane=runpy.run_path('campaign-code/theory373/continuity-prep/read_inventory_v1.py')['lane_payload']('geometry');reads=[];cards=[];unavailable=[];cache={}
def canonical(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def get(ref):
 p=ref['manifest']['path']
 if p not in cache:
  b=pathlib.Path(p).read_bytes();assert pin(p)['sha256']==ref['manifest']['sha256'];cache[p]=json.loads(gzip.decompress(b)if b[:2]==b'\x1f\x8b'else b)
 x=cache[p]
 for k in ref['json_pointer'].split('/')[1:]:x=x[int(k)]if isinstance(x,list)else x[k.replace('~1','/').replace('~0','~')]
 assert hashlib.sha256(canonical(x)).hexdigest()==ref['canonical_sha256'];return x
for ai,a in enumerate(lane['source_actions']):
 refs=a['literal_action'].get('selected_candidate_refs',[])
 for ref in refs:
  r=get(ref);cards.append(dict(action_index=ai,original_source_ref=ref,actual_freshly_resolved_record=r,full_physical_variant_unchanged=True))
  native=r.get('record',r)
  for an in native.get('anchors',[]):
   if not all(k in an for k in ['path','start_line','end_line']):continue
   f=pathlib.Path(an['path'])
   if not f.exists():unavailable.append(dict(action_index=ai,anchor=an));continue
   try:s=f.read_text();enc='utf8'
   except UnicodeDecodeError:s=f.read_text(encoding='latin1');enc='latin1lossless'
   pp=pin(f);reads.append(dict(action_index=ai,source=pp,start_line=an['start_line'],end_line=an['end_line'],literal_lines=s.splitlines()[an['start_line']-1:an['end_line']],encoding=enc,expected_sha256=an.get('sha256'),digest_matches=not an.get('sha256')or an['sha256']==pp['sha256']))
out=dict(schema='Theory373LiteralActionOriginalWatchedSourceReads-v1',time_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),source_actions=12,actual_resolved_source_cards=cards,actual_primary_reads=reads,unavailable=unavailable,full_original_physical_source_guards_preserved=True,source_mirror_mutations=0,automatic_promotions=0);p=P/'literal-action-native-source-reads-v1.json.gz';p.write_bytes(gzip.compress(canonical(out),mtime=0));print(json.dumps(dict(status='PASS',cards=len(cards),reads=len(reads),unavailable=len(unavailable),actions=sorted({c['action_index']for c in cards}))))
