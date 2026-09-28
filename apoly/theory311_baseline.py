"""Pin the closed predecessor and prospective source questions."""
import subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory310_live_search_current import CURRENT
QUESTIONS=[
 ('H1','Fermat curve genus three elliptic quotient j8000 deck equivariant graph rational cycle'),
 ('H2','varying curve factor monodromy elliptic isogeny special locus Hodge'),
 ('L1','nonframe zero tail native radical coset minimum short vector orbit exact enumeration'),
 ('M1','nonunimodular integral gluing discriminant dual port hidden spectral coupling'),
 ('P1','Prym odd curve idempotent elliptic retract rational pivot normalized correspondence')]
def build():
    paths=['AGENTS.md','SETUP.md','benchmark-halo-protocol.md','corpus-observatory.md',
      'atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
      'search-manual.md','search-current.json','global-relation-complex-roadmap.md',
      'theory310.md','theory310-closure.json','theory310-successor-seed.md',
      'theory310-successor-hodge-note.md','theory310-conditioned-halo.json',
      'theory310-hodge.md','theory310-residual.md','theory310-metric.md','theory310-prym.md',
      'theory311-plan.md','apoly/theory311_baseline.py',*CURRENT.values()]
    install('theory311-baseline.json',json_data({'schema':'Theory311Baseline-v1',
      'commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
      'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
      'current_data':CURRENT,'first_work':40179,'inherited_hard_obligations':15,
      'corpus_gate':'closed until fresh blind freeze','automatic_promotions':0}))
    install('theory311-search-questions.json',json_data({'schema':'Theory311FrozenQuestions-v1',
      'configuration':CURRENT,'questions':[{'id':k,'text':v} for k,v in QUESTIONS],
      'per_arm_limit':2,'automatic_promotions':0}))
    print('PASS Theory311 baseline and five frozen questions')
if __name__=='__main__':build()
