"""Append progress observations without rewriting standing benchmark contracts."""
import json
from theory257_adjudication import ROOT,file_sha,install,json_data

def build():
    blind=json.loads((ROOT/'theory261-blind-halo.json').read_text())
    kinds={'classical-hodge':'native scoped constructions and split-object obstruction; global gates unchanged',
      'condensed-perfectoid':'all-degree coherent algebraic Roos prerequisite proved; completed gates unchanged',
      'discrete-lie':'coefficient-sensitive sentinel only; no native benchmark arrow',
      'categorical-kahler':'no changed native receiver; compact no-change receipt'}
    rows=[]
    for c in blind['clients']:
        rows.append({'client_id':c['client_id'],'unchanged_spec_digest':c['baseline_spec_semantic_digest'],
          'delta':kinds[c['client_id']], 'obligations':c['obligations'],
          'hard_gate_status':'unchanged-open','reopening_condition':c['reopening_condition']})
    out={'schema':'Theory261ConditionedHalo-v1','clients':rows,'hard_obligations_discharged':0,
      'all_fifteen_hard_gates_remain_open':True,'automatic_promotions':0,
      'role':'main conditioned adjudication after fresh blind packet and corpus attack',
      'blind_packet_sha256':file_sha(ROOT/'theory261-blind-halo.json'),
      'source':{'path':'theory261-conditioned-halo.md','sha256':file_sha(ROOT/'theory261-conditioned-halo.md')},
      'registry_unchanged':'benchmark-clients/manifest-v31.json'}
    install('theory261-conditioned-halo.json',json_data(out))
    install('benchmark-clients/theory261-progress.json',json_data(out))
    lean='env-lean/EnvLean/Theory261CharacterKernel.lean'
    install('theory261-formal-kernel.json',json_data({'path':lean,'sha256':file_sha(ROOT/lean),
      'command':'./lean-env.sh lake env lean EnvLean/Theory261CharacterKernel.lean',
      'exit_code':0,'scope':'additive-subgroup annihilation and generated subgroup equality only',
      'not_formalized':['Smith algorithm','CM algebraic geometry','semiregularity','Roos theorem','Hodge conjecture'],
      'automatic_promotions':0}))

if __name__=='__main__':build()
