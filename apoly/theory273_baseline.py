"""Pin the active successor and inherited obligations, without replay."""
import json, subprocess
from theory257_adjudication import ROOT, install, json_data, file_sha

def build():
    current=json.loads((ROOT/'search-current.json').read_text())
    paths=['AGENTS.md','SETUP.md','benchmark-halo-protocol.md','corpus-observatory.md',
      'atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
      'search-current.json','search-manual.md','theory273-plan.md','theory272-closure.json',
      'theory272-conditioned-halo.json','theory272-hodge.md','theory272-solid.md',
      'theory272-ac.md','theory272-mellin.md','theory272-reading-library-v1.json']+list(current['data'].values())
    commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    assert commit.startswith('9818c18f3')
    install('theory273-baseline.json',json_data({'schema':'Theory273Baseline-v1',
      'commit':commit,'current':current,'pins':{p:file_sha(ROOT/p) for p in paths},
      'work_start':38920,'hard_obligations_open':15,
      'scoped_fixed_receiver_exchange_discharged':True,
      'historical_source_role_population':279845,'automatic_promotions':0}))

if __name__=='__main__':build()
