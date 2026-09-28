"""Pinned source questions; manual hypotheses precede retrieval, no discovery credit."""
import json,time
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory299_live_search_current import AtlasObjectBoundSearch,CURRENT

QUESTIONS=[
 ('singular-fibre','singular marked ruler partial isometry native lift circle incidence'),
 ('moment-fibre','addressed spectral response equal pole multiplicity moment fibre metric'),
 ('symmetry-cycles','Fermat octic signed coordinate permutation opposite pair actual algebraic cycle'),
 ('native-products','equal boundary integral cubical staircase product admissibility obstruction'),
 ('ideal-words','native ideal filtration higher multiplication independent receiver words'),
 ('extra-probe','controlled mass perturbation spectral response recover hidden metric')]

def build():
    qp='theory300-search-questions.json'
    install(qp,json_data({'schema':'Theory300FrozenQuestions-v1','configuration':CURRENT,
      'origin':'manual successor and PDF review; frozen before retrieval, not blind theorem discovery',
      'questions':[{'id':k,'text':v} for k,v in QUESTIONS],'per_arm_limit':3,'automatic_promotions':0}))
    live=AtlasObjectBoundSearch(use_catalogue=False);rows=[]
    try:
        for k,v in QUESTIONS:
            start=time.perf_counter();r=live.source.query(v,limit=3)
            rows.append({'question':{'id':k,'text':v},'result':r,'seconds':time.perf_counter()-start})
            print(k,round(rows[-1]['seconds'],2),flush=True)
    finally:live.close()
    install('theory300-source-probes.json',json_data({'schema':'Theory300SourceProbes-v1',
      'questions':{'path':qp,'sha256':file_sha(ROOT/qp)},'configuration':CURRENT,'queries':rows,
      'automatic_promotions':0}))

if __name__=='__main__':build()
