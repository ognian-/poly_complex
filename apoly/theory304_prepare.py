"""Freeze operational documentation snapshots after coherent math phase."""
import json,subprocess
from theory257_adjudication import ROOT,install,json_data
from theory304_live_search_current import CURRENT

def build():
    config=json.loads((ROOT/'search-current.json').read_text())
    assert config['backend']=='theory304_live_search_current' and config['data']==CURRENT
    install('theory304-current-config.json',(ROOT/'search-current.json').read_bytes())
    install('theory304-search-manual-snapshot.md',(ROOT/'search-manual.md').read_bytes())
    head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    install('theory304-phase-pins.json',json_data({'mathematics_commit':head,
       'planning_commit':'c8f84db7c64c91aff8f382b3141da8c4b228eadd','automatic_promotions':0}))

if __name__=='__main__':build()
