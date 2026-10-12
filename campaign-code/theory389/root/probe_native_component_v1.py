"""Probe the current-router component before root admission; never activate aliases."""
from pathlib import Path
import json,sys,copy,gzip
from hashlib import sha256
R=Path(__file__).resolve().parents[3];sys.path.insert(0,str(R/'apoly'))
from theory389_interval_native import engine,primitive
from current_atlas_search_389 import native_extension
from types import SimpleNamespace
B=R/'campaign-code/theory389/root/native-probes';B.mkdir(exist_ok=True)
def put(name,obj):
 p=B/name;b=(json.dumps(obj,sort_keys=True,indent=2)+'\n').encode();p.write_bytes(b);return {'path':str(p.relative_to(R)),'bytes':len(b),'sha256':sha256(b).hexdigest()}
request={'schema':'Theory388EulerRequest-v1','a':'3/521','b':'5/7','n':192,'bits':192,'budget':10000}
summary=[]
for name,changes,budget in [('positive',{},3),('changed',{'a':'2/313','b':'7/11','n':80,'bits':128},3),('partial',{},2),('shape-zero',{'a':'0'},3),('tiny-shape',{'a':'1/'+str(10**90)},3),('cost-short',{'budget':100},3)]:
 req=dict(request,**changes);given=[{'id':'source','type':'EulerRequest388','value':req}];eng=engine(given);goal=eng.bind('Euler-normalization388',['source']).to_dict();q={'interface':'Euler-normalization388','inputs':['source']}
 args=SimpleNamespace(command='native',catalogue=False,execute=True,max_steps=3,reviewer='root preadmission receiver test',evidence='Theory389 independent arithmetic review',checker_budget=budget)
 out=native_extension(args,{},None,(q,given,goal));res=out['result']
 with gzip.open(B/(name+'-router-v1.json.gz'),'wt') as f:json.dump(out,f,sort_keys=True)
 summary.append(dict(name=name,status=res['status'],calls=res['checker_calls'],final=res['result'] is not None,partial_sorts=[x['value']['sort'] for x in res['partial_constructions'].values()]))
 put(name+'-given-v1.json',given);put(name+'-request-v1.json',q);put(name+'-goal-v1.json',goal)
assert [r['status'] for r in summary]==['constructed','constructed','budget-stop','no-certificate','no-certificate','no-certificate']
assert summary[2]['calls']==2 and not summary[2]['final'] and summary[2]['partial_sorts']==['SharedEulerFactors388','BetaInterval388']
hostiles={}
for sort in ['SharedEulerFactors388','BetaInterval388','DirichletInterval388']:
 try:engine([{'id':'forged','type':sort,'value':{}}]);raise AssertionError('forgery accepted')
 except ValueError as e:hostiles[sort]=str(e)
z={'sort':'OutwardRealInterval388','bits':128,'lo':'0','hi':'0'};one=dict(z,lo='1',hi='1')
for name,op,vs in [('precision','add',[one,dict(one,bits=129)]),('zero-divisor','div',[one,z]),('log-zero','log',[z])]:
 try:primitive(op,vs,128);raise AssertionError(name)
 except ValueError as e:hostiles[name]=str(e)
receipt={'status':'PASS','cases':summary,'hostiles':hostiles,'prototype_only':True,'current_aliases_changed':False,'automatic_promotions':0}
put('summary-v1.json',receipt);print(json.dumps(receipt))
