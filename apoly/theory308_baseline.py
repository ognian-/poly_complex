"""Freeze second autonomous continuation before outcomes."""
import subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory307_live_search_current import CURRENT
BASELINE='bb98b7ce939f06e44336e30786961497075bd31a'
QUESTIONS=[
 ('Chow-graph','Fourier character Chow graph projector stack line torsion theorem square'),
 ('native-chain','K7 incidence spring coupling native CW attaching chain filler boundary'),
 ('carry-extension','binary code sign carry radical coset extension equivariant splitting'),
 ('sixfold-reopening','actual sixfold algebraic cycles mixed intersection correspondence native comparison')]
def build():
    head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip();assert head==BASELINE
    paths=['AGENTS.md','SETUP.md','benchmark-halo-protocol.md','corpus-observatory.md','atlas-trajectory-synthesis-protocol.md',
      'mechanism-discovery-protocol.md','search-manual.md','search-current.json','global-relation-complex-roadmap.md',
      'theory307.md','theory307-closure.json','theory307-successor-seed.md','theory307-conditioned-halo.json',
      'theory307-prym.md','theory307-integral.md','theory307-metric.md','theory308-plan.md','apoly/theory308_baseline.py']+list(CURRENT.values())
    install('theory308-baseline.json',json_data({'schema':'Theory308Baseline-v1','commit':head,'current_data':CURRENT,
      'first_work':40112,'inherited_hard_obligations':15,'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
      'corpus_gate':'closed until fresh blind freeze','campaign_position':'second and final','automatic_promotions':0}))
    install('theory308-search-questions.json',json_data({'schema':'Theory308FrozenQuestions-v1','baseline_commit':head,
      'configuration':CURRENT,'backend':'theory307_live_search_current','questions':[{'id':k,'text':v} for k,v in QUESTIONS],
      'arms':['metadata','reviewed_roles'],'per_arm_limit':2,'maximum_source_contacts':16,'new_campaign_results_visible':False,
      'first_origin':'reviewed predecessor frontier; no search first-origin credit','automatic_promotions':0}))
    print('Pinned Theory308 baseline and four questions')
if __name__=='__main__':build()
