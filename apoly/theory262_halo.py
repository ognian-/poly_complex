"""Publish conditioned, unchanged hard-gate records; no benchmark promotion."""
from copy import deepcopy
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
from atlas_delta_adapter import digest_value

def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    previous=json.loads((ROOT/'theory261-conditioned-halo.json').read_text())
    result=deepcopy(previous)
    result.update(schema='Theory262ConditionedHalo-v1',
      source=pin('theory262-conditioned-halo.md'),
      blind_packet_sha256=file_sha(ROOT/'theory262-blind-halo.json'),
      role='main conditioned integration after fresh blind freeze and read-only corpus work')
    deltas={
      'classical-hodge':'Nonzero same-quotient graph-unit collision boundary and local septic Atiyah prerequisite; global gates unchanged.',
      'condensed-perfectoid':'Actual uniform-t-adic complete stationary Roos construction; no solid or perfectoid comparison.',
      'categorical-kahler':'New finite comparison tools have no native conjecture binding; compact no-change receipt.',
      'discrete-lie':'New finite and complete tools have no native rigidity binding; compact no-change receipt.'}
    for row in result['clients']:
        row['delta']=deltas[row['client_id']]
        assert all(x['status']=='open' for x in row['obligations'])
    assert sum(len(x['obligations']) for x in result['clients'])==15
    install('theory262-conditioned-halo.json',json_data(result))
    parent='halo-deltas/theory261/manifest.json'
    m={'schema':'Theory262HaloManifest-v1','parent_manifest':parent,
       'parent_manifest_sha256':file_sha(ROOT/parent),
       'blind_input_manifest':'benchmark-clients/manifest-v31.json',
       'published_registry_manifest':'benchmark-clients/manifest-v31.json',
       'fresh_worker_instances':1,'reused_implementation_reviewer_instances':2,
       'sentinel_context':'fresh blind worker then conditioned corpus; two reused implementation workers and cross-review',
       'hard_obligations_discharged':0,'all_fifteen_hard_gates_remain_open':True,
       'automatic_promotions':0,
       'packets':[pin('theory262-'+p) for p in [
         'blind-halo.md','blind-halo.json','conditioned-halo.md','conditioned-halo.json',
         'corpus-review.md','corpus-review.json','policy.md','policy-readiness.json']]}
    m['digest']=digest_value(m)
    install('halo-deltas/theory262/manifest.json',json_data(m))

if __name__=='__main__':build()
