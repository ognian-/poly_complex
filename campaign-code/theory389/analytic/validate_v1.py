import json,subprocess,hashlib
from pathlib import Path
P=Path(__file__).resolve().parent;ROOT=P.parents[2];py=ROOT/'campaign-code/theory361/run-python.sh';rows=[]
def run(mode,label,updates,expect):
 d=json.load(open(P/(mode+'-input-v1.json')));d.update(updates);inp=P/('validation-'+label+'-input-v1.json');out=P/('validation-'+label+'-output-v1.json');inp.write_text(json.dumps(d)+'\n');r=subprocess.run([str(py),str(P/'checks_v1.py'),mode,str(inp)],capture_output=True,text=True);out.write_text(r.stdout);(P/('validation-'+label+'-stderr-v1.txt')).write_text(r.stderr);j=json.loads(r.stdout);ok=(r.returncode==0)==expect;assert ok,(label,j);rows.append({'label':label,'returncode':r.returncode,'status':j['status'],'expected_accept':expect,'input':str(inp.relative_to(ROOT)),'output':str(out.relative_to(ROOT))})
run('cantor','cantor-weighted',{'p':'4/9','depth':3,'phase_modes':12},True)
run('cantor','cantor-degenerate',{'p':'1'},False)
run('weighted','weighted-short',{'trials':8,'requested_bits':3,'shape':'5/997'},True)
run('weighted','weighted-wrong-prior',{'probability':'1/2'},False)
run('heisenberg','heisenberg-n3',{'degree_parameter':3,'modes':[[1,0],[3,0],[3,6],[6,3]]},True)
run('heisenberg','heisenberg-n1',{'degree_parameter':1},False)
run('thorin','thorin-changed',{'clock':'7/2','c_values':['1/3','3/2'],'subdivisions':512},True)
run('thorin','thorin-undamped',{'c_values':['0']},False)
for label,changes,expected in [('native-partial',{'checker_budget':2},0),('native-bad-shape',{'request':{'schema':'Theory388EulerRequest-v1','a':'0','b':'5/7','n':192,'bits':192,'budget':6000}},1)]:
 d=json.load(open(P/'native-interval-input-v1.json'));d.update(changes);i=P/('validation-'+label+'-input-v1.json');o=P/('validation-'+label+'-output-v1.json');i.write_text(json.dumps(d)+'\n');r=subprocess.run([str(py),str(P/'native_interval_candidate_v1.py'),str(i)],capture_output=True,text=True);o.write_text(r.stdout);(P/('validation-'+label+'-stderr-v1.txt')).write_text(r.stderr);assert(r.returncode!=0)==bool(expected);rows.append({'label':label,'returncode':r.returncode,'output':str(o.relative_to(ROOT))})
(P/'validation-results-v1.json').write_text(json.dumps({'status':'passed','rows':rows,'automatic_promotions':0},indent=2)+'\n');print('passed',len(rows))
