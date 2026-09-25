"""Pin the successor before publication; no historical mathematical replay."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha

def build():
    current=json.loads((ROOT/'search-current.json').read_text())
    paths=['AGENTS.md','SETUP.md','benchmark-halo-protocol.md','corpus-observatory.md',
      'atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
      'search-current.json','search-manual.md','theory272-plan.md','theory271-closure.json',
      'theory271-conditioned-halo.json','theory271-hodge.md','theory271-solid-all-object.md',
      'theory271-ac.md','theory271-mellin.md','theory271-reading-contracts.json']+list(current['data'].values())
    install('theory272-baseline.json',json_data({'schema':'Theory272Baseline-v1',
      'commit':'a436032b688980c514780ae6f0e5e21968ab7c75','current':current,
      'pins':{p:file_sha(ROOT/p)for p in paths},'work_start':38888,
      'hard_obligations_open':15,'scoped_fixed_receiver_exchange_discharged':True,
      'historical_source_role_population':279845,'automatic_promotions':0}))
if __name__=='__main__':build()
