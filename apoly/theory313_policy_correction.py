"""Metadata-only append correction; preserve the first export and its failure."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha

def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def read(p):return json.loads((ROOT/p).read_text())

def build():
    old=[json.loads(x) for x in (ROOT/'theory313-trajectories.jsonl').read_text().splitlines()]
    new=deepcopy(old);changed=[]
    for row in new:
        tokens=row['question']['interface'].split('-')
        # Assign by exact interface names, never substring overlap of hom/thom.
        family={'nonTate-crosswise-cycle':'nontate','nonminimal-hom-transport':'hom',
                'coupled-integral-spectral':'spectral','graph-square-to-Thom-cap':'thom'}[row['question']['interface']]
        if row['origin_family']!=family:changed.append(row['id'])
        row['origin_family']=family
    assert changed==['t313-positive-4','t313-hostile-12']
    assert all({k:v for k,v in a.items() if k!='origin_family'}==
               {k:v for k,v in b.items() if k!='origin_family'} for a,b in zip(old,new))
    install('theory313-trajectories-v2.jsonl',b''.join(json.dumps(r,sort_keys=True).encode()+b'\n' for r in new))
    p=read('theory313-policy.json');p['schema']='Theory313Policy-v2'
    p['trajectories']=pin('theory313-trajectories-v2.jsonl')
    p['origin_family_count']=len({r['origin_family'] for r in new})
    p['supersedes_metadata_only']=pin('theory313-policy.json')
    assert len(new)==18 and p['origin_family_count']==4
    install('theory313-policy-v2.json',json_data(p))
    h=read('theory313-conditioned-halo.json');h['schema']='Theory313ConditionedHalo-v2'
    h['supersedes_metadata_only']=pin('theory313-conditioned-halo.json')
    for c in h['clients']:
        c['typed_trigger_outcome']=('special non-Tate correspondence and separate CM-zero Tate basis; no global spanning' if c['client_id']=='classical-hodge' else 'no new native hard-gate input; unchanged')
    install('theory313-conditioned-halo-v2.json',json_data(h))
    install('theory313-policy-correction.json',json_data({
      'schema':'Theory313PublicationMetadataCorrection-v1','metadata_only':True,
      'affected_atlas_nodes':['t313-policy','t313-halo'],
      'historical_policy_receipt':pin('theory313-policy.json'),
      'historical_trajectories':pin('theory313-trajectories.jsonl'),
      'active_policy_receipt':pin('theory313-policy-v2.json'),
      'active_trajectories':pin('theory313-trajectories-v2.jsonl'),
      'active_halo_receipt':pin('theory313-conditioned-halo-v2.json'),
      'affected_episode_ids':changed,'only_episode_change':'origin_family:hom -> thom',
      'mechanism':'substring matching hom before thom incorrectly merged two origins',
      'halo_change':'refresh inherited trigger prose; obligation/residual ASTs unchanged',
      'unchanged':['all mathematical claims','all proposal/probe/feedback payloads','runtime dependencies',
                   'source bindings','benchmark obligations','training disabled','effective sample size unavailable'],
      'interpretation':'Final validation and closure point to active receipts; atlas scoped_receipt v1 is retained historical provenance, not current family classification.',
      'automatic_promotions':0}))
    print('PASS metadata correction:18 unchanged executions,4 origin families; halo ASTs unchanged')

if __name__=='__main__':build()
