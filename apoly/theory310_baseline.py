"""Pin the non-Fermat/residual-gluing campaign before its outcomes."""
import subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory309_live_search_current import CURRENT
BASELINE='7aa3d78819329e24b72335951cd525ee5888488d'
QUESTIONS=[
 ('non-Fermat','non-Fermat octic complementary projector cyclic curve quotient Prym tensor Hodge correspondence'),
 ('residual-norm','native zero tail residual coset norm orthogonal frame lattice gluing'),
 ('spectral-gluing','rational orthogonal projector integer intersection lattice discriminant gluing quotient'),
 ('curve-retract','curve Chow idempotent Tate projector point component degree normalization retraction'),
 ('orthogonal','nonlinear equivariant section stabilizer fixed fiber descent integral gluing obstruction')]
def build():
 head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip();assert head==BASELINE
 paths=['AGENTS.md','SETUP.md','benchmark-halo-protocol.md','corpus-observatory.md',
  'atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md','search-manual.md','search-current.json',
  'global-relation-complex-roadmap.md','theory309.md','theory309-closure.json','theory309-successor-seed.md',
  'theory309-conditioned-halo.json','theory309-integral.md','theory309-metric.md','theory309-prym.md',
  'theory299-hodge.md','theory301-hodge.md','theory303-hodge.md','theory310-plan.md',
  'apoly/theory310_baseline.py']+list(CURRENT.values())
 install('theory310-baseline.json',json_data({'schema':'Theory310Baseline-v1','commit':head,'current_data':CURRENT,
  'first_work':40154,'inherited_hard_obligations':15,'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
  'corpus_gate':'closed until fresh blind freeze','automatic_promotions':0}))
 install('theory310-search-questions.json',json_data({'schema':'Theory310FrozenQuestions-v1','baseline_commit':head,
  'configuration':CURRENT,'backend':'theory309_live_search_current','questions':[{'id':k,'text':v} for k,v in QUESTIONS],
  'arms':['metadata','reviewed_roles'],'per_arm_limit':2,'maximum_source_contacts':20,'new_campaign_results_visible':False,
  'first_origin':'reviewed predecessor frontier and user-approved Hodge priority; no search discovery credit','automatic_promotions':0}))
 print('Pinned310 baseline and5 questions')
if __name__=='__main__':build()
