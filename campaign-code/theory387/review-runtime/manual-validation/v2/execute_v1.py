"""Execute literal frozen Theory387 manual commands after root activation.

This is a validation runner, not a publisher. It requires published immutable
snapshots and matching current aliases; all command outputs stay in this folder.
"""
from pathlib import Path
import argparse,hashlib,json,re,shlex,subprocess,time,os
OUT=Path(__file__).resolve().parent;ROOT=next(p for p in OUT.parents if (p/'apoly/checked_source_service_qualified.py').is_file())
def pin(path):
    p=Path(path);p=p if p.is_absolute()else ROOT/p;raw=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
def write(name,value):
    p=OUT/name;assert not p.exists(),p;p.write_text(json.dumps(value,indent=2,sort_keys=True)+'\n')
def commands_from(text):
    commands=[]
    for block in re.findall(r'```(?:bash|sh)\n(.*?)```',text,re.S):
        pending=''
        for raw in block.splitlines():
            line=raw.strip()
            if not line or line.startswith('#'):continue
            if line.endswith('\\'):
                pending+=line[:-1]+' ';continue
            commands.append(pending+line);pending=''
        assert not pending,'Unterminated continued command'
    assert commands and len(commands)==len(set(commands))
    return commands
def main():
    parser=argparse.ArgumentParser();parser.add_argument('--execute',action='store_true');args=parser.parse_args()
    manual=ROOT/'theory387-search-manual-v2.md';config=ROOT/'theory387-search-current-v2.json'
    assert manual.is_file()and config.is_file(),'Root publication has not installed frozen manual/configuration'
    assert (ROOT/'search-manual.md').read_bytes()==manual.read_bytes(),'Root has not activated the published manual'
    assert (ROOT/'search-current.json').read_bytes()==config.read_bytes(),'Root has not activated the published configuration'
    commands=commands_from(manual.read_text())
    registry=json.loads((ROOT/'atlas-deltas/theory387/checked-source-services-v1.json').read_text())
    previous=json.loads((ROOT/'atlas-deltas/theory386/checked-source-services-v1.json').read_text())
    new=registry['services'][len(previous['services']):]
    assert registry['services'][:len(previous['services'])]==previous['services']
    literal_calls=[];views=[]
    for command in commands:
        argv=shlex.split(command)
        assert not any(x in [';','&&','||','|','>','>>','<']for x in argv),'Review shell operators separately'
        if 'apoly/checked_source_service_qualified.py' in argv and 'execute' in argv:
            literal_calls.append(argv[argv.index('execute')+1])
        if 'apoly/policy_bound_search.py'in argv and 'prepare'in argv:
            path=(ROOT/argv[argv.index('--directory')+1]).resolve();assert not path.exists(),'Literal prepare needs a fresh declared view';views.append(str(path))
    assert set(literal_calls)<={r['id']for r in new},'Current literal manual executes new campaign services only; inherited qualification probes are separately recorded'
    assert len(literal_calls)==len(set(literal_calls))
    immutable=[pin(p)for p in ['theory387-search-manual-v2.md','theory387-search-current-v2.json','search-manual.md','search-current.json','atlas-deltas/theory387/checked-source-services-v1.json','campaign-code/theory387/root/checked-service-admission-v2.json']]
    freeze=dict(schema='Theory387LiteralManualFreeze-v1',literal_commands=commands,files=immutable,expected_new_services=len(new),expected_total_services=len(registry['services']),native_views=views,evaluator=pin(Path(__file__)),configuration_route='Published immutable snapshots and actual maintained aliases',automatic_promotions=0)
    if not args.execute:
        print(json.dumps(dict(status='PREPARED-NOT-EXECUTED',**freeze),indent=2));return
    write('frozen-v1.json',freeze);results=[]
    for index,command in enumerate(commands,1):
        print(json.dumps(dict(command=index,total=len(commands),phase='starting',literal=command)),flush=True)
        argv=shlex.split(command);env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1')
        while argv and re.fullmatch(r'[A-Za-z_][A-Za-z_0-9]*=.*',argv[0]):
            key,value=argv.pop(0).split('=',1);env[key]=value
        started=time.monotonic()
        result=subprocess.run(argv,cwd=ROOT,env=env,capture_output=True,text=True,timeout=360)
        op=OUT/f'command-{index:02d}-stdout.json';ep=OUT/f'command-{index:02d}-stderr.txt'
        assert not op.exists()and not ep.exists();op.write_text(result.stdout);ep.write_text(result.stderr)
        row=dict(command=index,literal=command,argv=argv,seconds=time.monotonic()-started,exit_code=result.returncode,stdout=pin(op),stderr=pin(ep));results.append(row)
        write(f'command-{index:02d}-receipt.json',row)
        print(json.dumps(dict(command=index,phase='completed',exit_code=result.returncode,seconds=round(row['seconds'],2))),flush=True)
        if result.returncode:
            write('failure-v1.json',dict(status='FAIL',failed=row,completed=results,automatic_promotions=0));raise SystemExit(result.returncode)
        assert type(json.loads(result.stdout))is dict
    for p in immutable:assert pin(p['path'])==p,p
    write('commands-v1.json',dict(schema='Theory387LiteralManualExecution-v1',status='PASS',commands=len(results),results=results,files=immutable,published_manual_and_config_unchanged=True,aliases_equal_published_snapshots=True,interpretation_review_pending=True,automatic_promotions=0))
    print(json.dumps(dict(status='PASS',commands=len(results))))
if __name__=='__main__':main()
