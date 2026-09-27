"""Main adjudication pins after independent reviews, not automatic theorem promotion."""
from theory257_adjudication import ROOT,install,json_data,file_sha
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    proofs=['hodge','work2','solid','circulation','coherence','mellin','spectral','ac','native',
      'conditioned-halo','corpus','corpus-addendum','policy','formal','main-integration']
    reviews=['hodge','fillers','coherence','aux','publication']
    code=['hodge','work2','solid','circulation','coherence','mellin','spectral','ac','native']
    install('theory293-review-root.json',json_data({'schema':'Theory293MainAdjudication-v1',
      'automatic_promotions':0,'baseline':pin('theory293-baseline.json'),
      'proofs':[pin('theory293-'+p+'.md') for p in proofs],
      'implementations':[pin('apoly/theory293_'+p+'.py') for p in code],
      'independent_reviews':[pin('theory293-review-'+p+'.json') for p in reviews],
      'publication_spec':pin('theory293-publication-spec.json'),
      'mathematical_verdict':'accept stated scoped constructions and proofs with all retained residuals',
      'main_specific_checks':['Betti character idempotents versus de Rham coefficient conjugation',
       'actual regular chart and Fermat-only cycle automorphism','signed volume character and socle Gram',
       'primitive graphs, all vertical face multiplicities and normalized versus raw cubical identity',
       'native quadratic identity before faithful receiver detection','path cover subdivision and fibre-state witness reconstruction',
       'positive trace operator, Mellin sign, Taylor remainder and logarithmic integrability',
       'finite black-box transcript does not supply global hypotheses','fourth map and strict ETP law distinction'],
      'source_scope':'selected primary theorem hypotheses and active source passages only',
      'formal_scope':'three stable algebraic kernels; deep geometry/analysis not Lean formalized',
      'global_benchmark_completions':0,'source_record_bindings':0,
      'discovery_origin':'manual+exact+literature; authored search probes, no blind ranking claim'}))
    print('PASS main integration pins')
if __name__=='__main__':build()
