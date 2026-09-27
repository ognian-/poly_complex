"""Main adjudication receipts, after cross-review and written integration."""
import json
from theory257_adjudication import ROOT, install, json_data, file_sha

def pin(p): return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    install('theory292-coherence-assembly.json',json_data({
        'schema':'Theory292ActualImageAssembly-v1',
        'proof':pin('theory292-coherence-assembly.md'),
        'actual_geometry':pin('theory292-hodge.md'),
        'actual_matrix':pin('theory292-hodge.json'),
        'very_general_corollary':pin('theory292-hodge-corollary.md'),
        'plane_rank':2,'complement_rank':22,'denominator_in_displayed_formula':32,
        'minimal_denominator_claimed':False,'integral_saturation_claimed':False,
        'rational_Betti_membership_from_deRham_coordinates':False,
        'old_T284_E11_native_producer':False,'automatic_promotions':0}))
    proofs=['hodge','hodge-corollary','native-cycles','solid','work2','coherence','etp',
        'mellin','spectral','ac','ac-cost-clarification','native','coherence-assembly',
        'conditioned-halo','corpus','policy','formal','main-integration']
    reviews=['native','hodge','aux','publication']
    code=['hodge','hodge_cycles','solid','work2','coherence','etp','mellin','spectral','ac','native']
    install('theory292-review-root.json',json_data({
        'schema':'Theory292MainAdjudication-v1','automatic_promotions':0,
        'baseline':pin('theory292-baseline.json'),
        'proofs':[pin('theory292-'+p+'.md') for p in proofs],
        'implementations':[pin('apoly/theory292_'+p+'.py') for p in code],
        'independent_reviews':[pin('theory292-review-'+r+'.json') for r in reviews],
        'publication_spec':pin('theory292-publication-spec.json'),
        'mathematical_verdict':'accept stated scoped proofs and constructions, with all named residuals',
        'source_scope':'primary residue filtration, CI class, shifted transfer, and smooth-C Gersten comparison; no whole-paper certification',
        'main_specific_checks':['actual geometric involution and Gram projector',
          'weight-range argument removes analytic gauge only in this limiting frame',
          'Betti reality differs from conjugating rational functions of T',
          'countable-section proof of very-general e-sector theorem',
          'complete tame vector and anticanonical equality only after tensor(-1)',
          'native versus receiver ideal layers and topology distinction',
          'scaled Mellin decay and residue normalization',
          'comparison arity and bar length versus strict ETP law'],
        'review_corrections':['Float rejection for exact spectral/native chain inputs',
          'event-weighted AC tariffs, not primitive RAM cost',
          'actual Hodge subbundle input and maximality guard',
          'complex limiting and mixed-field coordinate scopes'],
        'global_benchmark_completions':0,'source_record_bindings':0,
        'deep_Lean_formalization':False,'discovery_origin':'manual+exact+literature, with authored search capability probes'}))
    print('PASS main integration and own-image receipt')
if __name__=='__main__': build()
