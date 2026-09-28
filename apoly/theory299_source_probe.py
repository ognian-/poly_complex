"""Pinned source questions; manual hypotheses precede retrieval, no discovery credit."""
import json,time
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory298_live_search_current import AtlasObjectBoundSearch,CURRENT

QUESTIONS=[
 ('metric-realization','polynomial elimination real configuration metric reconstruction branch denominator'),
 ('rigidity','constraint Jacobian repeated root rigidity Hessian kernel higher jet'),
 ('response','addressed boundary response Schur inverse geometry lost interpolation'),
 ('gauge-family','coefficient commutant stabilizer jump relative gauge family'),
 ('non-tate','elliptic quotient quartic non Tate character projector algebraic correspondence'),
 ('integral','saturated integral plane lattice gluing marked character sectors'),
 ('native-product','admissible moved product higher Chow regulator integral cycle'),
 ('conormal','right module conormal multiplication solid completion localization'),
 ('higher','continuous piecewise smooth contraction nonzero Massey higher product')]

def build():
    qp='theory299-search-questions.json'
    install(qp,json_data({'schema':'Theory299FrozenQuestions-v1','configuration':CURRENT,
      'origin':'manual successor and PDF review; frozen before retrieval, not blind theorem discovery',
      'questions':[{'id':k,'text':v} for k,v in QUESTIONS],'per_arm_limit':3,'automatic_promotions':0}))
    live=AtlasObjectBoundSearch(use_catalogue=False);rows=[]
    try:
        for k,v in QUESTIONS:
            start=time.perf_counter();r=live.source.query(v,limit=3)
            rows.append({'question':{'id':k,'text':v},'result':r,'seconds':time.perf_counter()-start})
            print(k,round(rows[-1]['seconds'],2),flush=True)
    finally:live.close()
    install('theory299-source-probes.json',json_data({'schema':'Theory299SourceProbes-v1',
      'questions':{'path':qp,'sha256':file_sha(ROOT/qp)},'configuration':CURRENT,'queries':rows,
      'automatic_promotions':0}))

if __name__=='__main__':build()
