"""Pinned source questions; manual hypotheses precede retrieval, no discovery credit."""
import json,time
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory300_live_search_current import AtlasObjectBoundSearch,CURRENT

QUESTIONS=[
 ('active-observer','addressed spectral mass perturbation finite probe inverse hidden metric'),
 ('moment-loss','fold lost spectral moments recover independent hidden residues'),
 ('octic-blocks','Fermat degree eight Hodge character block complete intersection join'),
 ('singular-join','singular algebraic join complete intersection residue Jacobian determinant'),
 ('prefix-denominator','native conormal tensor product right coefficient localization denominator'),
 ('filtered-lift','associated graded coefficient field section filtered algebra obstruction')]


def build():
    qp='theory301-search-questions.json'
    install(qp,json_data({'schema':'Theory301FrozenQuestions-v1','configuration':CURRENT,
      'origin':'reviewed predecessor frontier and manual construction questions; frozen before retrieval, not blind theorem discovery',
      'questions':[{'id':k,'text':v} for k,v in QUESTIONS],'per_arm_limit':3,'automatic_promotions':0}))
    live=AtlasObjectBoundSearch(use_catalogue=False);rows=[]
    try:
        for k,v in QUESTIONS:
            start=time.perf_counter();r=live.source.query(v,limit=3)
            rows.append({'question':{'id':k,'text':v},'result':r,'seconds':time.perf_counter()-start})
            print(k,round(rows[-1]['seconds'],2),flush=True)
    finally:live.close()
    install('theory301-source-probes.json',json_data({'schema':'Theory301SourceProbes-v1',
      'questions':{'path':qp,'sha256':file_sha(ROOT/qp)},'configuration':CURRENT,'queries':rows,
      'automatic_promotions':0}))

if __name__=='__main__':build()
