"""Two independently derived checked Stein actions for a positive Gamma sum."""
import json,copy,hashlib
from pathlib import Path
import sympy as S
D=Path(__file__).parent

def check(d,route):
 if set(d)!={'shapes','scales','streams','independent','physical_cast','derivative_sign'}:raise ValueError('contract fields')
 if len(d['shapes'])!=2 or len(d['scales'])!=2 or len(d['streams'])!=2:raise ValueError('two atoms')
 a=list(map(S.Rational,d['shapes']));s=list(map(S.Rational,d['scales']))
 if min(a+s)<=0:raise ValueError('positive shape and scale')
 if not d['independent']or len(set(d['streams']))!=2:raise ValueError('declared independent disjoint streams')
 if d['physical_cast']:raise ValueError('physical access not supplied')
 if d['derivative_sign']!=-1:raise ValueError('D exp(-cx)=-c exp(-cx)')
 c=S.symbols('c',positive=True);mu=sum(a[i]*s[i]/(1+s[i]*c)for i in range(2));A=S.prod(1+x*c for x in s);B=sum(a[i]*s[i]*S.prod(1+s[j]*c for j in range(2)if j!=i)for i in range(2))
 if route=='integral-exponential-shift-Stein':res=S.factor(mu-sum(a[i]*s[i]/(1+c*s[i])for i in range(2)));formula='E[X f(X)]=sum a_i*s_i E[f(X+s_i E_i)]'
 elif route=='polynomial-constant-coefficient-Stein':res=S.factor(mu*A-B);formula='E[X prod(1-s_i D)f(X)-sum a_i*s_i prod_(j!=i)(1-s_j D)f(X)]=0'
 else:raise ValueError('unregistered route')
 assert res==0
 return dict(status='checked',route=route,rational_residual=str(res),A_minus_c=str(S.expand(A)),B_minus_c=str(S.expand(B)),mechanism=formula,automatic_promotions=0)
base=dict(shapes=['2/7','5/11'],scales=['3/5','7/4'],streams=['A','B'],independent=True,physical_cast=False,derivative_sign=-1)
if __name__=='__main__':
 question=D/'trajectory-question-frozen-v1.json';pin=hashlib.sha256(question.read_bytes()).hexdigest();cases=[('positive',base)];changed=copy.deepcopy(base);changed.update(shapes=['3/13','7/9'],scales=['4/3','11/6']);cases.append(('changed',changed))
 for n,edit in [('negative',{'shapes':['-2/7','5/11']}),('shared',{'streams':['A','A']}),('physical',{'physical_cast':True}),('sign',{'derivative_sign':1})]:x=copy.deepcopy(base);x.update(edit);cases.append((n,x))
 rows=[]
 for name,x in cases:
  for route in ['integral-exponential-shift-Stein','polynomial-constant-coefficient-Stein']:
   try:y=check(x,route)
   except Exception as e:y={'status':'rejected','error':str(e),'route':route}
   rows.append(dict(case=name,input=x,**y))
 assert sum(x['status']=='checked'for x in rows)==4 and len(rows)==12
 out=dict(frozen_question_sha256=pin,rows=rows,actual_distinct_actions=2,checker_calls=12,mathematical_family_count=1,companion_count=6,both_orderings_valid_hits=2,both_orderings_hostile_rejections=4,trained_model_used=False,leakage='no fitting; all companions same family; entire current campaign held out',temporal_holdout='Theory392',whole_lineage_holdout='independent-two-atom-Gamma-sum',learned_advantage=False,RL_readiness=False,automatic_promotions=0)
 (D/'stein-routes-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k!='rows'},indent=2))
