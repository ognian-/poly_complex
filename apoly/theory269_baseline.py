"""Freeze the actual predecessor and inherited obligations, append-only."""
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory268_live_search import CURRENT
def build():
    paths=list(CURRENT.values())+['theory268-closure.json','theory268-native-objects.json',
      'theory269-plan.md','AGENTS.md','benchmark-halo-protocol.md','corpus-observatory.md',
      'atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
      'search-manual.md','search-current.json','SETUP.md']
    install('theory269-baseline.json',json_data({'schema':'Theory269Baseline-v1',
      'commit':'33ab367f6ba307a31ec868f85157ea780819ee3c','current':CURRENT,
      'pins':{p:file_sha(ROOT/p)for p in paths},'historical_source_role_population':279845,
      'hard_obligations_open':15,'automatic_promotions':0,'work_start':38795}))
    print({'pins':len(paths),'frozen':True})
if __name__=='__main__':build()
