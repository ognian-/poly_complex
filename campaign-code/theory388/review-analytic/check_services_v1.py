from pathlib import Path
import os,sys,json,runpy,copy,traceback,time
ROOT=Path(__file__).resolve().parents[3]; OUT=Path(__file__).resolve().parent;SRC=ROOT/'campaign-code/theory388/analytic';sys.path.insert(0,str(SRC))
def dump(p,d): (OUT/p).write_text(json.dumps(d,indent=2)+'\n')
contracts=json.load(open(SRC/'callable-contracts-v1.json'))['contracts'];receipts=[]
updates={
'interval':{'request':{'schema':'Theory388EulerRequest-v1','a':'5/271','b':'7/9','n':48,'bits':128,'budget':5000}},
'correlated':{'probability':'4/9','cells':3},'moving':{'supports':['2','4','7'],'weights':['2/5','2/5','1/5'],'dampings':['1/3','2/3','5/3']},
'entropy':{'power':'11/4','log_threshold':23,'duration':'7/3','amplitude':'1/288'},
'doeblin':{'q':'11/4','heat_time':'9/20','clock_time':'52'},
'cir':{'epsilon':'1/9','R':'16/9','x':'4/9','y':'1','time':'1/3','terms':24,'common_event_eta':'20/81'},
'angular':{'q':'2477/500','subdivisions':16},'contact':{'delta':'1/81','exponent':'2/3','cutoff':'121','robin':'2/3'},
'pinching':{'fiber_weights':['3/7','4/7'],'rate':'7/3','amplitude':'1/864','q':'7/3'},
'gamma':{'shape':'5/271'},'clifford':{'cutoff':19,'frequency':4},'foxh':{'laplace_argument':'5/4','cells':1024,'bisections':28},
'halfstein':{},'convolution':{'x':'9/4','endpoint_bits':21},'ruled':{'y':['3/2','5/4','7/3'],'probability':'4/9'},
'sector':{'q':'7/3','ancillas':[2,4,7],'sector_cos_lower':'3/5'},'primitive':{'operation':'exp','inputs':[{'sort':'OutwardRealInterval388','bits':96,'lo':'-1','hi':'1'}]}}
hostiles={
'interval':lambda d:d['request'].update(budget=101),
'correlated':lambda d:d.update(boundary='original-global-periodic-domain'),
'moving':lambda d:d.update(dampings=['1','1','2']),
'entropy':lambda d:d.update(power='2'),
'doeblin':lambda d:d.update(receiver='different-target-same-dimension'),
'cir':lambda d:d.update(epsilon='0'),
'angular':lambda d:d.update(amplitude='1/100'),
'contact':lambda d:d.update(exponent='1'),
'pinching':lambda d:d.update(fiber_weights=['0','1']),
'gamma':lambda d:d.update(source_port='physical-history-bits'),
'clifford':lambda d:d.update(receiver='actual-Fermat-full-heat-module'),
'foxh':lambda d:d.update(laplace_argument='0'),
'halfstein':lambda d:d['source'].update(families=['same','same']),
'convolution':lambda d:d.update(x='2'),
'ruled':lambda d:d.update(original_force='matched-by-coordinate-change'),
'sector':lambda d:d.update(receiver='full-nonconstant-Fourier-weakstar-domain'),
'primitive':lambda d:d.update(operation='log',inputs=[{'sort':'OutwardRealInterval388','bits':96,'lo':'0','hi':'1'}])}
for c in contracts:
 key=c['id'].split('t388-analytic-')[1]; d=json.load(open(ROOT/c['input_example']['path']));d.update(updates[key]);
 if key=='halfstein':d['source']['scales']=['2','5'];d['source']['families']=['review-polar-left','review-polar-right']
 mod=runpy.run_path(str(ROOT/c['implementation']['path']));fn=mod['run'];rec={'id':c['id'],'changed_input':key+'-changed-input-v1.json','hostile_input':key+'-hostile-input-v1.json'}
 for typ in ['changed','hostile']:
  x=copy.deepcopy(d)
  if typ=='hostile':hostiles[key](x)
  dump(key+'-'+typ+'-input-v1.json',x);start=time.monotonic()
  try:out=fn(x); rec[typ+'_status']=out.get('status');rec[typ+'_raised']=False
  except Exception as e:out={'status':'rejected','exception_type':type(e).__name__,'reason':str(e)};rec[typ+'_status']='rejected';rec[typ+'_raised']=True
  dump(key+'-'+typ+'-output-v1.json',out);rec[typ+'_seconds']=time.monotonic()-start
 rec['changed_pass']=rec['changed_status'] not in ['rejected'];rec['hostile_pass']=rec['hostile_status']=='rejected';receipts.append(rec);dump('service-check-results-v1.json',{'rows':receipts,'automatic_promotions':0});print(key,rec['changed_status'],rec['hostile_status'],flush=True)
 # budget partial is verified separately, without interpreting a direct comparison as a budgeted construction.
 if key in ['halfstein','interval']:
  x=copy.deepcopy(d);x['checker_budget']=1;dump(key+'-partial-input-v1.json',x);dump(key+'-partial-output-v1.json',fn(x))
print('complete',len(receipts),flush=True)
