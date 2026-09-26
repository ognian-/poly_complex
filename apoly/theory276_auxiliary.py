"""Generate advisory conditioned halo and canonical trajectory records."""
import argparse
from copy import deepcopy
import json
from hashlib import sha256
from theory257_adjudication import ROOT, install, json_data, file_sha

BASE='b093fb46ba89cd06bb84a5631753ab3dd94b5049'
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def digest(v):return sha256(json.dumps(v,sort_keys=True,separators=(',',':')).encode()).hexdigest()
FAMILIES=[
 ('affine-support-residual',['cone Chow quotient','extend response','glue support signs','principal divisor residual'],
  'ambient residual nonvanishing and full kernel remain',['theory276-hodge.md','theory276-hodge-review.json','theory276-hodge.json']),
 ('arithmetic-native-tower',['coprime free resolution','native derived cotensor','prime reductions','CRT cofiber triangle','equivariant slope separation'],
  'no geometric perfectoid adapter or underlying nonisomorphism classification',['theory276-solid.md','theory276-solid-review.json','theory276-solid.json']),
 ('root-incidence-spectrum',['native root boundary','Dyson domain','beta probability law','local A2 asymptotic','finite-cover collision residual'],
  'no general arrangement or nonabelian receiver',['theory276-spectral.md','theory276-spectral-review.json','theory276-spectral.json']),
 ('mixed-arity-reading',['frozen questions','typed lexical eligibility','ordered distinct selection','aggregate repair budget','manual source triage'],
  'reading proposals not native bindings; retained diversity losses',['theory276-search.md','theory276-search-review.json','theory276-search-adjudication.md'])]

def cards(h):
    return sorted([{'client_id':c['client_id'],**deepcopy(o)} for c in h['clients'] for o in c['obligations']],key=lambda r:r['id'])

