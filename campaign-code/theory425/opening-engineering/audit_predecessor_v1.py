"""Bounded read-only actual predecessor audit; emits only an owned new receipt."""
import argparse,json
from pathlib import Path
import opening_adapter_v1 as A
p=argparse.ArgumentParser();p.add_argument('--output',required=True);args=p.parse_args()
out=Path(args.output).resolve();A.need(out.parent==A.HERE and not out.exists(),'New owned audit receipt required')
inputs=json.loads((A.ROOT/'campaign-code/theory424/next-opening-engineering/inputs-template-v1.json').read_bytes())
pointer=json.loads((A.ROOT/'campaign-code/theory425/root/predecessor-current-pointer-v1.json').read_bytes())
inputs['repository_commit']=A.BASELINE
inputs['refs'].update(predecessor_pointer=A.physical_pin('campaign-code/theory425/root/predecessor-current-pointer-v1.json',(A.ROOT/'campaign-code/theory425/root/predecessor-current-pointer-v1.json').read_bytes()),complete_successor_scope=pointer['commitment_scope'],current_search=pointer['operational_search'],current_manual=pointer['current_manual'])
store=A.Inputs();result=A.predecessor_guards(store,inputs);store.finish()
result.update(actual425_opening_executed=False,global_writes=0,source_execution_credit=0,mathematical_execution_credit=0)
out.write_bytes(A.canonical(result));print(json.dumps(dict(status='PASS',output=str(out.relative_to(A.ROOT)))))
