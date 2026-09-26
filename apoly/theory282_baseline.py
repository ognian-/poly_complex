"""Freeze the read-only parent and new plan before frontier results."""
import json
from theory257_adjudication import ROOT, install, json_data, file_sha

if __name__ == '__main__':
    old=json.loads((ROOT/'theory281-baseline.json').read_text())
    paths=[r['path'].replace('281','282').replace('280','281') for r in old['pins']]
    paths += ['theory281-spectral-clarification.md']
    # Mutable current pointers still address the frozen parent at this stage.
    out={**old,'schema':'Theory282Baseline-v1','commit':'da1eb8ff9b0bdb38f0e3dd9560a8582b238d0802',
         'first_work':39186,'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths]}
    install('theory282-baseline.json',json_data(out))
