"""Pin current inputs, without replaying historical experiments."""
import json, subprocess
from theory257_adjudication import ROOT,file_sha,install,json_data

def build():
    current=json.loads((ROOT/'search-current.json').read_text())
    paths=['AGENTS.md','SETUP.md','benchmark-halo-protocol.md','corpus-observatory.md',
      'atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
      'search-current.json','search-manual.md','theory269-closure.json',
      'theory269-conditioned-halo.json','theory269-native-objects.json','theory270-plan.md']
    paths+=list(current['data'].values())
    install('theory270-baseline.json',json_data({'schema':'Theory270Baseline-v1',
      'commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
      'current':current,'pins':{p:file_sha(ROOT/p)for p in paths},'hard_obligations_open':15,
      'historical_source_role_population':279845,'work_start':38828,'automatic_promotions':0}))
if __name__=='__main__':build()
