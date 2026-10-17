"""Explicit local-question lifecycle, independent of broader parent closure."""
from common_v1 import *
from campaign_config_v1 import CAMPAIGN
from prepare_root_inputs_v2 import authority

def state_decisions(s,admission_pin,oldquestions):
 if not admission_pin:return {}
 a=s.checked(admission_pin);authority(a,f'Theory{CAMPAIGN}ScopedDiscoveryCompletionAdmission-v1')
 authority(s.checked(a['mathematical_adjudication']),f'Theory{CAMPAIGN}MathematicalAdjudication-v1')
 need(a.get('independent_reviews'),'Independent exact-question review required')
 for p in a['independent_reviews']:s.observe(p)
 old={q['id']:(q,qr)for q,qr in oldquestions};out={}
 for kind,key in [('complete','questions'),('reopen','reopenings')]:
  for i,r in enumerate(a.get(key,[])):
   ident=r['id'];need(ident in old and ident not in out,'Unknown or repeated discovery state decision')
   q,qr=old[ident];need(r['exact_predecessor_question']['manifest']==qr['manifest']and r['exact_predecessor_question']['json_pointer']==qr['json_pointer'],'Completion must bind exact current inherited question')
   need(s.resolve(r['exact_predecessor_question'])==q,'Question reference mismatch')
   need(r.get('root_adjudicated')is True and r.get('adjudicated_by')=='root'and r.get('automatic_promotions')==0 and r.get('full_parent_closed')is False,'Explicit root local decision required')
   need(type(r.get('all_consumers'))is list and r['all_consumers']==q['tests'],'Completion must retain every exact consumer in order')
   need(type(r.get('reason'))is str and r['reason'].strip()and r.get('evidence'),'Completion/reopening requires substantive reason and exact evidence')
   for p in r['evidence']:s.observe(p)
   original=s.resolve(r['exact_original_question']);need(original['id']==ident,'Wrong original discovery question')
   ancestor=q
   for depth in range(64):
    origin=ancestor.get('exact_discovery_question',ancestor.get('exact_original_question'))
    if origin:
     need(origin['manifest']==r['exact_original_question']['manifest']and origin['json_pointer']==r['exact_original_question']['json_pointer'],'Exact original question binding differs');break
    prior=ancestor.get('historical_discovery');need(prior,'Original question ancestry missing');ancestor=s.resolve(prior)
   else:need(False,'Question ancestry exceeds bound')
   if kind=='complete':
    need(r.get('question_closed')is True and not q.get('question_closed',False),'Completion requires currently pending exact question')
    need(type(r.get('reopening'))is str and r['reopening'].strip(),'Explicit watched reopening conditions required')
   else:
    need(r.get('question_closed')is False and q.get('question_closed')is True,'Only explicit new reopening can reopen completed question')
   out[ident]=(r,ref(admission_pin,'/'+key+'/'+str(i)))
 return out

def carry_state(q,qr,decision=None):
 """Original historical object is pinned; no old state or consumer is deleted."""
 out=dict(question_closed=q.get('question_closed',False),full_parent_closed=False,broader_parent_closed=False,prior_discovery_state=qr,mandatory_successor_consumers=True)
 for key in ['scoped_completion','reopening_conditions','latest_reopening','discovery_state_history']:
  if key in q:out[key]=copy.deepcopy(q[key])
 if decision:
  r,rr=decision;out['question_closed']=r['question_closed'];out['discovery_state_history']=[*out.get('discovery_state_history',[]),rr]
  if r['question_closed']:out.update(scoped_completion=rr,reopening_conditions=r['reopening'])
  else:out['latest_reopening']=rr
 out['successor_research_mode']='completed-local-operand-and-watched-reopening'if out['question_closed']else'pending-substantive-pass'
 out['automatic_reopening']=False
 return out
