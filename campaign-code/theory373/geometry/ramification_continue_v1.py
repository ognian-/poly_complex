"""Fresh continuation of every inherited terminal and nonmonomial routes."""
import pathlib,json,itertools,gzip,hashlib,datetime
from sage.all import ZZ,QQ,matrix
P=pathlib.Path(__file__).parent
old=pathlib.Path('campaign-code/theory372/geometry/ramification_continue_v1.py');ns={'__file__':str(old)};s=old.read_text();exec(s[:s.index('pure=json.loads')],ns);evaluate=ns['evaluate'];solve=ns['solve'];seeds=ns['seeds']
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
x=json.loads(gzip.decompress(pathlib.Path('campaign-code/theory372/geometry/continued-general-Eisenstein-trees-v1.json.gz').read_bytes()));tasks=[]
for ri,r in enumerate(x['probe_rows']):
 if not r['all_branches_dead']:tasks.append(dict(seed_id=r['seed_id'],p=r['p'],e=r['e'],u=r['u'],v=r['v'],start=r['final_exponent'],states=r['levels'][-1]['all_compatible_series'],cap=r['final_exponent']+4,kind='every-inherited-terminal',input_row=ri))
for e in [3,4]:
 for u in [1,3]:
  for v in [1,-1]:tasks.append(dict(seed_id='seed2',p=2,e=e,u=u,v=v,start=1,states=[[[[v]for v in row]for row in seeds[2]['reduction_RREF']]],cap=16 if e==3 else 18,kind='new-nonmonomial-Eisenstein',input_row=None))
rows=[]
for task in tasks:
 seed=seeds[int(task['seed_id'][4:])];p,e,u,v=task['p'],task['e'],task['u'],task['v'];N=task['cap'];states=[[[a[:]+[0]*(N-len(a))for a in r]for r in S]for S in task['states']];levels=[];budget=False
 for k in range(task['start'],N):
  new=[];fails=[]
  for R in states:
   cs=evaluate(R,p,e,u,v,k+1);assert all(not any(r[:k])for r in cs);ds,rank,rr=solve(seed['firstorder_jacobian'],[-r[k]for r in cs],p)
   if not ds:fails.append(dict(parent_series=R,obstruction_digit=[r[k]for r in cs],augmented_RREF=rr))
   for delta in ds:
    T=[[a[:]for a in r]for r in R]
    for(i,j),z in zip(seed['all_nine_positions'],delta):T[i][j][k]=z
    assert all(not any(r)for r in evaluate(T,p,e,u,v,k+1));new.append(T)
  levels.append(dict(exponent=k+1,input_states=len(states),compatible_states=len(new),killed_states=len(fails),all_compatible_series=new,all_obstruction_witnesses=fails));states=new
  if not states:break
  if len(states)>4096:budget=True;break
 result={k:v for k,v in task.items()if k!='states'}|dict(input_terminal_count=len(task['states']),ring=f'Z_{p}[pi]/(pi^{e}-{p}*({u}+{v}*pi))',depth_cap=N,state_cap=4096,all_nine_positions=seed['all_nine_positions'],levels=levels,all_branches_dead=not states,budget_stopped=budget,final_exponent=levels[-1]['exponent']);rows.append(result);print(task['kind'],p,e,u,v,[(l['exponent'],l['compatible_states'])for l in levels],flush=True)
raw=json.dumps(dict(schema='Theory373FullRamificationContinuation-v1',before_constructor=pin(P/'before-constructor-seal-v1.json'),necessary_terminal_input=pin('campaign-code/theory372/geometry/continued-general-Eisenstein-trees-v1.json.gz'),probe_rows=rows,independent_power_basis_checks=ns['power_checks'],no_infinite_or_characteristic_zero_cycle_claim=True,automatic_promotions=0),ensure_ascii=False,separators=(',',':')).encode();p=P/'full-continued-ramification-v1.json.gz';p.write_bytes(gzip.compress(raw,mtime=0))
summary=dict(schema='Theory373RamificationSummary-v1',status='PASS-BOUNDED',full=pin(p),new_terminal_input_counts=[t['states'].__len__()for t in tasks if t['kind']=='every-inherited-terminal'],rows=[{k:v for k,v in r.items()if k!='levels'}|dict(level_counts=[[l['exponent'],l['compatible_states']]for l in r['levels']])for r in rows],independent_power_basis_checks=ns['power_checks'],all_original_general_Eisenstein_and_residue_routes_retained=True,automatic_promotions=0);(P/'ramification-summary-v1.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n');print('DONE',flush=True)
