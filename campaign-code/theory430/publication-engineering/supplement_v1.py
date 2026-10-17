"""Join the separately accepted430 CM15 question using actual named consumer passes.
This is structural transport. Root substantive adjudication remains mandatory.
"""
from common_v1 import *
from campaign_config_v1 import *

def join_supplement(s,oldquestions,passmaps,pertests):
 ep=pin(ACCEPTED_EXTENSION);ext=s.checked(ep)
 need(ext.get('root_adjudicated')is True and ext.get('adjudicated_by')=='root'and ext.get('automatic_promotions')==0 and ext.get('mathematical_claim_admitted')is False,'Exact prospective question admission required')
 need(len(ext['rows'])==1,'One accepted prospective supplement required');q=ext['rows'][0];ident=q['id'];ns=q['tests'];need(ident=='t430-original-doubled-carrier-CM15-direction'and ns==[17,38,60,68,83,88,89],'Accepted question/consumer set differs')
 need(ident not in {r['id']for r,_ in oldquestions},'Duplicate accepted prospective question');qr=ref(ep,'/rows/0');oldquestions.append((dict(q,id=ident,tests=ns,question_closed=False),qr));advisories=[];joined={}
 for role,path in SUPPLEMENT_PASSES.items():
  pp=pin(D+path);body=s.checked(pp);key='root_rows'if role=='root'else'rows'
  for i,row in enumerate(body[key]):
   n=row['consumer_test_ordinal'];need(row['question_id']==ident and n in ns and n not in joined,'Invalid explicit supplement pass')
   need(pertests[n][0]==role,'Wrong supplement consumer owner');joined[n]=dict(role=role,actual_pass=ref(pp,'/'+key+'/'+str(i)),accepted_prospective_question=qr,structural_join_only=True)
 # Integral-history recorded these exact supplement passes in its named test rows.
 for n in [38,60]:
  role,row,rr=pertests[n];need(role=='integral-history'and 'CM15'in row['current_mathematical_pass'],'Missing actual integral CM15 pass')
  joined[n]=dict(role=role,actual_pass=rr,accepted_prospective_question=qr,structural_join_only=True)
 need(set(joined)==set(ns),'Missing explicit supplement consumer')
 for n,v in joined.items():
  key=(ident,n);need(key not in passmaps['discovery'],'Duplicate supplement pass key');passmaps['discovery'][key].append(v)
 return dict(question=qr,consumer_test_ordinals=ns,actual_consumer_passes=[joined[n]for n in ns],inherited_projection_counts_exclude_this_supplement=True,required_role_reads=ext['required_role_reads'],root_substantive_and_role_read_admission_required=True,carry_into_successor=True,automatic_promotions=0)
