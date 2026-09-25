from theory257_adjudication import ROOT,install,json_data,file_sha
from theory262_search import RULES,INTERFACES

def build():
    paths=['apoly/theory262_search.py','apoly/theory262_filtered.py','apoly/theory262_equipment.py',
           'apoly/theory262_completed_roos.py','apoly/theory261_search.py','tests/test_theory262_search.py']
    install('theory262-search-freeze.json',json_data({'schema':'Theory262SearchFreeze-v1',
      'pins':{p:file_sha(ROOT/p) for p in paths},'rules':[r.name for r in RULES],
      'interfaces':[i.name for i in INTERFACES],'candidate_function_cap':10000,
      'freeze_before_independent_instances':True,'automatic_promotions':0,
      'nonclaims':['no whole-lineage holdout','no atlas prose to raw input binding','no speedup inferred from universal construction']}))

if __name__=='__main__':build()
