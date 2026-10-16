"""Frozen literal question evaluation before receiver aliases or new contracts."""
from pathlib import Path
import json, hashlib, re, datetime
R=Path(__file__).resolve().parents[3]; D=Path(__file__).resolve().parent
def read(p): return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes(); return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def checked(p):
 assert pin(p['path'])==p; return read(p['path'])
def tokens(x): return set(re.findall('[a-z0-9]+',x.casefold()))
p=read(str(D.relative_to(R)/'prospective-protocol-v1.json'))
qs=checked(p['questions'])['questions']; cards=checked(p['old_contracts'])['records']
docs=[dict(id=c['id'],contract=c,payload=c) for c in cards]
for i,ref in enumerate(p['raw_outputs']):
 docs.append(dict(id='unannotated-output-'+str(i),artifact=ref,payload=checked(ref)))
rows=[]
for q in qs:
 ts=tokens(q['question']+' '+q['receiver'])
 for policy in p['policies']:
  hits=[]
  for index,d in enumerate(docs):
   c=d.get('contract'); payload=d['payload']
   if policy=='typed-exact-receiver':
    if c is None or c['receiver']!=q['receiver']: continue
    score=len(ts&tokens(c['summary']))
   elif policy=='symbolic-frozen-order':
    if c is None:continue
    score=len(docs)-index
   else:
    s=json.dumps(payload,sort_keys=True) if policy=='full-row' else ' '.join(str(payload.get(k,'')) for k in ['summary','statement','receiver','question','remaining'])
    score=len(ts&tokens(s))
    if not score:continue
   hits.append((score,d))
  hits.sort(key=lambda x:(-x[0],x[1]['id']))
  checks=[]
  for score,d in hits[:p['max_checker_calls_per_question']]:
   c=d.get('contract'); exact=c is not None and c['receiver']==q['receiver']
   checks.append(dict(proposal=d['id'],score=score,receiver_exact=exact,status='REFUSED-UNANNOTATED-OUTPUT' if c is None else 'REFUSED-RECEIVER-MISMATCH' if not exact else 'NEEDS-OUTPUT-ADJUDICATION',full_question_solved=False,automatic_promotions=0))
  rows.append(dict(question_id=q['id'],policy=policy,checks=checks,checker_calls=len(checks),status='BOUNDED-NO-PATH',reason='No literal receiver and full-output contract in the frozen nineteen-card registry. Raw numerical output is not a contract. No mathematical nonexistence is claimed.'))
out=dict(schema='Theory426UnannotatedTrajectoryResults-v1',time=datetime.datetime.now(datetime.timezone.utc).isoformat(),protocol=pin(str(D.relative_to(R)/'prospective-protocol-v1.json')),questions=qs,old_contracts=len(cards),raw_outputs=len(p['raw_outputs']),rows=rows,new_annotations=0,receiver_aliases=0,mathematical_checker_executions=0,contract_guard_calls=sum(r['checker_calls']for r in rows),training_effective_sample_size=0,automatic_promotions=0)
(D/'unannotated-results-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='FROZEN',rows=len(rows),guard_calls=out['contract_guard_calls'],new_annotations=0)))
