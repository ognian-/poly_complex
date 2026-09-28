"""Freeze native selection/reduction campaign before outcomes."""
import subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory308_live_search_current import CURRENT
BASELINE='fd7af636cec781b0cde058b4a7b7681dde48c351'
QUESTIONS=[
 ('sharp-selection','equivariant nonlinear section stabilizer fixed affine carry sharp norm fiber'),
 ('integral-reduction','integer chain unimodular metric reduction Smith extension hidden spectrum'),
 ('Chow-factorization','boundary inertia Chow projector factorization graded correspondence retraction Tate twist'),
 ('orthogonal-reopening','fold norm native selection groupoid stabilizer obstruction automata')]
def build():
    head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip();assert head==BASELINE
    paths=['AGENTS.md','SETUP.md','benchmark-halo-protocol.md','corpus-observatory.md','atlas-trajectory-synthesis-protocol.md',
      'mechanism-discovery-protocol.md','search-manual.md','search-current.json','global-relation-complex-roadmap.md',
      'theory308.md','theory308-closure.json','theory308-successor-seed.md','theory308-conditioned-halo.json',
      'theory308-prym.md','theory308-integral.md','theory308-metric.md','theory309-plan.md','apoly/theory309_baseline.py']+list(CURRENT.values())
    install('theory309-baseline.json',json_data({'schema':'Theory309Baseline-v1','commit':head,'current_data':CURRENT,
      'first_work':40132,'inherited_hard_obligations':15,'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
      'corpus_gate':'closed until fresh blind freeze','campaign_position':'new single successor','automatic_promotions':0}))
    install('theory309-search-questions.json',json_data({'schema':'Theory309FrozenQuestions-v1','baseline_commit':head,
      'configuration':CURRENT,'backend':'theory308_live_search_current','questions':[{'id':k,'text':v} for k,v in QUESTIONS],
      'arms':['metadata','reviewed_roles'],'per_arm_limit':2,'maximum_source_contacts':16,'new_campaign_results_visible':False,
      'first_origin':'reviewed predecessor frontier; no search first-origin credit','automatic_promotions':0}))
    print('Pinned Theory309 baseline and four questions')
if __name__=='__main__':build()
