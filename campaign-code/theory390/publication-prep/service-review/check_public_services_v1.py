"""Independent final public service transport; root admission must already exist.

The default is a read-only plan. --execute runs each new positive and hostile
fixture through the actual qualified CLI and freezes evidence only beside this
helper. It neither changes configuration/admission nor replaces manual review.
"""
from pathlib import Path
from hashlib import sha256
import argparse,json,os,subprocess,sys
from concurrent.futures import ThreadPoolExecutor

ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
import checked_source_service as core
import checked_source_service_qualified as public

def require(ok,why):
    if not ok:raise ValueError(why)

def pin(path):
    path=Path(path);path=path if path.is_absolute() else ROOT/path
    require(path.resolve().is_relative_to(ROOT),'Contained repository evidence required')
    raw=path.read_bytes();return dict(path=str(path.relative_to(ROOT)),bytes=len(raw),sha256=sha256(raw).hexdigest())

def save(name,raw):
    path=OUT/name
    require(path.resolve().is_relative_to(OUT),'Only service-review evidence writes permitted')
    require(not path.exists() or path.read_bytes()==raw,'Immutable public evidence differs: '+name)
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_bytes(raw)
    return pin(path)

def plan(config):
    config=(ROOT/config).resolve()
    require(config.is_relative_to(ROOT) and not config.is_symlink(),'Contained immutable configuration required')
    cfg=json.loads(config.read_bytes())
    require(cfg['schema']=='Theory390CurrentSearch-v1' and cfg['immutable_configuration']==str(config.relative_to(ROOT)),'Final immutable Theory390 configuration required')
    require((ROOT/'search-current.json').read_bytes()==config.read_bytes(),'Final current alias is not activated')
    require((ROOT/'search-manual.md').read_bytes()==(ROOT/cfg['immutable_manual']).read_bytes(),'Final manual alias is not activated')
    rows,configuration,spec,quals=public.load(str(config))
    baseline=json.loads((ROOT/'theory390-baseline.json').read_bytes())
    old=json.loads(core.read_pin(baseline['checked_services']))['services']
    contract=json.loads((ROOT/'campaign-code/theory390/root/publication-contract-v1.json').read_bytes())
    require(contract['root_adjudicated'] is True and type(contract['automatic_promotions']) is int and contract['automatic_promotions']==0,'Root publication contract required')
    require(rows[:len(old)]==old and len(rows)==len(old)+contract['new_checked_services'],'Exact inherited and current service counts differ')
    new=rows[len(old):]
    for row in new:
        for key in ('positive_example','hostile_example'):
            value=public.strict_input(core.read_pin(row[key]));require(value['schema']==row['input_schema'],'Fixture does not match contract')
        if row['environment']=='sage':
            require(pin('campaign-code/theory358/run-python.sh') in row['dependencies'],'Transitive Sage launcher358 is not pinned')
    return cfg,rows,new,(rows,configuration,spec,quals)

def run_case(task):
    config,row,kind=task
    command=[sys.executable,'apoly/checked_source_service_qualified.py','--config',config,'execute',row['id'],'--input',row[kind+'_example']['path']]
    env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')
    result=subprocess.run(command,cwd=ROOT,capture_output=True,env=env,timeout=row['timeout_seconds']+60)
    expected=0 if kind=='positive' else 2
    require(result.returncode==expected,'Unexpected public CLI exit: '+row['id']+'/'+kind)
    value=json.loads(result.stdout)
    require(value['schema']=='CheckedSourceServiceInvocation-v2' and value['service']==row['id'],'Public qualified result identity differs')
    require(value['status']==('checked' if kind=='positive' else 'guard-rejected'),'Public result class differs')
    require(value['automatic_promotions']==0 and value['atlas_mutated'] is False and value['native_source_port'] is False,'Public authority boundary differs')
    require(value['configuration']['sha256']==pin(config)['sha256'],'Actual invocation used another configuration')
    if kind=='positive':require(value['output']['schema']==row['output_schema'],'Positive schema differs')
    name='public-v1/'+row['id']+'-'+kind
    output=save(name+'-output.json',result.stdout)
    stderr=save(name+'-stderr.txt',result.stderr)
    return dict(service_id=row['id'],case_class=kind,command=command,input=row[kind+'_example'],output=output,stderr=stderr,returncode=result.returncode,expected_returncode=expected,passed=True)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config',default='theory390-search-current-v1.json')
    parser.add_argument('--execute',action='store_true')
    args=parser.parse_args()
    cfg,rows,new,before=plan(args.config)
    report=dict(schema='Theory390IndependentFinalPublicServiceReview-v1',status='PLAN-ONLY',current_configuration=pin(args.config),current_manual=pin(cfg['immutable_manual']),registry=cfg['checked_source_services']['manifest'],admission=cfg['checked_source_services']['admission'],implementation=pin(Path(__file__)),checked_services_discovered=len(rows),new_services=len(new),automatic_promotions=0,root_adjudicated=False,alias_equality_checked=True,scope='Actual final qualified service transport only; complete literal manual and inherited native route review must be supplied separately.')
    if args.execute:
        with ThreadPoolExecutor(max_workers=2) as pool:
            calls=list(pool.map(run_case,[(args.config,row,kind) for row in new for kind in ('positive','hostile')]))
        require(public.load(str(ROOT/args.config))==before,'Published service policy changed during final transport')
        require((ROOT/'search-current.json').read_bytes()==(ROOT/args.config).read_bytes() and (ROOT/'search-manual.md').read_bytes()==(ROOT/cfg['immutable_manual']).read_bytes(),'Alias changed during final transport')
        report.update(status='PASS',checked_invocations=calls,actual_invocations=len(calls))
        report['receipt']=save('final-public-services-v1.json',(json.dumps(report,indent=2,sort_keys=True)+'\n').encode())
    else:
        report['planned_invocations']=[dict(service_id=row['id'],cases=['positive','hostile']) for row in new]
    print(json.dumps(report,indent=2,sort_keys=True))

if __name__=='__main__':main()
