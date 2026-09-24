"""Bounded whole-index queries; does not open the sealed benchmark key."""
from theory253_global_index import GlobalMechanismIndex
from theory257_search import ATLAS,GRAMMAR,COORDS,PARENT_LIBRARY
from theory257_adjudication import ROOT,install,json_data,file_sha

def run():
    # Semantic sort guesses from the public questions, not hidden gold IDs.
    pairs=[('RationalFermatCharacterOrbit','RationalCH2Cycle'),
           ('FirstIVHSKernel','NonsplitRelativeCycle'),
           ('CupCapCorrectionSubspaces','ResidualTransitionQuiver'),
           ('ParameterizedCorrectionSpace','SameObjectComparison'),
           ('PointwiseApartmentKernel','ActionStableOverlap'),
           ('KernelStableOverlap','NormalizerEquivariantChainMap'),
           ('FiniteFreeCompleteModules','DerivedTensorLimitComparison'),
           ('InfiniteProductModule','CompletedOrdinaryTensorComparison')]
    index=GlobalMechanismIndex(ROOT,atlas_manifest=ATLAS,grammar_manifest=GRAMMAR,
        coordinate_meta=COORDS,reviewed_library=PARENT_LIBRARY)
    try:
        rows=[]
        for i,(source,target) in enumerate(pairs,1):
            result=index.bidirectional_questions(source_sort=source,target_sort=target,limit=12,alias_budget=2)
            rows.append({'query_id':f'T257-BQ{i:02}','source_sort_guess':source,'target_sort_guess':target,'result':result})
        packet={'schema':'Theory257BlindRetrieval-v1','queries':rows,'coverage':index.coverage(),
          'public_deck_sha256':file_sha(ROOT/'theory257-blind-queries.json'),
          'blind_key_opened':False,'bounds':{'grammar_hops':2,'alias_budget_each_side':2,'review_cap_per_case':2,'proposal_cap':12},
          'automatic_promotions':0,'authority':'bounded typed retrieval; semantic sort guesses are not verified aliases'}
        install('adjudication/theory257/blind-retrieval-v1.json',json_data(packet))
        print([(r['query_id'],len(r['result']['cards'])) for r in rows])
    finally:index.atlas.connection.close()

if __name__=='__main__':run()
