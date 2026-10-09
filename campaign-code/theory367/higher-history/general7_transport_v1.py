"""Transport new literal ruling5 chains to the registered ambient7 receiver.

The finite shuffle-product descriptor emits every full Segre singular map.
Its boundary is checked before expansion using full factor-map equality,
which the signed Eilenberg-Zilber shuffle sends to literal chain equality.
"""
import sys
import json
from pathlib import Path
from math import comb
ROOT=Path.cwd();OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
sys.path.insert(0,str(OUT))
import theory350_geometry as M
import theory352_geometry as W
import theory353_geometry as A
import general5_kernel_seams_v1 as G
import filler_budget_v1 as Budget


def make(powers,after,third,max_simplexes=2000000):
    resource=Budget.guard_seven(powers,after,third,max_simplexes)
    m,n=powers;p,q=after;r,s=third
    first,detail1=G.five_filler(r,p,m)
    second,detail2=G.five_filler(s,q,n)
    first=W._first_factor(first);second=W._first_factor(second)
    K=W.sphere_cycle()
    _,H=A.reduction_terms(powers,after,third)
    terms=((1,first,W.factor_power(K,s*q*n)),(r*p*m,K,second))+H
    expected=A.associativity_terms(powers,after,third)
    actual_bd=A.tensor_dictionary(A.term_boundary(terms))
    expected_dict=A.tensor_dictionary(expected)
    assert actual_bd==expected_dict
    assert not A.tensor_dictionary(A.term_boundary(expected))
    assert A.expanded_count(terms)<=resource['seven_precollection_upper']
    return terms,dict(powers=powers,after_powers=after,third_powers=third,
                      ruling5_details=[detail1,detail2],
                      actual_full_factor_map_boundary=True,
                      formal_product_only=False,
                      expanded7_simplex_count=A.expanded_count(terms),
                      complete6_boundary_key_count=len(expected_dict),
                      preallocation_resource_estimate=resource,
                      actual_integral_seven_shuffle_descriptor=W.encode_terms(terms))


def main():
    rows=[]
    for f,g,h in [([2,2],[2,2],[2,2]),([2,3],[3,2],[2,2]),([1,2],[3,1],[2,3])]:
        terms,row=make(f,g,h);rows.append(row)
        print('actual ambient7',f,g,h,'expanded count',row['expanded7_simplex_count'],'full factor maps PASS',flush=True)
    # This bounded expansion independently checks the all-shuffle boundary
    # on a mixed new fixture with one factor's ruling triple degenerate.
    small_terms,row=make([1,1],[2,1],[2,1])
    expanded=tuple(x for c,a,b in small_terms for x in W._scale(W.shuffle_product(a,b),c))
    expected=tuple(x for c,a,b in A.associativity_terms([1,1],[2,1],[2,1])for x in W._scale(W.shuffle_product(a,b),c))
    assert M.boundary(expanded)==M.chain_dictionary(expected)
    out=dict(schema='Theory367ActualGeneralAmbientSevenFiller-v1',automatic_promotions=0,
             rows=rows,universal_formula='G=G5(r,p,m) × p_(sqn)#K + rpm K × G5(s,q,n) + H',
             proof='dG equals actual registered ambientZ6 by product boundary signs2/5 and unchanged actual353 reduction; no new source theorem cast',
             expanded_bounded_fixture=dict(powers=[1,1],after=[2,1],third=[2,1],simplexes=len(expanded),complete_map_boundary=True),
             whole_nontrivial7_materialized=False,
             arbitrary_positive_degrees_written_scope=True,
             native_Work2_C4_added=0,
             elementary_coherator_universal_theorem_imported=False)
    (OUT/'general7-transport-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':main()
