"""Specified finite Hodge complex: filling changes spectrum, folding loses torsion.

All incidence and inner products are supplied here, not inferred from atlas
metadata. The proof is in theory344-cross.md; no Abel or tracial cast.
"""
from copy import deepcopy
from functools import lru_cache
from math import comb
import theory344_overlap as geo
from theory316_services import literal

BASELINE=geo.BASELINE
FOUNDATION=geo.FOUNDATION
SCHEMA='Theory344FiniteHodgeInput-v1'
INPUT_SORT='ActualFiniteCongruenceHodgeInput'
OUTPUT_SORT='NativeFiniteHodgeAndFoldDiagnostic'
MODES=('filled-Hodge-spectrum','integral-fold','cochain-descent')


@lru_cache(None)
def spectrum():
    from sage.all import ZZ, matrix
    d0=matrix(ZZ,81,324)
    d1=matrix(ZZ,324,486)
    for e in range(324):
        for v,c in geo.graph_boundary({e:1}).items():d0[v,e]=c
    for s in range(486):
        for e,c in geo.square_boundary(s).items():d1[e,s]=c
    if d0*d1!=0:raise ArithmeticError('signed boundary square')
    L0=d0*d0.transpose();G1=d0.transpose()*d0;L1=G1+d1*d1.transpose()
    profile0={3*r:comb(4,r)*2**r for r in range(5)}
    profileG={0:244,**{3*r:profile0[3*r] for r in range(1,5)}}
    profile1={3*r:4*profile0[3*r] for r in range(5)}
    z=L0.charpoly().parent().gen()
    for L,p in ((L0,profile0),(G1,profileG),(L1,profile1)):
        expected=__import__('functools').reduce(lambda a,kv:a*(z-kv[0])**kv[1],p.items(),z.parent()(1))
        if L.charpoly()!=expected:raise ArithmeticError('independent exact integer characteristic polynomial')
    return dict(vertex_spectrum={str(k):v for k,v in profile0.items()},
        graph_one_spectrum={str(k):v for k,v in profileG.items()},
        filled_one_spectrum={str(k):v for k,v in profile1.items()},
        zero_multiplicities=[244,4],smallest_positive_eigenvalue_before=3,
        smallest_positive_eigenvalue_after=3,kernel_directions_removed=240,
        exact_characteristic_polynomials_verified=3,
        unit_cell_inner_products_explicit=True,atlas_incidence_used_as_Laplacian=False,
        finite_not_Abel_or_group_von_Neumann=True)


def cochain_descent():
    winding=[]
    for i in range(4):
        a={e:int(geo.decode_edge(e)[1]==i and geo.decode_edge(e)[0][i]==2) for e in range(324)}
        delta=[sum(c*a[e] for e,c in geo.square_boundary(s).items()) for s in range(486)]
        if any(delta):raise ArithmeticError('native winding cochain not closed after filling')
        pairings=[sum(c*a[e] for e,c in geo.direction_loop(j).items()) for j in range(4)]
        if pairings!=[int(i==j) for j in range(4)]:raise ArithmeticError('integral dual winding basis')
        winding.append(pairings)
    isolated=[geo.square_boundary(s).get(0,0) for s in range(486)]
    if not any(isolated):raise ArithmeticError('isolated-edge hostile did not obstruct descent')
    return dict(winding_pairing=winding,winding_square_coboundary_zero=True,
        graph_degree_one_cochain_always_closed=True,
        isolated_edge_nonzero_square_coboundaries=sum(bool(v) for v in isolated),
        isolated_edge_descends=False,
        explanation='native2-cell relations constrain former graph cochains; no arbitrary support-preserving fold')


def fold():
    for s in range(486):
        total=[0]*4
        for e,c in geo.square_boundary(s).items():total[geo.decode_edge(e)[1]]+=c
        if any(total):raise ArithmeticError('abelian chain fold boundary')
    matrix=[[3*int(i==j) for j in range(4)] for i in range(4)]
    quotient_cochains=[[int(geo.decode_edge(e)[1]==i) for e in range(324)] for i in range(4)]
    pairing=[[sum(c*row[e] for e,c in geo.direction_loop(j).items()) for j in range(4)] for row in quotient_cochains]
    if pairing!=matrix:raise ArithmeticError('pullback cochain is3times integral winding class')
    return dict(integral_H1_map=matrix,injective_on_completed_H1=True,
        integral_cokernel=[3]*4,rational_rank=4,F3_rank=0,
        quotient_cochain_pullback=pairing,divide_by_three_is_integral=False,
        bare_bouquet_square_fill_topological=False,
        honest_quotient_requires_six_commutator_faces=True)


def fixture(mode='filled-Hodge-spectrum'):
    if type(mode) is not str or mode not in MODES:raise ValueError('literal finite Hodge mode')
    return dict(schema=SCHEMA,input_sort=INPUT_SORT,baseline=BASELINE,foundation=FOUNDATION,
        mode=mode,coefficient='Z chains;Q/R unit-inner-product spectral observer;F3 fold reduction only',
        incidence='actual-(Z3)^4-product-circle-square-complex;81vertices324edges486squares',
        metric='unit-norm-distinct-oriented-cell-basis;L1=d0* d0+d1 d1*',
        fold='addressed-deck-quotient;ordinary-degree-kept;integral-cokernel-not-erased',
        authority='written-Fourier-and-integral-cochain-proof;independent-exact-characteristic-polynomial',
        realization='finite-cell-complex-only;no-projective-tracial-or-global-building-cast',automatic_promotions=0)


def receive_packet(packet):
    literal(packet)
    if type(packet) is not dict:raise ValueError('literal finite Hodge packet')
    expected=fixture(packet.get('mode'))
    if set(packet)!=set(expected) or any(type(packet[k]) is not type(v) or packet[k]!=v for k,v in expected.items()):
        raise ValueError('changed actual incidence/metric/coefficient/native guard')
    f={'filled-Hodge-spectrum':spectrum,'integral-fold':fold,'cochain-descent':cochain_descent}[packet['mode']]
    return dict(accepted=True,analysis=dict(input=deepcopy(packet),result=dict(output_sort=OUTPUT_SORT,
        mode=packet['mode'],construction=deepcopy(f()),benchmark_gate_changed=False,automatic_promotions=0)),automatic_promotions=0)


analyze=execute=receive_packet


def certificate():
    return dict(schema='Theory344FiniteHodgeEvidence-v1',modes={m:receive_packet(fixture(m))['analysis']['result'] for m in MODES},automatic_promotions=0)
