"""Main-only final scoped adjudication pins, after independent correction."""
from theory257_adjudication import ROOT,install,json_data,file_sha
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    proofs=['hodge','mellin','work2','solid','circulation','coherence','spectral','ac','native',
       'conditioned-halo','corpus','policy','formal','main-integration']
    reviews=['hodge','algebra','circulation','search','publication']
    code=['hodge','mellin','work2','solid','circulation','coherence','ac','native','live_search_current']
    install('theory294-review-root.json',json_data({'schema':'Theory294MainAdjudication-v1',
      'baseline':pin('theory294-baseline.json'),'automatic_promotions':0,
      'proofs':[pin('theory294-'+p+'.md') for p in proofs],
      'implementations':[pin('apoly/theory294_'+p+'.py') for p in code],
      'independent_reviews':[pin('theory294-review-'+p+'.json') for p in reviews],
      'publication_spec':pin('theory294-publication-spec.json'),
      'mathematical_verdict':'accept exactly the stated receiver-local proofs and constructions with all retained residuals',
      'main_specific_checks':['actual invariant projector on both octic parameters',
       'regular tensor blocks, exact gauge and rational marked germ case distinction',
       'old producer minors do not obstruct all cycles',
       'actual calibration inverse and unprojected period-kernel ambiguity',
       'rotation phase, normalized Schwarzian and Gamma collision sign',
       'external cubical faces, parity and nonassertion of W nonzero',
       'left-field independence versus full-native-unit association',
       'reducing-subspace heat and coupled versus invisible spectral residuals',
       'compatible lifted1-skeleton needed for relative2cell pasting',
       'fifth finite comparison not all-length enrichment or strict ETP',
       'fixed-cost AC no gain, supplied search no automatic binding',
       'historical contracts retained, new dependency/import/parser guards corrected'],
      'development_receipts':['theory294-native-probes.json','theory294-native-probes-v2.json',
         'theory294-search-performance.json','theory294-search-performance-v2.json'],
      'final_probes':pin('theory294-native-probes-final.json'),
      'final_performance':pin('theory294-search-performance-final.json'),
      'source_scope':'selected primary theorem hypotheses and pinned mirror passages, not whole-paper certification',
      'formal_scope':'four algebraic kernels; native geometry and analysis not Lean formalized',
      'global_benchmark_completions':0,'source_record_bindings':0,
      'discovery_origin':'manual+exact+literature with reviewed authored search mechanisms; no blind-ranking novelty claim'}))
    print('PASS final main adjudication')
if __name__=='__main__':build()
