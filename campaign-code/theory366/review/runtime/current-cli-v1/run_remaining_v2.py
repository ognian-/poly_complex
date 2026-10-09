"""Execute the exact11 current documented CLI recipes; retain every raw result."""
import contextlib
import gc
import gzip
from hashlib import sha256
import io
import json
from pathlib import Path
import shlex
import sys
from time import perf_counter

ROOT=Path(__file__).resolve().parents[5]
HERE=Path(__file__).resolve().parent
OUT=HERE/'resume-v2'
sys.dont_write_bytecode=True
sys.path.insert(0,str(ROOT/'apoly'))
CONFIG='theory366-search-current-v1.json'
MANUAL='theory366-search-manual-v1.md'


def pin(path):
    raw=(ROOT/path).read_bytes()
    return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
def write(path,value):
    with path.open('x')as h:json.dump(value,h,sort_keys=True,indent=2);h.write('\n')
def check(name,condition):
    if not condition:raise AssertionError(name)


def main():
    OUT.mkdir(exist_ok=True)
    check('actual current configuration',(ROOT/'search-current.json').read_bytes()==(ROOT/CONFIG).read_bytes())
    check('actual current manual',(ROOT/'search-manual.md').read_bytes()==(ROOT/MANUAL).read_bytes())
    manual=(ROOT/MANUAL).read_text()
    block=manual.split('```bash\n',1)[1].split('\n```',1)[0]
    recipes=[]
    for line in block.splitlines():
        parsed=shlex.split(line)
        check('literal maintained wrapper and CLI',parsed[:2]==['./campaign-code/theory361/run-python.sh','apoly/theory366_search.py'])
        recipes.append(parsed[2:])
    check('all11 actual documented recipes',len(recipes)==11)
    plan=dict(schema='Theory366IndependentCurrentCLIPlan-v1',configuration=pin(CONFIG),manual=pin(MANUAL),
        entrypoint=pin('apoly/theory366_search.py'),backend=pin('apoly/theory366_live_search_current.py'),
        dependencies=pin('theory366-search-revision-dependencies.json'),arguments=recipes,
        direct_main=True,dispatch_substituted=False,automatic_promotions=0)
    plan['previous_freeze'] = pin(str((HERE/'freeze.json').relative_to(ROOT)))
    plan['preserved_failed_recipe'] = pin(str((HERE/'1.json.gz').relative_to(ROOT)))
    write(OUT/'freeze.json',plan)
    from theory366_search import main as actual_main
    rows=[json.loads((HERE/'0.receipt.json').read_text())]
    for i,args in enumerate(recipes):
        if i == 0: continue
        stdout,stderr=io.StringIO(),io.StringIO();started=perf_counter();error=None
        try:
            with contextlib.redirect_stdout(stdout),contextlib.redirect_stderr(stderr):code=actual_main(args)
        except BaseException as exc:
            code=None;error=dict(type=type(exc).__name__,message=str(exc))
        raw=dict(arguments=args,exit_code=code,exception=error,stdout=stdout.getvalue(),stderr=stderr.getvalue(),
            elapsed_seconds=perf_counter()-started,actual_cli_main=True,substituted_dispatch=False,
            configuration=plan['configuration'],automatic_promotions=0)
        path=OUT/(str(i)+'.json.gz')
        with path.open('xb')as h:h.write(gzip.compress((json.dumps(raw,sort_keys=True,indent=2)+'\n').encode(),mtime=0))
        check('actual CLI recipe success '+str(i),code==0 and error is None)
        value=json.loads(raw['stdout']);check('strict zero promotions '+str(i),type(value['automatic_promotions'])is int and value['automatic_promotions']==0)
        result=value['result'];command=args[0]
        if command!='mechanisms':check('actual configured366 backend '+str(i),value['backend']=='theory366_live_search_current')
        if command=='info':
            check('actual366 configured data',result['data']==json.loads((ROOT/CONFIG).read_text())['data']==result['backend_declared_current'])
        if command=='query':
            check('actual current source identities',result['current_root_adjudication']=='theory366-commitment-adjudication-v1.json'
                and result['current_source_context_manifest']=='theory366-source-context-manifest-v2.json')
            check('actual nonexecuting27 mechanism branch',result['reviewed_receiver_mechanisms']['indexed_records']==27
                and result['reviewed_receiver_mechanisms']['native_checker_calls']==0
                and result['reviewed_receiver_mechanisms']['recipes_execute_during_retrieval']is False)
            check('actual13 external cards',result['reviewed_external_source_candidates']['indexed_records']==13)
            check('retained federation',result['literature_candidates']['native_checker_calls']==0)
            check('unchanged native authority',result['continuation_authority_boundary']['new_native_rules']==0
                and result['continuation_authority_boundary']['native_rules']==423
                and result['continuation_authority_boundary']['native_interfaces']==435)
        elif command=='coordinates':check('literal new coordinate found',len(result['matches'])==1)
        elif command=='grammar':check('literal inherited arithmetic grammar found',bool(result['matches']))
        elif command=='interfaces':check('literal inherited sampling interface found',bool(result))
        elif command=='native':
            execution=result['result'];check('exact constructed result with one checker',execution['status']=='constructed'and execution['checker_calls']==1)
            arithmetic=execution['result']['analysis']['result']
            given=args[args.index('--given')+1]
            expected=json.loads((ROOT/given).read_text())[0]['value']['expected_goal']
            check('independently supplied full finite arithmetic result',arithmetic['arithmetic']==expected)
            check('no analytic/original-poly promotion',arithmetic['analytic_proofs_executed']is False and arithmetic['original_poly_cast']is False)
        rows.append(dict(recipe=i,arguments=args,raw=pin(str(path.relative_to(ROOT))),status='PASS',elapsed_seconds=raw['elapsed_seconds']))
        write(OUT/(str(i)+'.receipt.json'),rows[-1])
        print('PASS documented current CLI recipe',i,command,flush=True)
        del raw,value,result;gc.collect()
    receipt=dict(schema='Theory366IndependentActualDocumentedCLI-v2',status='PASS',rows=rows,
        actual_documented_recipes=11,actual_recipe_calls=10,retained_prior_successful_recipe_calls=1,preserved_prior_rejection=True,configuration=plan['configuration'],manual=plan['manual'],
        entrypoint=plan['entrypoint'],freeze=pin(str((OUT/'freeze.json').relative_to(ROOT))),
        exact_native_port_receipts=3,actual_current_backend=True,dispatch_substituted=False,
        automatic_promotions=0,global_mutations=0,bytecode_writes=False,
        limits=['Necessary integration checks against changed current backend/data; no mathematical proof replay.',
            'All native positives use the unchanged independent literal input goals and explicitly require constructed.'])
    write(OUT/'receipt.json',receipt)
    print('PASS all11 current documented CLI recipes',flush=True)


if __name__=='__main__':main()
