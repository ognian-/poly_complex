"""Main-only authority boundary and exact current review pins."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
def build():
    paths=['theory291-main-integration.md','theory291-hodge.md','theory291-native-cycles.md',
      'theory291-solid.md','theory291-work2.md','theory291-coherence.md','theory291-coherence-assembly.md',
      'theory291-etp.md','theory291-mellin.md','theory291-spectral.md','theory291-ac.md',
      'theory291-native.md','theory291-corpus.json','theory291-policy.json',
      'apoly/theory291_native.py','apoly/theory291_ac.py','env-lean/EnvLean/Theory291Core.lean']
    reviews=[f'theory291-review-{s}.json' for s in ['hodge','solid-work2','aux-native','services']]
    data={'schema':'Theory291MainReview-v1','automatic_promotions':0,
      'verdict':'admit scoped written results after independent review; no broad benchmark discharge',
      'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths+reviews],
      'source_inputs':[
        {'source':'1812.03964v5','scope':'CI class/period/intersection formulas; root read original intro.tex and s4.tex',
         'orientation':'inherited Omega=-standard; corrected adapter mandatory'},
        {'source':'NIST DLMF1.2.8','scope':'5.7.E3,5.12.E1,5.4.E4 checked2026-09-27',
         'local_proof':'relative-shift residue and uniform analytic contour bound'},
        {'source':'ordinary Weil reciprocity','scope':'norm product on proper normalized curve; disjoint boundary divisors',
         'source_contact':'https://stacks.math.columbia.edu/tag/02PW'}],
      'admitted':['rank2 rational algebraic cycle plane on actual cover','full24 normalized monodromy',
        'ordinary native all-order ideal separation','integral Work2 hexagon obstruction',
        'arity4 and actual gluing','infinite rational AW interpretation','own-image geometric assembly',
        'conditional lazy spectral bound','relative-shift analytic transfer','paid AC no-gain'],
      'corrections':['source-volume sign','missing printed x4^2','per-edge ETP source statuses',
        'true AC construction count includes completed word before failed cache-write charge'],
      'E11':{'actual_new_producer':False,'required':'global transitions and closed Ext/Atiyah cocycles',
        'new_outputs_are_same_receiver':False,'status':'unchanged scoped producer gate; no rank substitution'},
      'claims_not_formalized':['Hodge geometry','native embedding existence','analytic convergence','higher Chow intersection theory'],
      'formal_kernels':['gap_mul','gap_two_triple_zero','detector_separates'],
      'standing_hard_gates_discharged':0,'bulk_review_coverage_added':0}
    install('theory291-review-root.json',json_data(data))
    print('main scoped authority and current pins frozen')
if __name__=='__main__':build()
