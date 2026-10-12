"""Changed receivers and repaired-DAG regression, not unchanged trust replay."""
from pathlib import Path
import json,subprocess,copy,hashlib
from fractions import Fraction as Q
P=Path(__file__).resolve().parent;ROOT=P.parents[2];A=P.parent/'analytic'
names=dict(gamma='rational_gamma',angular='angular_expectation',dirac='dirac_clifford',cir='cir_independent',contact='contact_heat',thorin='thorin_noninteger',stein='stein_adaptive',history='history_noise',sector='original_sector',entropy='diffuse_entropy',refinement='thorin_refinement',graph='graph_corner',normalization='normalization_dag')
changes=dict(gamma=dict(shapes=['5/32','33/16']),angular=dict(q='248/50',subdivisions=10),dirac=dict(mesh=18,heat_time='1/324',amplification=3),cir=dict(A='3/7',b='5/4',epsilon='1/4',x='1',R='8',duration='2/3',clock='5/6'),contact=dict(h='3/2'),thorin=dict(u='13/4',x='3/4',subdivisions=12,convolution_cells=12),history=dict(shape='3/2',rate='5/4',step_time='2/3',laplace='2/5',initial_y='3/2',common_event_eta='6/25'),sector=dict(time_real='1/3',time_imag='-1/7',doeblin_eta='1/8',doeblin_time='3/2'),entropy=dict(cutoff=12,amplitude='1/400'),refinement=dict(level=4,smax='5/2'),graph=dict(q='7',amplitude='1/400',series_terms=176),normalization=dict(a='19/8',b='5/16',n=512,relative_tolerance='1/20',operation_budget=20000))
def dump(n,x):(P/n).write_text(json.dumps(x,separators=(',',':'))+'\n')
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
rows=[]
def execute(name,tag,d,expected_code=0):
 script=P/'normalization_dag_v2.py' if name=='normalization' else A/(names[name]+'_v1.py')
 ip=P/f'{name}-{tag}-input-v1.json';op=P/f'{name}-{tag}-output-v1.json';err=P/f'{name}-{tag}-stderr-v1.txt';dump(ip.name,d)
 if name!='normalization' and op.exists():
  o=json.loads(op.read_text());code=2 if o.get('status')=='guard-rejected' else 0
  assert code==expected_code
  rows.append(dict(family=name,tag=tag,input=pin(ip),output=pin(op),implementation=pin(script),exit_code=code,status=o['status'],reason='retained previously completed fresh reviewer execution; not replayed'))
  print(name,tag,o['status'],'retained',flush=True);return o
 r=subprocess.run(['campaign-code/theory361/run-python.sh',str(script.relative_to(ROOT)),'--input',str(ip.relative_to(ROOT))],cwd=ROOT,text=True,capture_output=True,timeout=240)
 op.write_text(r.stdout);err.write_text(r.stderr);assert r.returncode==expected_code,(name,tag,r.returncode,r.stderr,r.stdout[:1000]);o=json.loads(r.stdout)
 if expected_code:assert o['status']=='guard-rejected'
 if name=='normalization' and not expected_code:
  trace=o['node_trace'];assert len(trace)==o['arithmetic_nodes']<=d['operation_budget'];assert trace[-1][0]=='div' and trace[-1][1]==o['Dirichlet_normalization'];assert o['final_reciprocal_counted_and_grid_rounded'];assert o['node_trace_sha256']==hashlib.sha256(json.dumps(trace,separators=(',',':')).encode()).hexdigest()
  for _,enc in trace:
   assert all((Q(z)*2**d['bits']).denominator==1 for z in enc)
 rows.append(dict(family=name,tag=tag,input=pin(ip),output=pin(op),implementation=pin(script),exit_code=r.returncode,status=o['status'],reason='fresh changed operand or explicit repair/guard audit'))
 print(name,tag,o['status'],flush=True);return o
for name in names:
 d=json.loads((A/f'{name}-positive-input-v1.json').read_text());d.update(changes.get(name,{}))
 if name=='stein':d['source']['requested_tail']='1/128';d['source']['max_features']=9
 if name=='history':d['history']['steps']=19;d['history']['event']=[[0,1],[2,0]]
 execute(name,'fresh',d)
 h=copy.deepcopy(d);h['unknown_current_receiver']=True;execute(name,'extra-field',h,2)
 if name=='normalization':
  tie=copy.deepcopy(d);tie.update(a='3/32',b='3/32',n=256,relative_tolerance='1/100');execute(name,'tie',tie)
  h=copy.deepcopy(d);h['operation_budget']=30*h['n']+99;execute(name,'budget',h,2)
  h=copy.deepcopy(d);h['a']=True;execute(name,'bool',h,2)
  # These two old receivers are replayed only because their implementation changed.
  for t in ['positive','changed']:
   old=json.loads((A/f'{name}-{t}-input-v1.json').read_text());new=execute(name,'repair-'+t,old);oldout=json.loads((A/f'{name}-{t}-output-v1.json').read_text());assert new['arithmetic_nodes']==oldout['arithmetic_nodes']+1
   assert new['Gamma']==oldout['Gamma'] and new['Beta']==oldout['Beta']
dump('service-checks-v1.json',dict(schema='Theory386AnalyticIndependentServiceChecks-v1',checks=rows,public_dispatcher_not_tested=True,unchanged_replay_for_trust=False,normalization_repair_validated=True,automatic_promotions=0))
