"""Pinned source questions; manual hypotheses precede retrieval, no discovery credit."""
import json,time
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory301_live_search_current import AtlasObjectBoundSearch,CURRENT

QUESTIONS=[
 ('stable-inverse','conditional interval spectral residue inverse mass metric conditioning'),
 ('weak-probe','fold lost spectral moments small perturbation stability'),
 ('joined-deformation','Fermat complete intersection join normal bundle deformation Koszul'),
 ('moving-cycle','flat family rational equivalence Chow fixed hypersurface'),
 ('completion','native free word ideal adic completed algebra strict filtration'),
 ('coefficient-lift','associated graded coefficient field section filtered commutator obstruction')]


def build():
    qp='theory302-search-questions.json'
    install(qp,json_data({'schema':'Theory302FrozenQuestions-v1','configuration':CURRENT,
      'origin':'reviewed predecessor frontier and manual construction questions; frozen before retrieval, not blind theorem discovery',
      'questions':[{'id':k,'text':v} for k,v in QUESTIONS],'per_arm_limit':3,'automatic_promotions':0}))
    live=AtlasObjectBoundSearch(use_catalogue=False);rows=[]
    try:
        for k,v in QUESTIONS:
            start=time.perf_counter();r=live.source.query(v,limit=3)
            rows.append({'question':{'id':k,'text':v},'result':r,'seconds':time.perf_counter()-start})
            print(k,round(rows[-1]['seconds'],2),flush=True)
    finally:live.close()
    install('theory302-source-probes.json',json_data({'schema':'Theory302SourceProbes-v1',
      'questions':{'path':qp,'sha256':file_sha(ROOT/qp)},'configuration':CURRENT,'queries':rows,
      'automatic_promotions':0}))

if __name__=='__main__':build()
