"""Freeze current docs and actual recurring lanes, with scoped benchmark debt."""
import json,subprocess
from copy import deepcopy
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory271_live_search import CURRENT
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    install('theory271-search-manual-snapshot.md',(ROOT/'search-manual.md').read_bytes())
    install('theory271-search-config.json',json_data({'schema':'AtlasSearchCurrent-v1','backend':'theory271_live_search_current',
      'data':CURRENT,'manual':'search-manual.md','status':'current after Theory271 publication and validation','automatic_promotions':0}))
    result=subprocess.run(['./lean-env.sh','lake','env','lean','EnvLean/Theory271Core.lean'],cwd=ROOT,text=True,capture_output=True)
    assert result.returncode==0,result.stderr
    install('theory271-lean.json',json_data({'schema':'Theory271Lean-v1','source':pin('env-lean/EnvLean/Theory271Core.lean'),
      'environment':{p:file_sha(ROOT/p)for p in('env-lean/lean-toolchain','env-lean/lake-manifest.json','lean-env.sh')},
      'returncode':result.returncode,'stdout':result.stdout,'stderr':result.stderr,'general_variable_theorems':6,
      'scope':'additive exact-support and detector kernels only','automatic_promotions':0}))
    install('theory271-corpus.json',json_data({'schema':'Theory271Corpus-v1','blind_first':pin('theory271-blind-halo.json'),
      'packets':[pin(p)for p in('theory271-corpus-review.json','theory271-solid-independent-review.json','theory271-corpus-2026.json')],
      'main_reading':'full general_solid.tex, exact elevator limThm proof, 2026 native square-complex receiver report and selected source theorem',
      'source_conditioned_new_result':'uniform compact depth plus independent derived AB6 gives all-solid exchange',
      'orthogonal_negative':'combinatorial intersection complex is not intersection cohomology or Chow',
      'downloads':0,'mirror_mutations':0,'automatic_promotions':0}))
    families=[
      ('deck-support',['actual graph deck equivariance','weighted initial support','cycle fixedness','localization to repair locus'],
       'theory271-hodge.md','endpoint-only concentration drops the toric repair locus'),
      ('solid-exchange',['ordinary gldim2 syzygies','dual compact depth2','independent AB6','canonical product exchange','Roos fibers'],
       'theory271-solid-all-object.md','diagonal filtered colimit is not product-index AB6; completion remains'),
      ('signed-AC',['exact ordered target','native counteredge','minimum two-atom paid repair'],
       'theory271-ac.md','same endpoint macro does not preserve one-step cap'),
      ('Mellin-sector',['supplied common gamma family','sheet-dependent two-tail bound','open sector transfer','boundary Cauchy test'],
       'theory271-mellin.md','formal residue polynomial is not native contour existence')]
    install('theory271-policy.json',json_data({'schema':'Theory271Policy-v1','source':pin('theory271-policy.md'),
      'trajectories':[{'family':f,'actions':a,'proof':pin(p),'hostile':h,'authority':'main-adjudicated mathematical route, not machine-executable proof'}for f,a,p,h in families],
      'families':len(families),'effective_independent_sample_size':'not estimated; companion proofs and measurements correlated',
      'temporal_holdout':False,'whole_lineage_holdout':False,'leakage_audit':'frontier known; annotation author saw questions; no learned evaluation claimed',
      'equal_budget_source_review':pin('theory271-retrieval-independent-review.json'),
      'symbolic_native_comparison':pin('theory271-ac.json'),'training_enabled':False,'RL_or_return_conditioned_enabled':False,
      'weights_written':False,'automatic_promotions':0}))
    halo=deepcopy(read('theory270-conditioned-halo.json'))
    halo.update(schema='Theory271ConditionedHalo-v1',source=pin('theory271-conditioned-halo.md'),
      blind_packet_sha256=file_sha(ROOT/'theory271-blind-halo.json'),
      role='fresh blind, mathematical attackers, post-freeze source and orthogonal sentinel, rotated independent reviewers')
    deltas={'classical-hodge':'Actual boundary has smaller endpoint/toric-repair support; surface coefficients and global cocycle remain.',
      'condensed-perfectoid':'All-solid fixed-B/E exchange instance discharged; target perfectoid receiver identification and effective descent remain.',
      'categorical-kahler':'Fresh sentinel no-change; no supplied conjecture receiver.',
      'discrete-lie':'Fresh sentinel no-change; no ambient extension datum.'}
    for client in halo['clients']:
        client['delta']=deltas[client['client_id']]
        if client['client_id']=='condensed-perfectoid':
            client['scoped_discharge']={'obligation_id':'COND-TENSOR-LIMIT-EXCHANGE','expected_type':'TensorLimitExchange',
              'receiver':'B=Z[t,(1+t)^-1], S=solid B modules, compact E=Rlim iota(B/t^n)',
              'objects':'all small products and all actual countable inverse towers','proof':pin('theory271-solid-all-object.md'),
              'remaining_global_transport':'identify benchmark specified perfectoid tower/site and effective descent with this native comparison',
              'standing_receiver_globally_discharged':False}
    install('theory271-conditioned-halo.json',json_data(halo))
    install('halo-deltas/theory271/manifest.json',json_data({'schema':'Theory271HaloManifest-v1',
      'parent_manifest':'halo-deltas/theory270/manifest.json','parent_manifest_sha256':file_sha(ROOT/'halo-deltas/theory270/manifest.json'),
      'packets':[pin(p)for p in('theory271-blind-halo.json','theory271-conditioned-halo.json','theory271-corpus.json','theory271-policy.json')],
      'original_hard_obligation_ids':15,'global_hard_obligations_discharged':0,'scoped_native_exchange_instances_discharged':1,'automatic_promotions':0}))

if __name__=='__main__':build()
