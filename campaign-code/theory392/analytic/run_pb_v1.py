import json,copy
from pathlib import Path
from sage.all import QQ,matrix,vector
from quadratic_pb_v1 import field,run
D=Path(__file__).parent;K=field();r=K.gen()
def pair(v):
 v=K(v);return [str(v[0]),str(v[1])]
P=[[K(67)/36-r/36,-K(31)/36+r/36],[-K(41)/160+3*r/160,K(201)/160-3*r/160]];bulk=[K(1)/2+13*r/3218,K(1)/2-13*r/3218];endpoint=[(r-23)/30,(53-r)/30]
base=dict(schema='Theory392QuadraticPB-v1',initial=list(map(pair,bulk)),transition=[[pair(z)for z in row]for row in P],depth=3,state_label='bulk-QED-Q-process',event_label='soft-cemetery-survival; original-physical-event-unidentified',spectrum_claim='canonical-PB',coefficient_field='Q(sqrt(1609)); positive embedding')
cases={'bulk':base};x=copy.deepcopy(base);x.update(initial=list(map(pair,endpoint)),state_label='endpoint-QSD-initial-Q-process',depth=4);cases['endpoint']=x
for name,edit in [('wrong-state',{'initial':list(map(pair,endpoint))}),('physical-event',{'event_label':'original-bit-12'}),('uniform-spectrum',{'spectrum_claim':'16^k'}),('rounded',{'initial':['0.66','0.34']})]:x=copy.deepcopy(base);x.update(edit);cases[name]=x
rows=[]
for name,x in cases.items():
 (D/f'pb-{name}-input-v1.json').write_text(json.dumps(x,indent=2)+'\n')
 try:y=run(x)
 except Exception as e:y=dict(status='rejected',error=str(e),automatic_promotions=0)
 (D/f'pb-{name}-output-v1.json').write_text(json.dumps(y,indent=2)+'\n');rows.append({'case':name,'status':y['status']})
Q=matrix(QQ,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]]);initial=vector(QQ,[QQ(3)/7,QQ(4)/7]);surv=Q**7*vector(QQ,[1,1]);weighted=vector(QQ,[initial[i]*surv[i]for i in range(2)]);finite=weighted/sum(weighted)
pq=matrix(K,P);b=vector(K,bulk);e=vector(K,endpoint)
# Consecutive blocks are not independent under the bulk Q law.
p00=b[0]*pq[0,0];cov=p00-b[0]**2;assert cov!=0
out=dict(cases=rows,finite_horizon7_initial=list(map(str,finite)),endpoint=list(map(str,e)),bulk=list(map(str,b)),endpoint_stationarity_defect=list(map(str,e*pq-e)),bulk_adjacent_zero_covariance=str(cov),covariance_positive=cov>0,finite_endpoint_bulk_distinct=True,event_identity='soft cemetery only; original event remains unbound',automatic_promotions=0)
assert all(x['status']=='rejected'for x in rows[2:]);(D/'pb-summary-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
