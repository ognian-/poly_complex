"""Freeze inputs of the new campaign without rewriting prior evidence."""
import json
from theory257_adjudication import ROOT, file_sha, install, json_data
from theory267_live_search import CURRENT

def build():
    paths = list(CURRENT.values()) + ['theory267-closure.json',
        'theory267-native-objects-v2.json', 'theory267-coordinate-bindings.json',
        'theory268-plan.md', 'AGENTS.md', 'benchmark-halo-protocol.md',
        'corpus-observatory.md', 'atlas-trajectory-synthesis-protocol.md',
        'mechanism-discovery-protocol.md', 'SETUP.md']
    data = {'schema':'Theory268Baseline-v1',
        'commit':'92f9a812d3531a80878ff65ad541db0a6b7bcedf',
        'current':CURRENT, 'pins':{p:file_sha(ROOT/p) for p in paths},
        'historical_source_role_population':279845, 'hard_obligations_open':15,
        'automatic_promotions':0, 'work_start':38764}
    install('theory268-baseline.json', json_data(data))
    print(json.dumps({'frozen':True,'pins':len(paths)}))

if __name__=='__main__': build()
