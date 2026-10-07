"""Bounded reproducible native/search probe; no atlas authority is assigned here."""
import hashlib
import json
from pathlib import Path
from time import monotonic
from copy import deepcopy
from theory346_live_search_current import AtlasObjectBoundSearch,CURRENT
from theory346_services import verify
from theory345_interfaces import install_inherited_forcing_guard

ROOT=Path(__file__).resolve().parents[1]


def run():
    verify(); given=[]; examples={}
    for family in ('metric','lie','combinatorial','singular'):
        prefix=ROOT/'search-examples'/('t346-'+family)
        inputs=json.loads(Path(str(prefix)+'-inputs.json').read_text())
        identifier='input_'+family;inputs[0]['id']=identifier;given.extend(inputs)
        request=json.loads(Path(str(prefix)+'-request.json').read_text());request['inputs']=[identifier]
        goal=json.loads(Path(str(prefix)+'-goal.json').read_text())
        goal['alternatives'][0]['inputs'][0]['object']=identifier
        examples[family]=(request,goal)
    live=AtlasObjectBoundSearch(given=given,use_catalogue=False,config=CURRENT)
    try:
        result=dict(schema='Theory346NativeProbes-v1',automatic_promotions=0,
                    rules=len(live.native._rules),interfaces=len(live.native._interfaces),families={})
        for family,(request,goal) in examples.items():
            started=monotonic();envelope=live.propose(request,max_steps=2)
            assert envelope['translation']['status']=='bound'
            out=live.run(envelope,goal=goal,reviewer='Theory346 root',
                         evidence='root-reviewed actual receiver, independent controls and written scoped proof',checker_budget=1)
            result['families'][family]=dict(request=request,goal=goal,envelope=envelope,result=out,
                                            seconds=monotonic()-started,checker_budget=1)
        try:live.native._rules['forcing-covariance'].fn([{'mode':'chart-isometry'}])
        except Exception as error:
            if 'no actual4D Abel chart binding' not in str(error):raise
            result['inherited_forcing_chart_rejected']=True
        else:raise AssertionError('inherited chart guard lost')
        assert result['rules']==356 and result['interfaces']==368
        result['probe_source_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
        return result
    finally:live.close()


if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
