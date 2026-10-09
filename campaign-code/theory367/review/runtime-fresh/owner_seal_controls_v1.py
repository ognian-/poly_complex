"""Focused owning-backend memory probes; run only after root readiness."""
import argparse
from copy import deepcopy
from hashlib import sha256
import importlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
CASES = ('family-query-code','family-fullpool-code','family-verifier-code',
         'family-policy','family-helper-replacement','family-index-code',
         'outer-query-code','inherited-query-code')


def child(case,config):
    sys.path.insert(0,str(ROOT/'apoly'))
    backend=importlib.import_module('theory367_live_search_current')
    source_module=importlib.import_module('theory367_source')
    engine=backend.AtlasObjectBoundSearch(use_catalogue=False,
        config=json.loads((ROOT/config).read_text())['data'])
    try:
        source=engine.source
        family=source.family_portfolio
        assert len(engine.native._rules)==427 and len(engine.native._interfaces)==439
        # Exactly one current source call confirms the raw result remains intact.
        if case=='family-query-code':
            value=source.query('Milnor marked cycles field residue flags',limit=4)
            assert value['raw_source_result'] is not value
            assert value['reviewed_metadata_families']['native_checker_calls']==0
            assert value['reviewed_metadata_families']['automatic_promotions']==0
            assert value['reviewed_literal_finite_ports']['contract']=='theory367-operational-contract-v2.json'
            assert value['raw_source_result']['automatic_promotions']==0 if 'automatic_promotions' in value['raw_source_result'] else True
        if case=='family-policy':
            old=deepcopy(source_module.POLICY)
            source_module.POLICY['automatic_promotions']=1
            def restore():
                source_module.POLICY.clear();source_module.POLICY.update(old)
        elif case=='family-helper-replacement':
            old=source_module.tokens
            source_module.tokens=lambda *args,**kwargs:{'forged'}
            def restore():source_module.tokens=old
        else:
            if case=='family-query-code':fn=family.query.__func__
            elif case=='family-fullpool-code':fn=family.full_pool.__func__
            elif case=='family-verifier-code':fn=family.verify.__func__
            elif case=='family-index-code':fn=family.index.search.__func__
            elif case=='outer-query-code':fn=source.query.__func__
            elif case=='inherited-query-code':fn=source.parent.query.__func__
            else:raise AssertionError(case)
            old=fn.__code__
            def forged(self,*args,**kwargs):return {'automatic_promotions':1}
            assert old.co_freevars==forged.__code__.co_freevars==()
            fn.__code__=forged.__code__
            def restore():fn.__code__=old
        try:engine.verify()
        except ValueError as error:first=str(error)
        else:raise AssertionError('focused live mutation admitted: '+case)
        restore()
        try:engine.verify()
        except ValueError as error:second=str(error)
        else:raise AssertionError('failed actual live instance autohealed: '+case)
        return dict(id=case,first_rejection=first,persistent_failure=second,
                    certificate=False,native_checker_calls=0,automatic_promotions=0,
                    source_instances_opened=1,old366_backend_replayed=False)
    finally:engine.close()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config',required=True)
    parser.add_argument('--case',choices=CASES)
    parser.add_argument('--output-child')
    args=parser.parse_args()
    if args.case:
        print(json.dumps(child(args.case,args.config),sort_keys=True));return
    out=HERE/args.output_child
    if out.parent!=HERE or not args.output_child:raise ValueError('fresh bounded output child required')
    if out.exists():
        expected={case+suffix for case in CASES for suffix in ('.stdout.json','.stderr.txt')}|{'freeze.json','receipt.json'}
        if {p.name for p in out.iterdir()}!=expected or any(p.stat().st_size for p in out.iterdir()):
            raise ValueError('precreated empty output files only; never overwrite evidence')
    else:out.mkdir()
    for case in CASES:
        (out/(case+'.stdout.json')).touch();(out/(case+'.stderr.txt')).touch()
    (out/'receipt.json').touch()
    def pin(path):
        b=(ROOT/path).read_bytes();return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
    paths=['apoly/theory367_source.py','apoly/theory367_live_search_current.py',
           'theory367-search-revision-dependencies.json','theory367-operational-contract-v2.json',args.config]
    freeze=dict(schema='Theory367FreshOwnerSealFreeze-v1',automatic_promotions=0,
                cases=list(CASES),pins=[pin(p)for p in paths],
                filesystem_mutations=False,memory_mutations_in_separate_processes=True)
    (out/'freeze.json').write_text(json.dumps(freeze,sort_keys=True,indent=2)+'\n')
    rows=[]
    for case in CASES:
        for ref in freeze['pins']:assert pin(ref['path'])==ref,'changed actual freeze dependency'
        argv=['./campaign-code/theory361/run-python.sh',str(Path(__file__).relative_to(ROOT)),
              '--config',args.config,'--case',case]
        result=subprocess.run(argv,cwd=ROOT,text=True,capture_output=True,timeout=600)
        (out/(case+'.stdout.json')).write_text(result.stdout)
        (out/(case+'.stderr.txt')).write_text(result.stderr)
        assert result.returncode==0,result.stderr
        row=json.loads(result.stdout);rows.append(row);print(json.dumps(row,sort_keys=True),flush=True)
    for ref in freeze['pins']:assert pin(ref['path'])==ref
    receipt=dict(schema='Theory367FreshOwnerSealControls-v1',status='PASS',cases=rows,
                 automatic_promotions=0,old366_backend_replayed=False,
                 native_checker_calls=0,certificate=False,
                 freeze=pin(str((out/'freeze.json').relative_to(ROOT))),
                 authority='Focused declared memory integrity only; trusted process/kernel and filesystem profile retained.')
    (out/'receipt.json').write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n')


if __name__=='__main__':main()
