"""Pin the prospective Theory316 questions before receiver development."""
import json
import subprocess
from theory257_adjudication import ROOT, install, json_data, file_sha

QUESTIONS = [
 ('W', 'three face cap homotopy coherence triple overlap totalization'),
 ('H', 'Galois descent cycle generators common field isogeny normalization'),
 ('T', 'filtered contraction nonzero differential endpoint relative path transfer'),
 ('M', 'unimodular lattice Schur complement congruence minimum'),
 ('R', 'multiplicative coisometry octonion automorphism nonlinear repair'),
 ('S', 'measurable law spectrum trace corner correspondence spectral gap'),
 ('O', 'quotient differential closed invariant logarithmic residue descent'),
 ('C', 'completion tower trace spectral measure finite free comparison')]

def build():
    config=json.loads((ROOT/'search-current.json').read_text())
    paths=['AGENTS.md','SETUP.md','benchmark-halo-protocol.md','corpus-observatory.md',
      'atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
      'search-manual.md','search-current.json','global-relation-complex-roadmap.md',
      'theory315-successor-seed.md','theory315-closure.json',
      'theory315-runtime-dependencies.json','theory315-conditioned-halo.json',
      'theory315-policy.json','theory316-plan.md','apoly/theory316_baseline.py',
      *config['data'].values()]
    install('theory316-baseline.json',json_data({'schema':'Theory316Baseline-v1',
      'commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
      'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
      'current_config':config,'first_work':40320,'last_work':40359,
      'inherited_hard_obligations':15,'automatic_promotions':0}))
    install('theory316-search-questions.json',json_data({'schema':'Theory316FrozenQueries-v1',
      'configuration':config['data'],'per_arm_limit':4,
      'questions':[{'id':k,'text':v} for k,v in QUESTIONS],
      'arms':['metadata','reviewed_roles'],'review_reservations':64,
      'sketch_family_limit':4,'sketch_depth':3,'independent_holes_limit':2,
      'constructor_calls_per_family':64,'receiver_probe_limit':8,
      'chronology':'frozen before Theory316 receiver development',
      'automatic_promotions':0}))
    install('theory316-prospective-questions.json',json_data({
      'schema':'Theory316Prospective-v1','questions':[
       {'id':'multiplicative-fold','input_sort':'OctonionicFoldInput',
        'required_input':'literal rational block maps, real coefficient guard, unit/product checks',
        'goal':'classify multiplicative coisometry or exhibit exact law residual',
        'output_sort':'NativeMultiplicativeFoldAnalysis'},
       {'id':'lattice-transport','input_sort':'IntegralLatticeTransportInput',
        'required_input':'literal unimodular basis matrix, primitive port, boundary integer',
        'goal':'transport the integral minimum and all minimizers without lattice loss',
        'output_sort':'NativeIntegralLatticeTransport'}],
      'origin':'manual prospective mathematical questions, not already executable ASTs',
      'automatic_promotions':0}))
    print('PASS baseline and fixed prospective budgets')

if __name__=='__main__':build()
