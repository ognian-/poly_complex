"""Conditioned four-client update retaining all hard gates and blind freeze."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
from atlas_delta_adapter import digest_value

def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    r=deepcopy(json.loads((ROOT/'theory262-conditioned-halo.json').read_text()))
    r.update(schema='Theory263ConditionedHalo-v1',source=pin('theory263-conditioned-halo.md'),
      blind_packet_sha256=file_sha(ROOT/'theory263-blind-halo.json'),
      role='main conditioned integration after fresh blind freeze and read-only Wave35 intake')
    updates={'classical-hodge':'Ramified node resolution and same-quotient nonzero graph-boundary proper push; no octic join or regulator.',
      'condensed-perfectoid':'Two-order completed Roos/filtered transfer and corrected homotopy naturality; no solid/perfectoid realization.',
      'categorical-kahler':'Prescribed naturality tools have no native conjecture binding; no-change hard gates.',
      'discrete-lie':'Exact degree-two deck presentation control; no building/boundary/ambient-extension binding.'}
    for row in r['clients']:
        row['delta']=updates[row['client_id']]
        assert all(o['status']=='open' for o in row['obligations'])
    assert sum(len(c['obligations']) for c in r['clients'])==15
    install('theory263-conditioned-halo.json',json_data(r))
    parent='halo-deltas/theory262/manifest.json'
    m={'schema':'Theory263HaloManifest-v1','parent_manifest':parent,'parent_manifest_sha256':file_sha(ROOT/parent),
      'blind_input_manifest':'benchmark-clients/manifest-v31.json',
      'published_registry_manifest':'benchmark-clients/manifest-v31.json',
      'fresh_worker_instances':2,'reused_bulk_worker_instances':1,
      'hard_obligations_discharged':0,'all_fifteen_hard_gates_remain_open':True,'automatic_promotions':0,
      'packets':[pin('theory263-'+p) for p in ('blind-halo.md','blind-halo.json','conditioned-halo.md',
        'conditioned-halo.json','corpus-review.md','corpus-review.json','corpus-integration.md',
        'corpus-integration.json','policy.md','policy-readiness.json')]}
    m['digest']=digest_value(m);install('halo-deltas/theory263/manifest.json',json_data(m))

if __name__=='__main__':build()
