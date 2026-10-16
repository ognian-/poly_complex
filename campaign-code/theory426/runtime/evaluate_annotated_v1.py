"""Deterministic typed proposals, exact guards, bounded calls; no learned policy."""
from pathlib import Path
import json,hashlib,re,subprocess,sys,datetime
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
def read(p):return json.loads((R/p).read_text())
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def checked(p):
 if pin(p['path'])!=p:raise ValueError('Changed typed-probe evidence: '+p['path'])
 return read(p['path'])
def tokens(x):return set(re.findall('[a-z0-9]+',x.casefold()))
protocol=read(str(D.relative_to(R)/'prospective-protocol-v1.json'));qs=checked(protocol['questions'])['questions'];cdoc=read(str(D.relative_to(R)/'producer-contracts-v1.json'));cards=cdoc['records'];new=cards[-6:]
assert cards[:19]==checked(protocol['old_contracts'])['records']
assert [c['complete_original_question']for c in new]==qs
calls=[]
def probe(q,c,hostile=None):
 if c['receiver']!=q['receiver']:return dict(status='REFUSED-RECEIVER-MISMATCH',useful=False,mathematical_execution=False)
 if hostile=='full-claim':return dict(status='REFUSED-UNSUPPORTED-FULL-CLAIM',useful=False,mathematical_execution=False,reason=c['missing'])
 if c.get('question_id')!=q['id']:return dict(status='REFUSED-OUTPUT-CONTRACT',useful=False,mathematical_execution=False)
 for p in c['evidence']:checked(p)
 for ref in c['record_refs']:
  doc=checked(ref['record']['manifest']);row=doc
  for part in ref['record']['json_pointer'].strip('/').split('/'):row=row[int(part)]if type(row)is list else row[part]
  if row['id']!=ref['id']:raise ValueError('Record address drift')
 result=dict(status='USEFUL-SCOPED-PARTIAL',useful=True,mathematical_execution=False,authority='Digest-checked written mathematical operand; no proof replay or automatic promotion.',outputs=c['outputs'],guards=c['guards'],residual=c['missing'],full_question_closed=False)
 service={'t426-prym-original-marking':('c49-period-coordinates','campaign-code/theory426/runtime/requests/c49-period-coordinates-changed.json'),'t426-source-integral-lift':('signed22-source','campaign-code/theory426/runtime/requests/signed22-source-positive.json')}.get(q['id'])
 if service:
  key,path=service;p=subprocess.run([sys.executable,str(D/'checked_candidates_v1.py'),key,str(R/path)],cwd=R,capture_output=True,text=True,timeout=120);out=json.loads(p.stdout)
  if p.returncode!=0:raise ValueError('Typed service probe failed')
  op=D/'trajectory-probe-responses';op.mkdir(exist_ok=True);dest=op/('probe-'+str(len(calls))+'.json');dest.write_text(p.stdout);calls.append(dict(service=key,input=pin(path),output=pin(str(dest.relative_to(R))),status=out['status']))
  result.update(mathematical_execution=True,authority='Literal checked-service instance only; candidate root mathematical admission remains separate.',service_probe=calls[-1])
 return result
rows=[]
for phase in ['annotated-visible','whole-lineage-held-out','hostile-receiver','hostile-full-claim']:
 for q,cnew in zip(qs,new):
  question=dict(q)
  if phase=='hostile-receiver':question['receiver']=q['receiver']+' / WRONG named coefficient-or-marking'
  visible=[c for c in cards if phase!='whole-lineage-held-out'or c['family']not in cnew['lineage_exclusion_families']]
  for policy in protocol['policies']:
   hits=[];ts=tokens(question['question']+' '+question['receiver'])
   for n,c in enumerate(visible):
    if policy=='typed-exact-receiver':
     if c['receiver']!=question['receiver']:continue
     score=len(ts&tokens(c['summary']))
    elif policy=='symbolic-frozen-order':score=len(visible)-n
    elif policy=='core-field':score=len(ts&tokens(c['summary']+' '+c['receiver']))
    else:
     payload={k:v for k,v in c.items()if k not in ['complete_original_question','question_id']};score=len(ts&tokens(canonical(payload).decode()))
    if score:hits.append((score,c))
   hits.sort(key=lambda h:(-h[0],h[1]['id']));checks=[]
   for score,c in hits[:3]:checks.append(dict(proposal=c['id'],family=c['family'],score=score,**probe(question,c,'full-claim'if phase=='hostile-full-claim'else None)))
   rows.append(dict(phase=phase,question_id=q['id'],literal_question=q,hostile_receiver=question['receiver']if phase=='hostile-receiver'else None,policy=policy,visible_contract_count=len(visible),excluded_families=cnew['lineage_exclusion_families']if phase=='whole-lineage-held-out'else[],checks=checks,checker_calls=len(checks),mathematical_service_calls=sum(c['mathematical_execution']for c in checks),first_useful=next((i+1 for i,c in enumerate(checks)if c['useful']),None),automatic_promotions=0))
summary=[]
for phase in ['annotated-visible','whole-lineage-held-out','hostile-receiver','hostile-full-claim']:
 for policy in protocol['policies']:
  part=[r for r in rows if r['phase']==phase and r['policy']==policy];summary.append(dict(phase=phase,policy=policy,questions=6,useful_partial=sum(r['first_useful']is not None for r in part),full_questions_closed=0,checker_calls=sum(r['checker_calls']for r in part),actual_service_calls=sum(r['mathematical_service_calls']for r in part)))
out=dict(schema='Theory426AnnotatedTrajectoryEvaluation-v1',time=datetime.datetime.now(datetime.timezone.utc).isoformat(),protocol=pin(str(D.relative_to(R)/'prospective-protocol-v1.json')),contracts=pin(str(D.relative_to(R)/'producer-contracts-v1.json')),rows=rows,summary=summary,service_probes=calls,maximum_checker_calls_per_question_policy=3,annotation_cost=cdoc['annotation_cost'],interpretation='Change in typed reachability is paid manual annotation of scoped operands. Unannotated literal address mismatch is not absence of mathematical inputs. Whole-lineage exclusion removes all companion contracts, not just one document. No trained or held-out mathematical generalization is claimed.',automatic_promotions=0)
(D/'annotated-results-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status='PASS',rows=len(rows),summary=summary)))
