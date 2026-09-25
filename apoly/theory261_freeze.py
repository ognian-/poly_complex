"""Append-only campaign baseline; hashes give provenance, not truth."""
import json
from datetime import datetime, timezone
from theory257_adjudication import ROOT, file_sha, install, json_data

def build():
    paths = ['AGENTS.md', 'benchmark-halo-protocol.md', 'corpus-observatory.md',
      'atlas-trajectory-synthesis-protocol.md', 'mechanism-discovery-protocol.md',
      'theory261-plan.md', 'theory260.md', 'theory260-publication-v2.json',
      'atlas-deltas/theory260/atlas/manifest-v2.json',
      'atlas-deltas/theory260/grammar-manifest-v2.json',
      'theory260-coordinate-delta.json', 'halo-deltas/theory260/manifest.json',
      'adjudication/theory260/coverage-v1.json',
      'adjudication/theory260/operational-records-v1.jsonl.gz',
      'apoly/theory260_live_search_v2.py', 'apoly/theory260_planner.py',
      'theory125-alternating-plane-perfect-complex.md',
      'theory131-semiregularity-residual21-theorem.md',
      'theory247-residual-response.md', 'theory248-relative.md',
      'theory256-octic-packet.md']
    packet = {'schema':'Theory261Baseline-v1',
      'baseline_commit':'0892c7c5d55f4c2e04677e3a7822fe7ebecee14d',
      'started_utc':datetime.now(timezone.utc).isoformat(),
      'pins':{p:file_sha(ROOT/p) for p in paths}, 'works':[38455,38490],
      'historical_census':279845, 'prior_reviewed_source_roles':111948,
      'new_source_role_target':27987, 'automatic_promotions':0,
      'source_intake':'Wave34 mirror read-only; fresh intake after blind freeze',
      'inherited_obligations':['same-object goal binding', 'homotopy-coherent Roos transport',
        'actual algebraic tensors and correct character lattice for stabilizer application',
        'same-family nonsplit algebraic realization and filtered-period comparison',
        'semiregularity injectivity/full Chern-character and higher-chain comparison',
        'higher-Chow localization map, not a weight-graded numerical analogy'],
      'benchmark_hard_gates_at_baseline':'15 open; independently checked by blind sentinel'}
    install('theory261-baseline.json',json_data(packet))
    print({'pins':len(paths),'baseline':packet['baseline_commit']})

if __name__ == '__main__': build()
