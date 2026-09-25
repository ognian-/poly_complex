"""Pin necessary campaign inputs without replaying historical experiments."""
import json, subprocess
from theory257_adjudication import ROOT,file_sha,install,json_data

def build():
    current=json.loads((ROOT/'search-current.json').read_text())
    paths=['AGENTS.md','SETUP.md','benchmark-halo-protocol.md','corpus-observatory.md',
      'atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
      'search-current.json','search-manual.md','theory270-closure.json',
      'theory270-conditioned-halo.json','theory269-native-objects.json','theory271-plan.md',
      'theory270-hodge-v2.json','theory270-solid.md','theory270-ac.md']
    paths+=list(current['data'].values())
    install('theory271-baseline.json',json_data({'schema':'Theory271Baseline-v1',
      'commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
      'current':current,'pins':{p:file_sha(ROOT/p)for p in paths},'hard_obligations_open':15,
      'historical_source_role_population':279845,'work_start':38860,'automatic_promotions':0}))
if __name__=='__main__':build()
