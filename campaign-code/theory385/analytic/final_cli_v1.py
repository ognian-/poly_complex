from pathlib import Path
import subprocess,json,time,concurrent.futures
P=Path(__file__).resolve().parent;ROOT=P.parents[2];runner=str(ROOT/'campaign-code/theory361/run-python.sh')
CASES=[('stein-native-cli-positive','stein_native_draft_v1.py','stein-positive-input-v1.json'),('stein-native-cli-changed','stein_native_draft_v1.py','stein-changed-input-v1.json'),('stein-native-cli-hostile','stein_native_draft_v1.py','stein-hostile-input-v1.json')]
def call(row):
 name,script,inp=row;t=time.time();cmd=[runner,str(P/script),'--input',str(P/inp)];p=subprocess.run(cmd,capture_output=True,text=True,timeout=180);(P/(name+'-output-v1.json')).write_text(p.stdout);(P/(name+'-stderr-v1.txt')).write_text(p.stderr);o=json.loads(p.stdout);return dict(name=name,command=cmd,returncode=p.returncode,status=o.get('status'),elapsed_seconds=time.time()-t)
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:rows=list(pool.map(call,CASES))
assert all(x['returncode']==0 for x in rows)and rows[0]['status']==rows[1]['status']=='constructed'and rows[2]['status']=='no-certificate'
(P/'runtime-corrections-v1.json').write_text(json.dumps(dict(initial_failures='Initial draft imported Goal rather than actual GoalBinding and parsed a trusted generated320bit midpoint through a256bit raw rational boundary. Corrected before sealing; initialstderr retained. Rawinputs retain strictbound, internalproducer output uses exactFraction.',final_actual_CLI_calls=rows,native_hostiles='native-composition-hostiles-v1.json',automatic_promotions=0),indent=2)+'\n');print('CLI PASS')