def build():
    old=read('theory275-conditioned-halo.json');blind=read('theory276-blind-halo.json')
    def compact(rows):return sorted([{k:r[k] for k in ('id','expected_type','discharge_test','status')} for r in rows],key=lambda r:r['id'])
    clients=deepcopy(old['clients']); by={c['client_id']:c for c in blind['clients']}
    delta={
      'classical-hodge':('full affine support response32 and explicit ambient residual', 'evaluate K+−K−, full Gysin kernel and projective infinity',['theory276-hodge.md','theory276-hodge-review.json']),
      'condensed-perfectoid':('native arithmetic towers and rational prime-support invisible cofibers','specified geometric/perfectoid tower and effective descent',['theory276-solid.md','theory276-solid-review.json']),
      'discrete-lie':('scoped abelian root-incidence spectral receiver','building/lattice globalization and measurable boundary remain',['theory276-spectral.md','theory276-spectral-review.json']),
      'categorical-kahler':('unchanged','same-carrier nonlinear moment and native geometric arrow remain',[])}
    for c in clients:
        b=by[c['client_id']]
        bo=[o for o in blind['stable_obligation_cards'] if o['client_id']==c['client_id']]
        assert compact(c['obligations'])==compact(bo)
        assert c['unchanged_spec_digest']==b['unchanged_spec_digest']
        d,res,proof=delta[c['client_id']]
        c.update(delta=d,residual_after=res,frontier_evidence=[pin(p) for p in proof],
                 blind_result=b['blind_result'],residual_before=b['residual_before'],
                 route_change_class='unchanged' if not proof else 'scoped receiver advance',
                 conditioned_deep_attack=c['client_id'] in ('classical-hodge','condensed-perfectoid'),
                 authority='advisory conditioned packet; main admission external',standing_obligation_ASTs_unchanged=True)
    halo={'schema':'Theory276ConditionedHalo-v1','baseline_commit':BASE,'clients':clients,
          'source':pin('theory276-conditioned-halo.md'),'blind_packet':pin('theory276-blind-halo.json'),
          'parent_conditioned_receipt':pin('theory275-conditioned-halo.json'),
          'registry_pin':pin('benchmark-clients/manifest-v31.json'),
          'all_fifteen_hard_gates_remain_open':True,'hard_obligations_discharged':0,
          'inherited_scoped_exchange_discharge':True,'orthogonal_corpus':pin('theory276-corpus.json'),
          'no_change_clients':['categorical-kahler'],'automatic_promotions':0}
    assert cards(halo)==cards(old) and len(cards(halo))==15
    versions=[pin(p) for p in ['atlas-deltas/theory275/atlas/manifest.json',
      'atlas-deltas/theory275/grammar-manifest.json','theory275-coordinate-delta.json','theory276-blind-halo.json']]
    rows=[]
    for name,actions,residual,proofs in FAMILIES:
        features={'actions':actions,'residual':residual,'guards':['same receiver','exact coefficients','no automatic promotion']}
        steps=[{'node':i,'action':a,'depends_on':[] if i==0 else [i-1],
                'state_hash':digest({'prefix':actions[:i+1],'residual':residual})} for i,a in enumerate(actions)]
        rows.append({'family':name,'canonical_features':features,'canonical_digest':digest(features),
                     'construction_records':steps,'versions':versions,'provenance':[pin(p) for p in proofs],
                     'origin':'manual mathematics' if name!='mixed-arity-reading' else 'prospective symbolic policy experiment',
                     'manual_decision_required':True,'automatic_promotions':0})
    policy={'schema':'Theory276Policy-v1','baseline_commit':BASE,'source':pin('theory276-policy.md'),
            'exporter':pin('apoly/theory276_auxiliary.py'),'trajectories':rows,'families':len(rows),
            'action_steps':sum(len(x['construction_records']) for x in rows),
            'effective_independent_sample_size':None,'independence':'companion/source/formal routes grouped; not independent samples',
            'search_receipt':pin('theory276-search.json'),'canonicalization':'sequential addresses; no unproved coherence quotient',
            'learning_readiness':{'gate':'closed','training_enabled':False,'weights_written':False,
               'temporal_holdout':False,'whole_lineage_holdout':False,'learned_hostile_abstention':None,
               'equal_checker_learned_gain':None,'leakage_audit':'final curation sees outcomes; future episode masks and whole-family holdouts required'},
            'native_checker_calls_in_search':0,'automatic_promotions':0}
    install('theory276-policy.json',json_data(policy));install('theory276-conditioned-halo.json',json_data(halo))
    manifest={'schema':'Theory276HaloManifest-v1','parent_manifest':pin('halo-deltas/theory275/manifest.json'),
              'conditioned_receipt':pin('theory276-conditioned-halo.json'),
              'packets':[pin(p) for p in ['theory276-blind-halo.json','theory276-corpus.json','theory276-policy.json']],
              'parent_obligation_count':15,'target_obligation_count':15,'delta_obligation_count':0,
              'conditioned_obligation_cards':cards(halo),'parent_obligation_digest':digest(cards(old)),
              'target_obligation_digest':digest(cards(halo)),'obligation_roundtrip_validated':True,
              'all_cards_open':True,'global_hard_obligations_discharged':0,'automatic_promotions':0}
    install('halo-deltas/theory276/manifest.json',json_data(manifest))
    return check()

def check():
    p=read('theory276-policy.json');h=read('theory276-conditioned-halo.json')
    assert cards(h)==cards(read('theory275-conditioned-halo.json'))
    assert p['families']==4 and p['action_steps']==19
    assert not p['learning_readiness']['training_enabled']
    pins=set()
    def visit(v):
        if isinstance(v,dict):
            if 'path' in v and 'sha256' in v:
                assert file_sha(ROOT/v['path'])==v['sha256'],v['path'];pins.add(v['path'])
            for x in v.values():visit(x)
        elif isinstance(v,list):
            for x in v:visit(x)
    visit(p);visit(h);visit(read('halo-deltas/theory276/manifest.json'))
    for row in p['trajectories']:assert row['canonical_digest']==digest(row['canonical_features'])
    return {'families':4,'actions':19,'hard_obligations':15,'pins_checked':len(pins),'automatic_promotions':0}

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--check',action='store_true');args=a.parse_args()
    print(check() if args.check else build())
