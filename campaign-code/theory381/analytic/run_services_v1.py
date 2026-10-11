from pathlib import Path
import json,subprocess
P=Path(__file__).resolve().parent; ROOT=P.parents[2]
def run(name,script,d):
 (P/(name+'-input-v1.json')).write_text(json.dumps(d,indent=2)+'\n');r=subprocess.run([str(ROOT/'campaign-code/theory361/run-python.sh'),str(P/script),'--input',str(P/(name+'-input-v1.json'))],capture_output=True,text=True,cwd=ROOT,timeout=180)
 (P/(name+'-output-v1.json')).write_text(r.stdout);return {'name':name,'returncode':r.returncode,'stderr':r.stderr,'output':json.loads(r.stdout)}
b={'schema':'Theory381RationalGammaBridgeInput-v1','shapes':['1/3','5/2','7/4'],'labels':['a','b','c'],'total':'7/3','common_rate':'3/2','bits':256,'cutoff_bits':48,'max_attempts':128,'minimum_total':'1/1024','absolute_error':'1/1048576','seed':381}
res=[run('bridge-positive','rational_gamma_bridge_v1.py',b),run('bridge-changed','rational_gamma_bridge_v1.py',dict(b,shapes=['2/3','3/2','11/4'],total='11/7',common_rate='5/3',seed=382)),run('bridge-unequal','rational_gamma_bridge_v1.py',dict(b,rates=['1','2','3'])),run('bridge-exponent','rational_gamma_bridge_v1.py',dict(b,total='1e100000000'))]
s={'schema':'Theory381OriginalDampedSteinInput-v1','clock':'3/2','observers':['1/4','1','4'],'subdivisions':32,'cutoff_bits':24}
res.extend([run('stein-positive','original_damped_stein_v1.py',s),run('stein-changed','original_damped_stein_v1.py',dict(s,clock='5/3',observers=['1/3','2'],subdivisions=48)),run('stein-undamped','original_damped_stein_v1.py',dict(s,observers=['0','1'])),run('stein-exponent','original_damped_stein_v1.py',dict(s,clock='1e100000000'))])
(P/'implementation-checks-v1.json').write_text(json.dumps({'results':res,'automatic_promotions':0},indent=2)+'\n')
print([(z['name'],z['returncode'],z['output']['status']) for z in res])
