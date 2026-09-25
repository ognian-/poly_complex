"""Pin campaign inputs; no mathematical promotion follows from a hash."""
import json
import subprocess
from datetime import datetime, timezone
from theory257_adjudication import ROOT, file_sha, install, json_data

def build():
    publication=json.loads((ROOT/'theory259-publication.json').read_text())
    paths=['AGENTS.md','benchmark-halo-protocol.md','corpus-observatory.md',
      'atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
      'theory259-publication.json','theory259.md','theory259-search-findings.md',
      'theory259-graph-limit-theorem.md','theory259-corpus-integration.md',
      'adjudication/theory259/coverage-v1.json',
      'adjudication/theory259/operational-records-v1.jsonl.gz',
      'halo-deltas/theory259/manifest.json','theory260-plan.md']
    paths += [publication[x]['path'] for x in ('atlas','grammar','coordinates')]
    packet={'schema':'Theory260Baseline-v1',
      'baseline_commit':subprocess.check_output(['git','rev-parse','b1482742c'],cwd=ROOT,text=True).strip(),
      'started_utc':datetime.now(timezone.utc).isoformat(),
      'pins':{p:file_sha(ROOT/p) for p in paths},
      'historical_census':279845,'prior_reviewed_source_roles':83961,
      'new_source_role_target':27987,'works':[38431,38454],
      'source_intake':{'paper':'2609.28435v1','url':'https://arxiv.org/html/2609.28435v1',
        'status':'user-requested direct inspection; detailed theorem pinning follows blind freeze'},
      'benchmark_hard_gates_at_baseline':'15 open; sentinel independently verifies',
      'automatic_promotions':0}
    install('theory260-baseline.json',json_data(packet))
    print({'baseline':packet['baseline_commit'],'pins':len(packet['pins'])})

if __name__=='__main__':build()
