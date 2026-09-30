"""Actual campaign execution, not a generated assertion of success.

Reuse only the parent's generic subprocess/inventory helpers; no old result is
replayed. A final receipt is written only after all current commands pass and
their frozen inputs remain unchanged.
"""
import json, re, sys
from time import perf_counter
from datetime import datetime, timezone
from theory257_adjudication import ROOT, file_sha, install, json_data
from theory329_validation_run import run_command, passed_command, test_inventory, pins, unchanged, require
from theory331_services import verify, DEPENDENCY_PATH

CONFIG='theory331-current-config.json'
FORMAL='env-lean/EnvLean/Theory331Core.lean'
KERNELS=('scroll_syzygy_left','scroll_syzygy_right','principal_divisor_telescoping',
 'exact_correction_preserves_derivative','nonzero_derivative_blocks_scalar_correction',
 'integral_native_filling','schur_flux_correction')

def read(p): return json.loads((ROOT/p).read_text())

def cli_cases():
 from theory331_probe import MODES
 cases=[('info',['info']),('query',['query','actual residual Chow cylinder continuous section boundary flux','--limit','2']),
  ('grammar',['grammar','--output-sort','NativeCubicResidualChow','--limit','2']),
  ('coordinates',['coordinates','--id','coord-t331-residual-Gram','--limit','2']),
  ('chart',['chart','--request',str(ROOT/'search-examples/t324-chart.json')]),
  ('interfaces',['interfaces','--output-sort','NativeCubicResidualChow','--given',
     str(ROOT/'search-examples/t331-geometry-residual-inputs.json'),'--limit','2'])]
 labels=[family+'-'+mode for family,modes in MODES.items() for mode in modes]
 labels+=['hostile-guard-geometry','hostile-guard-hodge','hostile-guard-completion','zero-checker-budget']
 for label in labels:
  args=['native','--request',str(ROOT/f'search-examples/t331-{label}-request.json'),
   '--given',str(ROOT/f'search-examples/t331-{label}-inputs.json'),'--execute',
   '--goal',str(ROOT/f'search-examples/t331-{label}-goal.json'),
   '--reviewer','Theory331 main','--evidence','reviewed literal receiver; residual and theorem-defined authority retained',
   '--checker-budget','0' if label=='zero-checker-budget' else '1']
  cases.append(('native-'+label,args))
 return cases

def validate_cli_response(name,r,config):
 require(r['schema']=='AtlasSearchOperatorResult-v1','CLI schema')
 require(r['backend']==config['backend'] and r['data']==config['data'],'CLI current routing')
 require(r['configuration']=={'path':str(ROOT/CONFIG),'sha256':file_sha(ROOT/CONFIG)},'CLI frozen config')
 require(r['automatic_promotions']==0 and r['atlas_mutated'] is False,'CLI authority')
 v=r['result']
 if name.startswith('native-'):
  label=name[len('native-'):]
  events=read('theory331-native-probes-v2.json')
  expected=next(e['probe'] for e in events['events']+events['hostile_events']
    if e['example_prefix']=='search-examples/t331-'+label)
  require(v['mode']=='explicit-native-execution','CLI explicit execution')
  require(v['result']['status']==expected['status'],'CLI rejection/constructor status')
  if expected['status']=='constructed':
   require(v['result']['result']==expected['result'],'CLI inner receiver analysis changed')
   require(v['result']['checker_calls']==1,'CLI budget')
 elif name=='query':
  require(v['global_coverage']['pins']['atlas_manifest_sha256']==file_sha(ROOT/config['data']['atlas']),'query atlas')
 elif name=='grammar':
  require(any(x['declaration']['output_sort']=='NativeCubicResidualChow' for x in v['matches']),'grammar match')
  require(all(x['execution_binding_admitted_by_this_command'] is False for x in v['matches']),'grammar authority')
 elif name=='coordinates':
  require(any(x['declaration']['id']=='coord-t331-residual-Gram' for x in v['matches']),'coordinate match')
 elif name=='chart':
  require(v['driver']=='common-atlas-search/v3' and v['atlas_root']==file_sha(ROOT/config['data']['atlas']),'chart routing')
 elif name=='interfaces':
  require('cubic-residual-Chow-producer' in v['matched_interfaces'] and v['checker_calls']==0,'interface visibility')
 elif name=='info':
  require(v['backend_declared_current']==config['data'] and v['default_execution'] is False,'info boundary')

def independent_cas():
 import sympy as s
 x=s.symbols('x0:6');loc=dict(zip(map(str,x),x))
 f=s.sympify(read('theory329-scroll-receiver.json')['integral_cubic'].replace('^','**'),locals=loc)
 q=s.sympify(read('theory331-geometry-cas.json')['Q'].replace('^','**'),locals=loc)
 q1=x[0]*x[2]-x[1]**2;q2=x[0]*x[4]-x[1]*x[3];q3=x[1]*x[4]-x[2]*x[3]
 require(s.expand(f-f.subs(x[5],0)-x[5]*q)==0,'independent cubic factorization')
 require(s.expand(x[0]*q3-x[1]*q2+x[3]*q1)==0,'independent left syzygy')
 require(s.expand(x[1]*q3-x[2]*q2+x[4]*q1)==0,'independent right syzygy')
 require(s.groebner([q1,q2,q3],*x).reduce(f.subs(x[5],0))[1]==0,'independent cone membership')
 challenge=run_command('independent-scheme-and-Laurent-challenge',[sys.executable,str(ROOT/'apoly/theory331_geometry_challenge.py')])
 passed_command(challenge);actual=json.loads(challenge['stdout'])
 require(actual==read('theory331-geometry-work2-review.json'),'independent challenge differs')
 return {'sympy_version':s.__version__,'reparsed_polynomial_identities':4,
   'independent_scheme_challenge':challenge,'exact_scheme_identities':4,
   'scope':'reparsed native ideal/quotient guards and actual six divisor cuts; analytic/countable proofs remain written'}

