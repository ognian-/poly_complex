"""Append the two main-read Wave35 receivers to the scoped card ledger."""
import json
from theory257_adjudication import ROOT,file_sha,install,json_data

def build():
    old=json.loads((ROOT/'theory263-corpus-review.json').read_text())
    cards=[dict(x) for x in old['card_dispositions']]
    changes={'W35-C101':'primary metric passages read; native finite graded Lipschitz fold, not whole tropical spectrum',
      'W35-C107':'primary leaf-tree passages read; native weighted complete-graph factorization, flag transport still guarded'}
    for r in cards:
        if r['card_id'] in changes:r['disposition']=changes[r['card_id']]
    paths=['theory263-corpus-review.md','theory263-corpus-review.json','theory263-corpus-integration.md',
      'theory263-metric.md','theory263-leaf-trees.md','../poly-assist/wave-35.md',
      '../poly-assist/wave-35-track3-near.md','../poly-assist/wave-35-track4-distant.md',
      '../poly-assist/wave-35-track5-assembly.md']
    sources=[]
    for pid,tex,ranges in [('2609.28495','Congruence_spectra_arXiv.tex',[[65,245],[752,945]]),
      ('2609.26525','main.tex',[[90,190],[640,770]])]:
        prefix='../poly-assist/sources/arxiv/'+pid+'/'
        paths.extend([prefix+'source.tar',prefix+'metadata.md',prefix+'source/'+tex])
        sources.append({'arxiv_id':pid,'source':prefix+'source/'+tex,'inspected_line_ranges':ranges,
          'full_paper_verified':False,'version':'mirrored source bytes; no suffix invented'})
    install('theory263-corpus-integration.json',json_data({'schema':'Theory263CorpusIntegration-v1',
      'cards':cards,'counts':{'scouted_unique_papers':70,'second_read_unique':22,'second_read_slots':25,
        'candidate_cards':24,'focused_primary_reads':6,'remaining_scout_cards':17,'explicit_deferred':1},
      'additional_sources':sources,'pins':{p:file_sha(ROOT/p) for p in paths},
      'mirror_read_only':True,'automatic_promotions':0,'authority':'main-adjudicated scoped native mechanisms and source contracts'}))
    assert len(cards)==len({r['card_id'] for r in cards})==24

if __name__=='__main__':build()
