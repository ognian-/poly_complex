import json,subprocess,pathlib,copy,hashlib
P=pathlib.Path(__file__).parent;R=pathlib.Path('.');rows=[]
def write(p,d):p.write_text(json.dumps(d,sort_keys=True)+'\n')
cases=[('hierarchy',{'depth':4},{'transition':[['1','0'],['2/5','3/5']]}),('critical',{'branch':'matrix','delta':'1/128'},{'delta':'0'}),('heisenberg',{'n':3,'central':3,'label':2,'hermite':1,'time':'2/5'},{'signature':'timelike-centre'}),('thorin',{'clock':'11/2','atom_budget':256,'mellin_budget':256},{'mellin_p':['3']}),('physical',{'conditional_cut':'2/5','order':14},{'event':'iid-relabelled'}),('law',{'a':'5/1237','b':'7/9','trials':27,'output_bits':7},{'stream_labels':['same','same']})]
for mode,changed,hostile in cases:
 base=json.load(open(P/(mode+'-input-v1.json')))
 for kind,updates,success in [('changed',changed,True),('hostile',hostile,False)]:
  d=copy.deepcopy(base);d.update(updates);ip=P/f'{mode}-{kind}-input-v1.json';op=P/f'{mode}-{kind}-output-v1.json';write(ip,d)
  cmd=['./campaign-code/theory361/run-python.sh',str(P/('checks_v1.py' if mode in ['hierarchy','critical','heisenberg','thorin']else mode+'_v1.py'))]+([mode]if mode in ['hierarchy','critical','heisenberg','thorin']else[])+[str(ip)]
  r=subprocess.run(cmd,capture_output=True,text=True);op.write_text(r.stdout);(P/f'{mode}-{kind}-stderr-v1.txt').write_text(r.stderr);out=json.loads(r.stdout);good=(r.returncode==0 and out['status']!='rejected')if success else(r.returncode==2 and out['status']=='rejected');assert good,(mode,kind,r.stdout,r.stderr)
  rows.append({'mode':mode,'kind':kind,'exit':r.returncode,'result':out['status'],'input':str(ip),'output':str(op),'passed':good})
(P/'validation-v1.json').write_text(json.dumps({'schema':'Theory390AnalyticValidation-v1','rows':rows,'all_pass':all(r['passed']for r in rows),'automatic_promotions':0},indent=2)+'\n')
print(json.dumps({'all_pass':True,'count':len(rows)}))
