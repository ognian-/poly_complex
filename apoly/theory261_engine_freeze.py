"""Freeze the object-bound strategy before independent instance authoring."""
from datetime import datetime,timezone
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory261_extensions import engine

def main():
    e=engine([])
    paths=['apoly/theory261_search.py','apoly/theory261_extensions.py',
      'apoly/theory261_lattices.py','apoly/theory261_cm_cycles.py',
      'apoly/theory261_roos.py','apoly/theory261_hodge.py',
      'apoly/theory260_planner.py','apoly/theory260_equipment.py',
      'apoly/theory260_receivers.py','apoly/theory260_reflection.py']
    out={'schema':'Theory261StrategyFreeze-v1','utc':datetime.now(timezone.utc).isoformat(),
      'sources':{p:file_sha(ROOT/p) for p in paths},'checker_budget':4,'max_steps':4,
      'evaluation':'independently authored supplied-input instances after implementation freeze; not unseen-lineage evaluation',
      'interfaces':list(e._interfaces),'rules':list(e._rules),'automatic_promotions':0}
    out['supersedes']='theory261-search-freeze.json'
    out['reason']='independent review found mutable cached cycle recipes; detached output before heldout authoring'
    install('theory261-search-freeze-v2.json',json_data(out))

if __name__=='__main__':main()
