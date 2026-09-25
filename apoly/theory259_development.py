"""Declared development cases; never consumes the sealed Theory259 deck."""
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory259_routing import FusedSearch
from theory259_receivers import native_cases
from test_theory259_incidence import diamond,rewrite

def cases():
    _,native=native_cases()
    bykind={x['kind']:x['payload'] for x in native}
    questions={
      'rational_affine_fibre':'Find the rational affine image fibre of this linear matrix equation over Q.',
      'integral_affine_lift':'Find integer lifts through the integral matrix and identify the divisibility obstruction.',
      'graph_modular_homology':'Compute graph cohomology modulo four using the spanning forest and cycle edges.',
      'signed_bicomplex_totalization':'Build the signed cochain totalization of commuting horizontal and vertical differentials.',
      'finite_action_groupoid':'Retain the group action orbit stabilizers and all isotropy in a finite groupoid.',
      'action_groupoid_comparison':'Compare a supplied action groupoid functor for equivalence and full faithfulness.',
      'exterior_degree':'Does an exterior algebra on zero generators have any nonzero positive degree wedge?',
      'incidence_fold':'Fold a finite poset partition while preserving zeta and Mobius inverse transforms.',
      'partial_trace_chains':'Construct cubical chains from independent labels of a commuting partial action.',
      'monic_graph_dpo':'Compute the double pushout graph rewriting complement with a retained boundary.'}
    bykind.update(incidence_fold=diamond(),monic_graph_dpo=rewrite(),partial_trace_chains={
       'states':2,'actions':[[0,1],[1,None]],'independent':[[0,1]],'max_cells':20})
    return [{'kind':k,'question':q,'payload':bykind[k]} for k,q in questions.items()]

def build():
    s=FusedSearch();out=[]
    try:
        for case in cases():
            run=s.query(case['question'])
            s.parent.lowerer.verify_packet(run['baseline']['interpretations'])
            chosen=next((x['card'] for x in run['fused']['portfolio']
              if x['view']=='receiver_plans' and x['card']['native_kind']==case['kind']),None)
            if chosen is None:raise AssertionError('development target missed '+case['kind'])
            receipt=s.instantiate_fused(run,chosen['id'],case['payload'],reviewer='Theory259 main development',
               evidence='Explicit development input, not held-out performance or inferred atlas binding.')
            assert receipt['feedback']['state']['budgets']['manual_review_cards']==4
            out.append({**case,'selected_four':[{'view':x['view'],'id':x['card']['id'],
              'native_kind':x['card'].get('native_kind')} for x in run['fused']['portfolio']],
              'execution':receipt})
        sources=['apoly/theory259_development.py','apoly/theory259_routing.py',
          'apoly/theory259_incidence.py','apoly/theory259_receivers.py','apoly/test_theory259_incidence.py']
        packet={'schema':'Theory259Development-v2','sources':{p:file_sha(ROOT/p) for p in sources},
          'cases':out,'heldout_read':False,'automatic_promotions':0,
          'authority':'development-only actual supplied-input checks; no performance generalization'}
        install('adjudication/theory259/development-v2.json',json_data(packet))
        print({'development_constructed_or_obstructed':len(out),'review_cap':4})
    finally:s.close()

if __name__=='__main__':build()
