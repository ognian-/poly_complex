"""Bounded Theory423 provenance audit; no mathematical replay or history traversal."""
from pathlib import Path
from collections import defaultdict, deque
import hashlib, json, subprocess, datetime, gzip

ROOT=Path(__file__).resolve().parents[3]
OWN=ROOT/'campaign-code/theory423/review-integrity'
CURRENT=ROOT/'campaign-code/theory423'
SEEDS=[
 'root/selected-records-input-v1.json','root/receiver-qualifications-v4.json',
 'root/current-producer-precedence-v1.json','root/selection-adoption-v1.json',
 'runtime/publication-role-map-v1.json','runtime/runtime-version-qualification-v1.json',
 'runtime/handoff-validation-v1.json','runtime/producer-contracts-v2.json',
 'root/new-source-followups-v1.json','geometry/new-source-followups-v1.json',
 'integral-history/new-source-followups-v1.json','analytic/source-read-receipts-v1.json',
 'geometry/source-read-pins-v1.json','geometry/source-supplement-v1.json',
 'geometry/source-ampleness-pin-v1.json','integral-history/source-to-execution-v1.json',
 'root/sources/primary-read-v1.json','root/sources/primary-read-addendum-v1.json',
 'root/ledger-encoding-admission-v1.json',
 'review-continuity/source-identity-applications-v5.json',
 'review-continuity/exact-source-body-alias-audit-v1.json',
]
def rel(p):
 try:return str(p.relative_to(ROOT))
 except ValueError:return str(p)
def path(s):return (ROOT/s).resolve()
def digest(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
def pin(p):return {'path':rel(p),'bytes':p.stat().st_size,'sha256':digest(p)}
stats={}; docs={}; queue=deque(CURRENT/s for s in SEEDS); visited=set(); failures={}; pointers=0; pins=0; bare=[]
def issue(kind,p,origin,where,detail):
 key=(kind,str(p),json.dumps(detail,sort_keys=True))
 if key not in failures:failures[key]={'kind':kind,'target':rel(p),'detail':detail,'occurrences':0,'examples':[]}
 f=failures[key];f['occurrences']+=1
 if len(f['examples'])<5:f['examples'].append({'origin':rel(origin),'pointer':where})
def check_pin(o,origin,where):
 global pins
 p=path(o['path']); pins+=1
 if not p.is_file():issue('missing',p,origin,where,{});return
 if p not in stats:stats[p]=(p.stat().st_size,digest(p))
 n,h=stats[p]
 if o.get('sha256')!=h:issue('sha256',p,origin,where,{'expected':o.get('sha256'),'actual':h})
 if 'bytes' in o and o['bytes']!=n:issue('bytes',p,origin,where,{'expected':o['bytes'],'actual':n})
 # Traverse current campaign JSON only. Historical and mirror evidence is hashed once,
 # never recursively opened as an archive-wide trust ritual.
 if p.is_relative_to(CURRENT) and p.suffix=='.json' and not p.is_relative_to(OWN):queue.append(p)
def load(p):
 if p not in docs:
  text=gzip.open(p,'rt').read() if p.suffix=='.gz' else p.read_text()
  docs[p]=json.loads(text)
 return docs[p]
def walk(o,origin,where=''):
 global pointers
 if isinstance(o,dict):
  if isinstance(o.get('path'),str) and isinstance(o.get('sha256'),str):check_pin(o,origin,where)
  elif isinstance(o.get('path'),str) and ('bytes' in o or 'json_pointer' in o):bare.append({'origin':rel(origin),'pointer':where,'value':o})
  if isinstance(o.get('json_pointer'),str):
   m=o.get('manifest') or o.get('file')
   if isinstance(m,dict) and isinstance(m.get('path'),str):
    p=path(m['path']); pointers+=1
    try:
     v=load(p)
     for k in o['json_pointer'].split('/')[1:]:
      k=k.replace('~1','/').replace('~0','~');v=v[int(k)] if isinstance(v,list) else v[k]
    except Exception as e:issue('pointer',p,origin,where,{'pointer':o['json_pointer'],'error':str(e)})
  for k,v in o.items():walk(v,origin,where+'/'+str(k).replace('~','~0').replace('/','~1'))
 elif isinstance(o,list):
  for i,v in enumerate(o):walk(v,origin,where+'/'+str(i))
while queue:
 p=queue.popleft().resolve()
 if p in visited:continue
 visited.add(p)
 # This exact deliberately malformed JSON is a hostile parser input, not a manifest.
 if p==CURRENT/'review-runtime/malformed-malformed-v1.json':continue
 try:walk(load(p),p)
 except Exception as e:issue('parse',p,p,'',{'error':str(e)})

ledger=ROOT/'discovery-frontier/commitments-v1.jsonl'; n=99595167
h=hashlib.sha256()
with ledger.open('rb') as f:
 remaining=n
 while remaining:
  b=f.read(min(1024*1024,remaining))
  if not b:break
  h.update(b);remaining-=len(b)
prefix={'path':rel(ledger),'bytes':n,'actual_read_bytes':n-remaining,'sha256':h.hexdigest(),
 'expected_sha256':'f93d626563c1a92d0dbd77a6728eb2378d99ec88992aa31965bc56ae61812313'}
prefix['matches']=prefix['sha256']==prefix['expected_sha256'] and not remaining
changed=subprocess.check_output(['git','diff','--name-only','814c8a7c9a430d93366f1bd6040e7a1f8df35ca2','HEAD','--'],cwd=ROOT).decode().splitlines()
untracked=subprocess.check_output(['git','ls-files','--others','--exclude-standard'],cwd=ROOT).decode().splitlines()
sizes=sorted([{'path':s,'bytes':(ROOT/s).stat().st_size} for s in set(changed+untracked) if (ROOT/s).is_file()],key=lambda x:-x['bytes'])
out={'schema':'Theory423BoundedArtifactPinAudit-v1','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'seeds':[pin(CURRENT/s) for s in SEEDS if (CURRENT/s).exists()],
 'current_json_documents_traversed':len(visited),'unique_files_hashed':len(stats),'pin_occurrences_checked':pins,
 'json_pointers_checked':pointers,'raw_failures':list(failures.values()),'unhashed_structured_paths':bare,
 'ledger_prefix':prefix,'changed_or_untracked_file_count':len(sizes),'largest_changed_files':sizes[:15],
 'changed_files_at_or_above_100000000_bytes':[x for x in sizes if x['bytes']>=100000000],
 'authority':'Artifact provenance only; advisory. Raw drift requires operative-versus-forensic adjudication.',
 'research_effort_credit':0,'paper_to_execution_credit':0,'automatic_promotions':0}
(OWN/'raw-pin-audit-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ['seeds','raw_failures','unhashed_structured_paths','largest_changed_files']},indent=2))
print('raw_failure_groups',len(failures),'unhashed_structured_paths',len(bare))
