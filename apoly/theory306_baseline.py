"""Pin the extended campaign and questions, keeping early-origin disclosures."""
import subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory305_live_search_current import CURRENT

QUESTIONS=[
 ('norm-fold','quadratic radical fold integral lattice coset minimum norm certificate native automorphism'),
 ('component-pairing','algebraic cycle regular embedding excess intersection integral component pairing Chow'),
 ('Prym-boundary','nodal compactified Prym inertia flat smooth total family full support endoscopy'),
 ('noisy-existence','correlated noisy response interval native model witness rational feasibility'),
 ('spectral-cancellation','Schur boundary observed pencil cancelled pole hidden mode metric refinement composition'),
 ('rational-native','noncommutative Ore univariate rational coefficient prefix localization inverse curvature'),
 ('ordered-comparison','Heisenberg integral group cochain Massey cup square automorphism naturality'),
 ('constraint-complex','configuration variation constraint syzygy second order obstruction tangent cokernel'),
 ('EML-metric','EML compiled constraint Jacobian Hessian jet guarded implicit root branch'),
 ('module-deformation','finite von Neumann module projection trace dimension deformation complex metric')]

def build():
    head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    assert head=='7167b0488ef73250facf822c724368dd04055ffe'
    paths=['AGENTS.md','SETUP.md','benchmark-halo-protocol.md','corpus-observatory.md',
      'atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
      'search-manual.md','search-current.json','global-relation-complex-roadmap.md',
      'theory305.md','theory305-successor-seed.md','theory305-closure.json',
      'theory305-conditioned-halo.json','theory305-obligation-transitions.json',
      'theory299-metric.md','theory299-review-operators.md','theory300-metric.md',
      'theory306-plan.md','apoly/theory306_baseline.py']+list(CURRENT.values())
    pin=lambda p:{'path':p,'sha256':file_sha(ROOT/p)}
    install('theory306-baseline.json',json_data({'schema':'Theory306Baseline-v1',
      'commit':head,'current_data':CURRENT,'first_work':40054,'inherited_hard_obligations':15,
      'pins':[pin(p) for p in paths],'fresh_blind_status':'running before mirror intake',
      'corpus_gate':'closed until blind packet freezes','automatic_promotions':0}))
    install('theory306-search-questions.json',json_data({'schema':'Theory306FrozenQuestions-v1',
      'baseline_commit':head,'configuration':CURRENT,'backend':'theory305_live_search_current',
      'questions':[{'id':k,'text':v} for k,v in QUESTIONS],
      'arms':['metadata','reviewed_roles'],'per_arm_limit':3,'maximum_source_contacts':60,
      'new_campaign_results_visible':False,
      'first_origin':'predecessor residuals and user metric extension; not independent blind questions',
      'chronology_note':'Attackers proposed an intersection strategy and a shared rational witness strategy before this freeze; neither was validated. Search will not receive first-origin credit for those ideas.',
      'automatic_promotions':0}))
    print('Pinned Theory306 and ten questions')

if __name__=='__main__':build()
