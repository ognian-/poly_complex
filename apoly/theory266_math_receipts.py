"""Pin exact pilots separately from geometric and source-foundation proofs."""
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory266_hodge import pilot,isotropic_hostile,join_packet

SOURCES=(
 '../poly-assist/sources/arxiv/1809.05633/source/Limits_and_Singularities_of_Normal_Functions.tex',
 '../poly-assist/sources/arxiv/math-0409116v1/source/AJKLM.tex',
 '../poly-assist/sources/arxiv/1704.04779v2/source/Kelevator082418.tex',
 '../poly-assist/sources/arxiv/2403.08472v3/source/general_solid.tex')

def build():
    install('theory266-coordinate-erratum.json',json_data({
      'schema':'Theory266CoordinateErratum-v1','record_id':'coord-t235-transient-cycle',
      'decision':'rejected-source-interpretation','literal_values':[869,11,79],
      'rejected_axes':['modulus','tail','cycle'],'corrected_axes':['clients','bases','moduli'],
      'corrected_carrier':'base/modulus finite client rectangle, bases2..12, moduli2..80',
      'product_check':11*79==869,'squarefree_modulus_tail_at_most_one':True,
      'source_pins':{p:file_sha(ROOT/p) for p in ('theory235-base-cycle.json',
         'apoly/theory235_base_cycle.py','apoly/theory235_publication.py',
         'theory235-coordinate-delta.json','theory266-coordinate-erratum.md')},
      'historical_evidence_rewritten':False,'automatic_promotions':0}))
    paths=['theory266-hodge.md','theory266-hodge-source-review.md',
           'theory266-hodge-independent-review.md','apoly/theory266_hodge.py',
           'env-lean/EnvLean/Theory266Transport.lean','theory265-hodge.md','theory265-hodge.json']
    install('theory266-hodge.json',json_data({
      'schema':'Theory266HodgeReceivers-v1','baseline':'7f8af1f48d5d5d54c1e6497b3935e9834229eb29',
      'pilots':[pilot(s,k) for s,k in ((2,1),(-3,-4),(0,0))],
      'hostile':isotropic_hostile(),
      'geometric_named_receipts':[join_packet(central_t=t,unit_exponent=k) for t in (-2,2) for k in (-3,0,1)],
      'source_pins':{p:file_sha(ROOT/p) for p in paths+list(SOURCES[:3])},
      'geometric_matrices_computed':False,'linear_formal_theorems':3,
      'central_support_comparison_proved':False,'classical_hodge_proved':False,
      'authority':'exact finite pilots; geometric proof separate; analytic foundations source-scoped; Lean only linear kernels',
      'automatic_promotions':0}))
    install('theory266-corpus.json',json_data({
      'schema':'Theory266CorpusObservatory-v1','blind_packet':{'path':'theory266-blind-halo.json','sha256':file_sha(ROOT/'theory266-blind-halo.json')},
      'mirrored_source_pins':{p:file_sha(ROOT/p) for p in SOURCES},
      'external_source':{'url':'https://www.numdam.org/item/CM_1980__42_1_121_0.pdf',
        'title':'Ziv Ran, Cycles on Fermat hypersurfaces','scope':'section4, primitive join injectivity, smooth same-degree hypersurfaces',
        'digest':None,'digest_limit':'browser did not expose immutable source bytes'},
      'reader_roles':['blind sentinel then exact-source reader','independent solid receiver reader','independent Hodge reviewer','main integrator'],
      'mirror_read_only':True,'redownloads':0,'automatic_promotions':0,
      'decisive_scope_correction':'Sasaki general higher-cycle admissibility applies; its dimension-restricted residue proposition does not at p3,n1,d4.',
      'orthogonal_result':'Explicit Kummer regulator identifies the branch without generalizing the failed dimension guard.',
      'authority':'source foundations plus independently argued receiver-local constructions, not blanket source ingestion'}))

if __name__=='__main__':build()
