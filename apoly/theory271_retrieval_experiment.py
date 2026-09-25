"""Prospective equal displayed-budget comparison, parent atlas frozen."""
import json,sys,time,resource
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory270_live_search import CURRENT as PARENT
from theory271_live_search import AtlasObjectBoundSearch

SCOPES=['solid-module-comparison','higher-chow-localization','mellin-residue-contour','ordinary-AC-ordered-relators']
def freeze():
    qs=json.loads((ROOT/'theory271-independent-questions.json').read_text())['questions']
    install('theory271-retrieval-freeze.json',json_data({'schema':'Theory271RetrievalFreeze-v1',
      'questions':[{**q,'reading_scope':s}for q,s in zip(qs,SCOPES)],'config':PARENT,
      'pins':{p:file_sha(ROOT/p)for p in [*PARENT.values(),'theory271-independent-questions.json',
        'theory271-reading-contracts.json','apoly/theory271_retrieval.py','apoly/theory271_live_search.py']},
      'budget_per_arm':8,'baseline':'four metadata and four reviewed-role occurrences',
      'intervention':'up to six family-distinct same-scope sources, one cross-receiver surprise, one unknown audit',
      'query_author_exposure':'frontier mathematics exposed, new implementation/results not exposed before freeze',
      'annotation_author_exposure':'questions known, results not seen; not blind generalization evidence',
      'automatic_promotions':0}))
def run():
    f=json.loads((ROOT/'theory271-retrieval-freeze.json').read_text())
    assert all(file_sha(ROOT/p)==h for p,h in f['pins'].items())
    t=time.perf_counter();x=AtlasObjectBoundSearch(config=f['config'],use_catalogue=False);rows=[]
    try:
        for q in f['questions']:
            baseline=x.source.query(q['question'],limit=4)
            candidate=x.source_proposals(q['question'],q['reading_scope'],8)
            rows.append({'id':q['question_id'],'question':q['question'],'baseline':baseline,'candidate':candidate})
        install('theory271-retrieval-run.json',json_data({'schema':'Theory271RetrievalRun-v1',
          'freeze_sha256':file_sha(ROOT/'theory271-retrieval-freeze.json'),'rows':rows,
          'elapsed_seconds':time.perf_counter()-t,'maxrss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
          'automatic_promotions':0,'source_adjudication_pending':True}))
    finally:x.close()
if __name__=='__main__':freeze() if sys.argv[1:] == ['freeze'] else run()
