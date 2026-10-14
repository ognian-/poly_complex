from pathlib import Path
import json,importlib.util,copy,subprocess,hashlib
D=Path(__file__).parent;SRC=Path('campaign-code/theory405/integral-history')
spec=importlib.util.spec_from_file_location('reviewed',D/'binary_filter_machine_v2.py');M=importlib.util.module_from_spec(spec);spec.loader.exec_module(M)
old=json.load(open(SRC/'binary-filter-machine-v1.json'));rows=[]
for case in old['cases']:
 z=case['input'];r=M.execute(z);before=case['result']
 assert r['integer_counts']==before['integer_counts'] and r['next_counts']==before['next_counts'] and r['next_coarse_law']==before['next_coarse_law']
 assert r['execution']['steps']==before['execution']['steps']+2
 init=r['execution']['source_initialization'];assert init['head']==0 and init['all_negative_cells_blank']
 first,second=init['startup_transitions'];assert(first['head'],first['move'],second['head'],second['move'])==(0,-1,-1,1)
 assert second['read']=='0' and int(second['write'])==int(init['alphabet_cardinality'])-1
 assert first['write']==first['read']==init['input_symbols'][0]
 assert r['execution']['host_reporting']['rational_normalization'] and not r['execution']['host_reporting']['rational_gcd_on_tape']
 rows.append({'case':case['kind'],'input':z,'result':r,'old_trace_steps':before['execution']['steps'],'literal_source_startup_verified':True})
# A fourth changed case tests a different partition and maximal admitted counts.
z={'schema':'Theory405BinaryFilterMachineRequest-v1','partition':[list(range(81))],'counts':[1000000-i for i in range(81)],'history':[0,0]};r=M.execute(z);assert r['history_probability']=='1' and r['next_coarse_law']==['1'];rows.append({'case':'changed_one_block_max_counts','input':z,'result':r})
hostiles=[]
for label,change in [('Boolean count',{'counts':[True]+[1]*80}),('duplicate partition',{'partition':[[0]*81]}),('zero initial mass',{'counts':[0]*81}),('too long history',{'history':[0]*9}),('count above public limit',{'counts':[1000001]+[1]*80}),('negative tape schema injection',{'negative_tape':{-1:'L'}})]:
 bad=dict(z,**change)
 try:M.execute(bad)
 except ValueError as e:hostiles.append({'case':label,'status':'GUARD_REJECTED','reason':str(e)})
 else:raise AssertionError(label)
blank=tuple('_'for _ in range(3));left=tuple('L'for _ in range(3))
try:M.source_startup_step('startup-mark',left,blank,left,2)
except ValueError as e:hostiles.append({'case':'preinstalled negative sentinel hostile','status':'GUARD_REJECTED','reason':str(e)})
else:raise AssertionError('nonblank negative initialization accepted')
# Test actual public CLI, including exact duplicate-key rejection.
positive=D/'binary-filter-reviewed-positive-input-v2.json';positive.write_text(json.dumps(rows[0]['input'])+'\n');duplicate=D/'binary-filter-reviewed-duplicate-input-v2.json';duplicate.write_text('{"schema":"Theory405BinaryFilterMachineRequest-v1","schema":"Theory405BinaryFilterMachineRequest-v1"}\n')
cli=[]
for path,code in[(positive,0),(duplicate,2)]:
 p=subprocess.run(['python3','-B',str(D/'binary_filter_machine_v2.py'),'--input',str(path)],capture_output=True,text=True);assert p.returncode==code;data=json.loads(p.stdout);cli.append({'input':str(path),'exit_code':p.returncode,'response':data})
out={'schema':'Theory405ReviewedLiteralSourceMachine-v2','status':'PASS','cases':rows,'hostiles':hostiles,'public_cli':cli,'corrections':['Version1 preinstalled a negative sentinel, which was not the literal source initialConfiguration. Version2 starts all negative cells blank and performs exactly two finite startup transitions.','Integer count/filter/next coarse count DAG is on tape; reference validation and rational normalization are host-side, explicitly reported.','Public counts are bounded by 10^6 and histories by 8. The fixed-matrix carry proof concerns bit-length scans, not unrestricted public execution.'],'automatic_promotions':0}
(D/'machine-review-receipts-v2.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',[(x['case'],x['result']['execution']['steps'])for x in rows],len(hostiles),'hostiles',len(cli),'CLI cases')