def execute():
 target='theory331-validation-runs.json'
 require(not (ROOT/target).exists(),'final run receipt already frozen')
 verify(); config=read(CONFIG)
 from theory331_live_search_current import CURRENT
 require(config['data']==CURRENT and config['backend']=='theory331_live_search_current','current backend')
 require((ROOT/CONFIG).read_bytes()==(ROOT/'search-current.json').read_bytes(),'config snapshot')
 require((ROOT/'theory331-search-manual-snapshot.md').read_bytes()==(ROOT/'search-manual.md').read_bytes(),'manual snapshot')
 paths=sorted(str(p.relative_to(ROOT)) for p in (ROOT/'tests').glob('test_theory331_*.py'))
 paths+=['tests/test_search_manual.py']
 sourcepaths=paths+[FORMAL,CONFIG,'search-current.json','search-manual.md',
  'theory331-search-manual-snapshot.md','apoly/theory331_validation_run.py',
  'apoly/theory329_validation_run.py','theory331-publication-v1.json',
  'theory331-publication-spec-v2.json','theory331-native-probes-v2.json',DEPENDENCY_PATH,
  'lean-env.sh','env-lean/lean-toolchain','env-lean/lakefile.toml','env-lean/lake-manifest.json']
 sourcepaths+=list(config['data'].values())+[r['path'] for r in read(DEPENDENCY_PATH)['pins']]
 sourcepaths+=[str(p.relative_to(ROOT)) for p in (ROOT/'search-examples').glob('t331-*.json')]
 before=pins(sourcepaths);start=perf_counter(); timestamp=datetime.now(timezone.utc).isoformat()
 inventory,inventory_run=test_inventory(paths);runs=[]
 for row in inventory['inventory']:
  p=ROOT/row['path'];run=run_command(row['path'],[sys.executable,'-m','unittest','discover',
    '-s',str(p.parent),'-p',p.name,'-t',str(p.parent),'-v'])
  passed_command(run);out=run['output'];n=re.search(r'Ran (\d+) tests?\b',out)
  require(n is not None and int(n[1])==len(row['ids']) and out.rstrip().endswith('OK'),'test inventory or outcome')
  observed=sorted(re.findall(r'^\S+ \(([^()\n]+)\)',out,re.MULTILINE))
  require(observed==row['ids'],'executed unittest IDs changed')
  run.update(observed_tests=int(n[1]),expected_test_ids=row['ids']);runs.append(run)
 formal_source=(ROOT/FORMAL).read_text()
 require(tuple(re.findall(r'^theorem\s+(\w+)',formal_source,re.MULTILINE))==KERNELS,'formal inventory')
 require(not re.search(r'\bsorry\b|Prop\s*:=\s*True',formal_source),'formal shadow/sorry')
 lean=run_command('seven-selective-Lean-kernels',[str(ROOT/'lean-env.sh'),'lake','env','lean','EnvLean/Theory331Core.lean'])
 passed_command(lean);require('sorryAx' not in lean['output'],'Lean sorry')
 reports=re.findall(r"(?:'|\b)Theory331\.(\w+)(?:'|\b) (?:depends on axioms:|does not depend on any axioms)",lean['output'])
 require(tuple(reports)==KERNELS,'Lean actual axiom report inventory')
 cli=[]
 for name,args in cli_cases():
  run=run_command(name,[sys.executable,str(ROOT/'apoly/theory331_search.py'),'--config',str(ROOT/CONFIG)]+args)
  passed_command(run);response=json.loads(run['stdout']);validate_cli_response(name,response,config)
  run['response']=response;cli.append(run)
 from theory323_cache import ManagedAtlasCache
 cache=ManagedAtlasCache()
 with cache._locked():entries,size=cache._inventory()
 cache_record={'root':str(cache.root),'logical_bytes':size,'snapshot_count':len(entries),
  'max_bytes':cache.max_bytes,'max_snapshots':cache.max_snapshots,
  'under_tmp':str(cache.root).startswith('/tmp/'),'snapshots':[p.name for p in entries]}
 require(not cache_record['under_tmp'] and size<=cache.max_bytes and len(entries)<=cache.max_snapshots,'cache cap')
 cas=independent_cas();verify();unchanged(before)
 result={'schema':'Theory331ValidationRuns-v1','mode':'--run-final','status':'passed','frozen_final_receipt':True,
  'baseline_commit':read('theory331-baseline.json')['commit'],'started_at_utc':timestamp,'wall_seconds':perf_counter()-start,
  'tests':{'discovery_run':inventory_run,'runtime':{k:inventory[k] for k in ('python','executable','sage_version')},
    'runs':runs,'campaign_tests':sum(r['observed_tests'] for r in runs[:-1]),
    'manual_fixture_tests':runs[-1]['observed_tests']},
  'actual_total_test_count':sum(r['observed_tests'] for r in runs),
  'formal':{'kernel_count':len(KERNELS),'kernel_names':KERNELS,'runs':[lean],
    'scope':'reusable algebraic kernels only; analytic/geometric/derived claims not kernel-checked'},
  'cli':{'public_recipe_count':6,'native_constructor_count':14,'hostile_cases':4,'runs':cli},
  'cache':cache_record,'independent_CAS':cas,'source_pins':before,'automatic_promotions':0}
 install('theory331-cache-final.json',json_data(cache_record));install(target,json_data(result))
 print('PASS final executed validation',result['actual_total_test_count'],'tests',len(cli),'CLI recipes')
 return result

if __name__=='__main__':execute()

