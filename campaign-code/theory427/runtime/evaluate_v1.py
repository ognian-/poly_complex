"""Conditioned deterministic ranking with distinct guard and primitive budgets."""
from pathlib import Path
from hashlib import sha256
import json,re,subprocess,datetime
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;T=R/'trajectory/theory427'

def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def checked(ref):
 if pin(ref['path'])!=ref:raise ValueError('Changed frozen evidence '+ref['path'])
 return json.loads((R/ref['path']).read_text())
def read(p):return json.loads(p.read_text())
def tokens(s):return set(re.findall('[a-z0-9]+',s.casefold()))
p=read(D/'prospective-protocol-v1.json');qs=read(D/'literal-questions-v1.json')['questions'];contracts=read(D/'producer-contracts-v1.json')['records'];lock=read(D/'dependency-lock-v1.json')
for ref in lock['pins']:
 if pin(ref['path'])!=ref:raise ValueError('Dependency changed')
rows=[];actual_calls=0
for phase in p['phases']:
 for original in qs:
  q=json.loads(canonical(original));required=q['required_claim']
  if phase=='hostile-wrong-receiver':q['receiver'] += '/unproved-original-comparison'
  if phase=='hostile-false-existence-or-full-claim':required='unconditional-original-target'
  visible=[c for c in contracts if not(phase=='temporal426'and c['campaign']>426)and not(phase=='whole-lineage-held-out'and c['family']in q['lineage_exclusions'])]
  for policy in p['policies']:
   hits=[];ts=tokens(q['question']+' '+q['receiver']+' '+q['requested_operation'])
   for n,c in enumerate(visible):
    if policy=='typed-exact-receiver-action' and(q['receiver']!=c['receiver']or q['requested_operation']not in c['operations']):continue
    core=' '.join([c['summary'],c['receiver'],*c['operations']])
    score=len(visible)-n if policy=='symbolic-frozen-order'else len(ts&tokens(core))
    if score:hits.append((score,c))
   hits.sort(key=lambda x:(-x[0],x[1]['id']));checks=[];spend=0
   for score,c in hits[:p['max_contract_checks_per_question_policy']]:
    event=dict(proposal=c['id'],family=c['family'],score=score,primitive_calls=0,useful=False,full_original_closed=False,automatic_promotions=0)
    if c['receiver']!=q['receiver']:event.update(status='REFUSED-EXACT-RECEIVER',reason='No verified receiver comparison is present.')
    elif q['requested_operation']not in c['operations']:event.update(status='REFUSED-ACTION-INTERFACE',reason='No compatible output action is present.')
    elif required!='scoped-output':event.update(status='REFUSED-UNSUPPORTED-CLAIM',reason=c['remaining'])
    elif not c['executable']:event.update(status='WRITTEN-OPERAND-ONLY',reason='Written operand is not a primitive constructor.')
    elif spend+c['primitive_cost']>p['max_primitive_calls_per_question_policy']:event.update(status='BUDGET-STOP',reason='Primitive checker budget exhausted.')
    else:
     for ref in c['source_anchor']:
      if pin(ref['path'])!=ref:raise ValueError('Changed source anchor')
     checked(q['request']);checked_code=pin(c['code'])
     if checked_code!=c['code_pin']:raise ValueError('Changed producer code')
     outdir=D/'evaluation-responses';outdir.mkdir(exist_ok=True)
     key=str(len(rows))+'-'+str(len(checks));dest=outdir/(key+'.json')
     child=subprocess.run(c['launcher']+[str(R/c['code']),str(R/q['request']['path'])],cwd=R,capture_output=True,text=True,timeout=120)
     dest.write_text(child.stdout);(outdir/(key+'.stderr')).write_text(child.stderr)
     out=json.loads(child.stdout);spend+=c['primitive_cost'];actual_calls+=c['primitive_cost']
     if pin(c['code'])!=checked_code or pin(q['request']['path'])!=q['request']:raise ValueError('Mutation during probe')
     if child.returncode:raise ValueError('Unexpected exact service failure: '+child.stdout[:500])
     if c['family']=='c49-expanded-period-observer':
      if not(out['existence_certified']is False and out['roundtrip_coefficients_verified']is True and len(out['retained_guards'])==4):raise ValueError('Lost conditional guard')
      terminal='conditional'
     elif c['family']=='polynomial-divided-power-choice':
      if not(out['preserves_all_PD_operations']is True and out['gamma3_defect']=='0'and 'inverse_map'in out):raise ValueError('Missing operation comparison')
      terminal='useful-partial'
     else:
      if not(out['exact_identity_verified']is True and out['coefficients_integral']is True):raise ValueError('Missing norm identity')
      terminal='useful-partial'
     event.update(status='VERIFIED-SCOPED-ACTION',useful=True,terminal_class=terminal,primitive_calls=c['primitive_cost'],response=pin(dest),guards=c['guards'],remaining=c['remaining'],authority='Checked literal instance; no atlas mutation or native construction.')
    checks.append(event)
    if event['useful']:break
   useful=next((i+1 for i,e in enumerate(checks)if e['useful']),None)
   row=dict(schema='AtlasTrajectory-v1',trajectory_id='t427-'+str(len(rows)),campaign=427,frozen_commit=checked(p['baseline'])['baseline_commit'],origin_class='conditioned-manual-contract',phase=phase,question_id=q['id'],family=q['family'],policy=policy,source_interface=q['receiver'],target_interface=q['requested_operation'],visible_contract_ids=[c['id']for c in visible],configuration=p['configuration'],protocol=pin(D/'prospective-protocol-v1.json'),contracts=pin(D/'producer-contracts-v1.json'),max_guard_checks=3,max_primitive_calls=2,proposal_order=[c['id']for _,c in hits],checks=checks,guard_checks=len(checks),primitive_service_calls=spend,first_useful=useful,terminal_class=checks[useful-1]['terminal_class']if useful else 'bounded-no-path',full_original_closed=False,automatic_promotions=0,atlas_mutations=0,guard_retention=True,blinding='conditioned; no learned model',reopening='New exact receiver/action producer, verified comparison map, guard certificate or admitted later interface.',feedback='Retain scoped conditional or operation output and missing original comparison.'if useful else 'No compatible producer within frozen visible contracts and budgets; preserve question.')
   if phase=='feedback-after-guard':
    previous=next(r for r in rows if r['phase']=='hostile-false-existence-or-full-claim'and r['question_id']==q['id']and r['policy']==policy)
    row['feedback_from_trajectory']=previous['trajectory_id']
    row['feedback_applied']=dict(previous_requested_claim='unconditional-original-target',new_requested_claim='scoped-output',change='Return to the predeclared scoped partial after explicit unsupported-claim refusal; the original full question is retained.',prior_statuses=[e['status']for e in previous['checks']],new_receiver_aliases=0,new_certificates=0)
   row['outcome_reasons']=[e['status']for e in checks] or ['NO-VISIBLE-EXACT-RECEIVER-ACTION']
   row['state_hash']=sha256(canonical({k:row[k]for k in ['source_interface','target_interface','visible_contract_ids','configuration','protocol']})).hexdigest()
   rows.append(row)
summary=[]
for phase in p['phases']:
 for policy in p['policies']:
  rs=[r for r in rows if r['phase']==phase and r['policy']==policy]
  summary.append(dict(phase=phase,policy=policy,questions=len(rs),useful_partials=sum(r['first_useful']is not None for r in rs),guard_checks=sum(r['guard_checks']for r in rs),primitive_calls=sum(r['primitive_service_calls']for r in rs),full_original_closed=0,guard_retention=all(r['guard_retention']for r in rs)))
T.mkdir(exist_ok=True,parents=True);(T/'episodes-v1.jsonl').write_text(''.join(json.dumps(r,sort_keys=True)+'\n'for r in rows))
result=dict(schema='Theory427RuntimeTrajectoryEvaluation-v1',time=datetime.datetime.now(datetime.timezone.utc).isoformat(),rows=len(rows),summary=summary,primitive_calls=actual_calls,episodes=pin(T/'episodes-v1.jsonl'),protocol=pin(D/'prospective-protocol-v1.json'),contracts=pin(D/'producer-contracts-v1.json'),training_ESS=0,automatic_promotions=0)
(D/'evaluation-v1.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
