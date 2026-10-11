from pathlib import Path
import json,subprocess,hashlib
P=Path(__file__).resolve().parent;ROOT=P.parents[2]
def dump(n,o):(P/n).write_text(json.dumps(o,indent=2)+'\n')
def run(name,script,obj,sage=False):
 dump(name+'-input-v1.json',obj);cmd=([str(ROOT/'campaign-code/theory361/run-python.sh')] if sage else ['python3'])+[str(P/script),'--input',str(P/(name+'-input-v1.json'))];r=subprocess.run(cmd,capture_output=True,text=True,cwd=ROOT);(P/(name+'-output-v1.json')).write_text(r.stdout);return {'name':name,'returncode':r.returncode,'output':json.loads(r.stdout),'stderr':r.stderr}
base={'schema':'Theory380FixedBitGammaInput-v1','components':[{'label':'a','shape':'1/3','rate':'2'},{'label':'b','shape':'5/2','rate':'3/2'}],'bits':512,'cutoff_bits':64,'max_attempts':128,'absolute_error':'1/1048576','seed':380}
results=[run('fixedbit-positive','gamma_fixed_bits_v1.py',base,True)]
old=json.loads((ROOT/'campaign-code/theory379/review-analytic/cusp-marginal-input-v2.json').read_text());cusp=dict(base,components=old['components'],seed=381);results.append(run('fixedbit-cusp512','gamma_fixed_bits_v1.py',cusp,True))
host=dict(base,components=[{'label':'a','shape':'0','rate':'1'}]);results.append(run('fixedbit-hostile','gamma_fixed_bits_v1.py',host,True))
changed=dict(base,bits=64,cutoff_bits=32,absolute_error='1/340282366920938463463374607431768211456');results.append(run('fixedbit-insufficient','gamma_fixed_bits_v1.py',changed,True))
b={'schema':'Theory380IntegerGammaBridgeInput-v1','total':'7/3','shapes':[1,2,3],'labels':['first','second','third'],'bits':64,'seed':380};results.append(run('bridge-positive','integer_gamma_bridge_v1.py',b));c=dict(b,total='11/5',shapes=[2,1,4,1],labels=['a','b','c','d'],seed=381);results.append(run('bridge-changed','integer_gamma_bridge_v1.py',c));h=dict(b,shapes=[1,'1/2',3]);results.append(run('bridge-hostile','integer_gamma_bridge_v1.py',h));budget=dict(base,bits=64,cutoff_bits=1,max_attempts=1,absolute_error='1',seed=3);results.append(run('fixedbit-budget','gamma_fixed_bits_v1.py',budget,True));dump('implementation-checks-v1.json',{'results':results,'automatic_promotions':0});print([(r['name'],r['returncode'],r['output']['status'],r['output'].get('fair_bit_failure_union_bound')) for r in results])
