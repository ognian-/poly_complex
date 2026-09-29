"""Freeze the Theory317 baseline, source questions and prospective interfaces."""
import json, subprocess
from theory257_adjudication import ROOT, install, json_data, file_sha

def pin(p): return {'path':p,'sha256':file_sha(ROOT/p)}
def main():
    head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    assert head.startswith('f353c86b9'),head
    cfg=json.loads((ROOT/'search-current.json').read_text())
    paths=['AGENTS.md','SETUP.md','benchmark-halo-protocol.md','corpus-observatory.md',
      'atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
      'theory316-closure.json','theory316-successor-seed.md','theory316-conditioned-halo.json',
      'theory317-plan.md','search-current.json','search-manual.md']+list(cfg['data'].values())
    install('theory317-baseline.json',json_data({'schema':'Theory317Baseline-v1',
      'commit':head,'pins':[pin(p) for p in paths],'automatic_promotions':0}))
    questions=[('C','holomorphic chart overlap cocycle Hermitian metric face restriction refinement'),
      ('H','Galois cycle descent quotient resolution degree field normalization character'),
      ('W','transverse three face Thom cap supported homotopy relative chain'),
      ('F','projective bundle rational filtered de Rham Dolbeault formality comparison'),
      ('M','iterated integer Schur complement congruence lattice eliminated minimum'),
      ('S','weighted trace spectral density determinant nonlinear repair uniformity'),
      ('N','corner bimodule balanced composition multiplication trace dimension'),
      ('O','local invariant primitive overlap period cocycle global exactness')]
    install('theory317-search-questions.json',json_data({'schema':'Theory317FrozenQueries-v1',
      'configuration':cfg['data'],'arms':['metadata','reviewed_roles'],'per_arm_limit':4,
      'review_reservations':64,'questions':[{'id':i,'text':t} for i,t in questions],
      'chronology':'before Theory317 mathematical receiver construction',
      'receiver_axes':['coefficient','carrier','variance','operator_domain','realization'],
      'sketch_depth':3,'independent_holes_limit':2,'calls_per_family_all_stages':64,
      'receiver_probe_limit':8,'automatic_promotions':0}))
    inquiries=[
      {'id':'chart-fold','given':['LocalGeometricCharts','OverlapCocycle','LocalProjections'],
       'wanted':'GlobalProjection','missing_question':'Which transport and regularity conditions are necessary and sufficient?',
       'axes':{'coefficient':'C','carrier':'specified-complex-atlas','variance':'endomorphism','operator_domain':'local-bundle','realization':'geometric'}},
      {'id':'weighted-repair','given':['LocalLawGap','PointwiseNeighborhood','MeasurableWeight'],
       'wanted':'GlobalIntegratedRepair','missing_question':'Which weight condition survives all local perturbations?',
       'axes':{'coefficient':'R','carrier':'central-tracial-octonion-field','variance':'law-defect','operator_domain':'L2','realization':'measured'}},
      {'id':'primitive-glue','given':['LocalClosedForms','LocalPrimitives','OverlapRestrictions'],
       'wanted':'GlobalPrimitive','missing_question':'Does the overlap residual have a compatible zero-cochain filler?',
       'axes':{'coefficient':'C','carrier':'specified-complex-atlas','variance':'restriction','operator_domain':'holomorphic-forms','realization':'geometric'}},
      {'id':'integer-elimination','given':['PositiveIntegralForm','EliminationOrder','EmbeddedLattice'],
       'wanted':'ExactIntegralReducedMinimum','missing_question':'What must be retained for joint and staged elimination to agree?',
       'axes':{'coefficient':'Z','carrier':'native-three-state-lattice','variance':'minimization','operator_domain':'integer-vectors','realization':'literal'}}]
    install('theory317-prospective-questions.json',json_data({'schema':'Theory317Prospective-v1',
      'baseline':pin('theory317-baseline.json'),'families':inquiries,
      'complete_executable_AST':False,'status':'pre-proof semantic questions, not invented verified adapters',
      'automatic_promotions':0}))
if __name__=='__main__':main()
