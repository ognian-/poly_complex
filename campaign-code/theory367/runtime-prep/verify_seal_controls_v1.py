"""Independent destructive-in-memory seal tests on fresh actual367 instances."""
import argparse
from copy import deepcopy
from hashlib import sha256
import importlib
import json
from pathlib import Path
import subprocess
import sys
from types import MappingProxyType

ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
CASES=('pin-map','native-rule-count','native-interface-count','native-operation','native-rule-callable',
       'source-query-callable','source-family-map','service-parser-callable','author-callable','author-helper-callable','author-mathematical-constant')


def child(case,mode,config):
    sys.path.insert(0,str(ROOT/'apoly'))
    backend=importlib.import_module('theory367_live_search_current')
    given=json.loads((HERE/'examples/t367-clock-normal_order_bound-anchored-inputs.json').read_text())
    engine=backend.AtlasObjectBoundSearch(given=given,use_catalogue=False,
        config=json.loads((ROOT/config).read_text())['data'],verification_mode=mode)
    try:
        assert len(engine.native._rules)==427 and len(engine.native._interfaces)==439
        if case=='pin-map':
            original=engine._pins;changed=dict(original);key=next(iter(changed));changed[key]='0'*64
            engine._pins=MappingProxyType(changed)
            restore=lambda:setattr(engine,'_pins',original)
        elif case in ('native-rule-count','native-rule-callable'):
            original=engine.native._rules;changed=dict(original);key='original-weighted-angular-exact-arithmetic'
            if case=='native-rule-count':changed.pop(key)
            else:
                from dataclasses import replace
                changed[key]=replace(changed[key],fn=lambda values:dict(status='constructed',value={}))
            engine.native._rules=MappingProxyType(changed)
            restore=lambda:setattr(engine.native,'_rules',original)
        elif case=='native-interface-count':
            original=engine.native._interfaces;changed=dict(original);changed.pop('original-weighted-angular-exact-arithmetic')
            engine.native._interfaces=MappingProxyType(changed)
            restore=lambda:setattr(engine.native,'_interfaces',original)
        elif case=='native-operation':
            original=engine.native.plan;engine.native.plan=lambda *args,**kw:{'forged':True}
            restore=lambda:setattr(engine.native,'plan',original)
        elif case=='source-query-callable':
            original=engine.source.query;engine.source.query=lambda *args,**kw:{'forged':True}
            restore=lambda:setattr(engine._current365_source,'query',original)
        elif case=='source-family-map':
            target=engine.source.family_portfolio;original=deepcopy(target.lookup)
            key=next(iter(target.lookup));target.lookup[key]['family']='forged-family'
            restore=lambda:setattr(target,'lookup',original)
        elif case=='service-parser-callable':
            import theory367_ports as ports
            original=ports.rational;ports.rational=lambda *args,**kwargs:0
            restore=lambda:setattr(ports,'rational',original)
        else:
            import theory367_ports as ports
            ports.verify_author()
            if case=='author-callable':
                target=ports._AUTHORS['clock'];key='normal_order_bound';original=getattr(target,key)
                setattr(target,key,lambda *args,**kwargs:dict(forged=True))
            elif case=='author-helper-callable':
                target=ports._AUTHORS['reachability'].C;key='ready_alignment';original=getattr(target,key)
                setattr(target,key,lambda *args,**kwargs:dict(forged=True))
            else:
                target=ports._AUTHORS['reachability'].R;key='INSTRUCTIONS';original=deepcopy(target.INSTRUCTIONS)
                target.INSTRUCTIONS['i1']['e']=1
            restore=lambda:setattr(target,key,original)
        checker=engine.verify if not case.startswith('author-') else ports.verify_author
        try:checker()
        except ValueError as error:first=str(error)
        else:raise AssertionError('changed seal accepted')
        restore()
        try:checker()
        except ValueError as error:second=str(error)
        else:raise AssertionError('failed instance autohealed after restore')
        return dict(id=case,mode=mode,first_rejection=first,persistent_failure=second,
                    checker_calls=0,certificate=False,automatic_promotions=0)
    finally:engine.close()


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--config',required=True)
    parser.add_argument('--case',choices=CASES);parser.add_argument('--mode',choices=('metadata','full-sha'),default='metadata')
    parser.add_argument('--output-child');args=parser.parse_args()
    if args.case:print(json.dumps(child(args.case,args.mode,args.config),sort_keys=True));return
    out=HERE/args.output_child
    if out.parent!=HERE or not args.output_child or out.exists():raise ValueError('fresh bounded output child required')
    out.mkdir()
    for case in CASES:(out/(case+'.stdout.json')).touch();(out/(case+'.stderr.txt')).touch()
    (out/'receipt.json').touch()
    rows=[]
    for case in CASES:
        run=subprocess.run(['./campaign-code/theory361/run-python.sh',str(Path(__file__).relative_to(ROOT)),
            '--config',args.config,'--case',case,'--mode',args.mode],cwd=ROOT,text=True,capture_output=True,timeout=600)
        (out/(case+'.stdout.json')).write_text(run.stdout);(out/(case+'.stderr.txt')).write_text(run.stderr)
        assert run.returncode==0,run.stderr
        row=json.loads(run.stdout);rows.append(row);print(json.dumps(row,sort_keys=True),flush=True)
    (out/'receipt.json').write_text(json.dumps(dict(schema='Theory367RuntimeSealControls-v1',cases=rows,
        automatic_promotions=0,all_expected_controls_passed=True,
        authority='actual changed367 in-memory callable/pin/count seals only; no old366 backend replay'),sort_keys=True,indent=2)+'\n')


if __name__=='__main__':main()
