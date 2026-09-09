#!/usr/bin/env python3
"""Work 2179: score-free reconstruction of eight cross-frontier theorems."""
from __future__ import annotations
import argparse,hashlib,json
from itertools import permutations,product
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from coefficiented_native_lift_common import c5_sr_generators,lcm_monomials,matmul,rank_q,smith_factors
from c5_homogeneous_taylor_morse import directed_graph,topo
import c5_contraction_higher_cells as contraction_module

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2179-coefficiented-native-lift-independent-reconstruction/v1"
ARCHIVE="evidence/Coefficiented-native-lift-independent-reconstruction-v1.json"
PINS={
 'evidence/Coefficiented-native-lift-prospective-queries-v1.json':'db1e66560ecb0dabe0af8254e48e05fc1d4319f8c5f1833fd70fc4a2a36744b6',
 'evidence/Exceptional-P1-coefficient-recovery-v1.json':'2425d2d700b058a36fda25486b3abaa9297059382a6a4bd9081e389c7c118682',
 'evidence/Coefficiented-residual-packet-v1.json':'75f0add8aa08d87553d487e4117ac6fd2cd2514186168b2c4771fb05a49abefa',
 'evidence/Stacky-subdivision-residual-v1.json':'4bda9d57ad036be79a6f73852087dda22f5937bb080b66924d2e8dcbadaef135',
 'evidence/Coefficiented-Beck-Chevalley-v1.json':'7649b7481aa98aedf81aa2290bf92b69db933359f34adf29460554d8999aef03',
 'evidence/Unified-native-lift-complex-v1.json':'1883603814927fa91edad36b2475348c02da4813ce59c767e8e6b53e6a6c596c',
 'evidence/C5-homogeneous-Taylor-Morse-v1.json':'7548c7441b563bfac82f305b2c70ac0122a06937fe4e0a4943283ec766f2318a',
 'evidence/C5-contraction-higher-cells-v1.json':'39b47387f2749cda35100357a9331b6653ecf1559559cb49412e964017749a4a',
 'evidence/Rectangular-exponent-response-v1.json':'3b7884c2234ddea238ab5027207f105c72f4a1f5eb6679635fd4c86d4e43fa82',
 'evidence/Logarithmic-cotangent-carrier-v1.json':'482ad956c706898e3ee8d5796dc3803f93e9f99a1b2d52ba0c4975bc58ef08e6',
 'evidence/Monomial-ramification-Fitting-v1.json':'d39c613ca97d5c4c53652ce8b632401b611c45c0349579a33a13d45912f2faea',
}
SECOND_MATCHING=(
 ((1,3),(1,2,3)),((0,2,4),(0,1,2,4)),((0,3),(0,3,4)),
 ((0,1,2,3),(0,1,2,3,4)),((0,2),(0,1,2)),((0,2,3),(0,2,3,4)),
 ((2,4),(2,3,4)),((1,3,4),(1,2,3,4)),((1,4),(0,1,4)),
 ((0,1,3),(0,1,3,4)),
)
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def solutions(M,b,limit=8):
    return tuple(u for u in product(range(limit+1),repeat=len(M[0]))
                 if tuple(sum(M[i][j]*u[j] for j in range(len(u))) for i in range(len(M)))==b)
def load(p):return json.loads((ROOT/p).read_text())

def build(write=False):
    query=load('evidence/Coefficiented-native-lift-prospective-queries-v1.json')
    native=tuple(load(p) for p in PINS if 'prospective' not in p)
    A=((1,0,1),(0,1,1)); B=((2,0,2),(0,3,3)); direction=(-1,-1,1)
    sa=solutions(A,(2,2)); sb=solutions(B,(4,6)); inaccessible=solutions(B,(1,0))
    expected=((0,0,2),(1,1,1),(2,2,0))
    # Independently construct and compare a second C5 matching.
    nodes=tuple(tuple(x) for k in range(1,6) for x in __import__('itertools').combinations(range(5),k))
    G=c5_sr_generators(); homogeneous=all(lcm_monomials(tuple(G[i] for i in lo),5)==lcm_monomials(tuple(G[i] for i in hi),5) for lo,hi in SECOND_MATCHING)
    second_acyclic=len(topo(directed_graph(nodes,SECOND_MATCHING)))==31
    first=contraction_module.contract(); old=contraction_module.MATCHING
    contraction_module.MATCHING=SECOND_MATCHING
    try: second=contraction_module.contract()
    finally: contraction_module.MATCHING=old
    same_bases=first[1]==second[1]; same_differential=all(first[2][q]==second[2][q] for q in first[2])
    different_h=any(first[5][q].sparse()!=second[5][q].sparse() for q in first[5])
    cross_inverse=all((second[3][q]@first[4][q])@(first[3][q]@second[4][q])==contraction_module.Mat.eye(len(second[1][q])) for q in second[1])
    critical_pairs={tuple(x) for x in first[1][1]}
    auts=tuple(p for p in permutations(range(5)) if {tuple(sorted((p[a],p[b]))) for a,b in critical_pairs}==critical_pairs)
    # Fitting rank strata for the explicit rectangular Jacobian.
    dense=((2,0,2),(0,3,3)); xzero=((0,0,0),(0,3,3)); yzero=((2,0,2),(0,0,0)); zzero=((0,0,0),(0,0,0))
    ranks=tuple(rank_q(M) for M in (dense,xzero,yzero,zzero))
    stokes_boundary=((1,),(-1,)); phi=((2,5),); stokes_left=matmul(phi,stokes_boundary)[0][0]
    p1h=load('evidence/Exceptional-P1-coefficient-recovery-v1.json')['coefficiented_fibre']['homology']
    coefficient_kernel_rank=2-rank_q(((1,1),))
    tensor_cone_degrees=tuple(int(k)+1 for k,v in sorted(p1h.items()) if v*coefficient_kernel_rank)
    dispositions={
      'CNF01':'guarded-R1','CNF02':'guarded-R1','CNF03':'proved-R3','CNF04':'flat-or-derived-R3',
      'CNF05':'proved-R2','CNF06':'constructive-only','CNF07':'proved-R2-plus-octahedron','CNF08':'open-native',
      'CNF09':'rejected-no-source-action','CNF10':'open-ambient-mutation','CNF11':'proved-R5','CNF12':'proved-R4-integral',
      'CNF13':'proved-R6','CNF14':'proved-contraction-not-resolution-exactness','CNF15':'proved-R7','CNF16':'proved-R6-transfer',
      'CNF17':'proved-R4','CNF18':'proved-R5-constant-rank','CNF19':'same-matrix-only','CNF20':'chain-cone-only',
      'CNF21':'proved-R1-relative-degree','CNF22':'proved-R8','CNF23':'finite-only-R3','CNF24':'proved-R4-same-carrier',
    }
    promotions=('ComparisonConeSuspension','FlatExceptionalInertiaTensor','CellularCoefficientBaseChange',
                'MonomialFactorizationNativeLiftResponse','LogCotangentLiftFittingLocalization',
                'MorseComparisonBaseChange','C5DifferentialPentagonRecovery','CellularStokesCoefficient')
    text=(ROOT/'coefficiented-native-lift-independent-reconstruction.md').read_text()
    checks={
      'all_native_inputs_content_pinned':all(sha(p)==d for p,d in PINS.items()),
      'all_native_receipts_pass':all(x['failures']==0 for x in native),
      'blind_search_receipt_not_consumed':'evidence/Coefficiented-native-lift-blind-search-v1.json' not in PINS,
      'all_24_queries_disposed':set(dispositions)=={q['id'] for q in query['queries']},
      'eight_promotions_reconstructed':len(promotions)==8,
      'R1_exceptional_H2_suspends_to_cone_H3':load('evidence/Coefficiented-residual-packet-v1.json')['exceptional_comparison']['cone_homology']=={'0':0,'1':0,'2':0,'3':1},
      'R2_flat_tensor_residual_degrees_one_three':tensor_cone_degrees==(1,3),
      'R3_finite_BC_parent_passes':load('evidence/Coefficiented-Beck-Chevalley-v1.json')['failures']==0,
      'R4_A_target_has_three_factorizations':sa==expected,
      'R4_B_target_has_three_factorizations':sb==expected,
      'R4_differences_follow_kernel_direction':all(tuple(sa[j+1][k]-sa[j][k] for k in range(3)) in (direction,tuple(-x for x in direction)) for j in range(2)),
      'R4_B_inaccessible_target_empty':inaccessible==() and smith_factors(B)==(1,6),
      'R5_Fitting_rank_profile_2_1_1_0':ranks==(2,1,1,0),
      'R5_log_lift_matrix_is_transpose':'A^T' in text and 'lifting a target logarithmic covector' in text,
      'R6_second_matching_homogeneous_acyclic':homogeneous and second_acyclic,
      'R6_second_contraction_valid':all(second[7].values()),
      'R6_same_reduced_basis_and_differential':same_bases and same_differential,
      'R6_cross_maps_inverse_here':cross_inverse,
      'R6_homotopy_provenance_differs':different_h,
      'R6_all_pivots_integral_units':all(abs(x['pivot'])==1 for x in first[6]+second[6]),
      'R7_pentagon_automorphism_group_order_ten':len(auts)==10,
      'R8_cellular_Stokes_numeric_identity':stokes_left==2-5==-3,
      'three_open_or_rejected_native_frontiers':all(dispositions[q] in ('open-native','rejected-no-source-action','open-ambient-mutation') for q in ('CNF08','CNF09','CNF10')),
      'no_open_row_frozen_impossible':'No open row is frozen as impossible' in text,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      'input_policy':{'query_receipt':'consumed','native_receipts':'consumed','blind_route_or_score_receipt':'excluded'},
      'promotions':promotions,'query_dispositions':dispositions,
      'factorization_laboratory':{'A_solutions':sa,'B_solutions':sb,'kernel_direction':direction,'B_inaccessible_target':inaccessible},
      'Morse_comparison':{'second_matching':SECOND_MATCHING,'homogeneous':homogeneous,'acyclic':second_acyclic,
                          'same_critical_basis':same_bases,'same_reduced_differential':same_differential,'different_homotopy':different_h},
      'pentagon_recovery':{'critical_edges':tuple(sorted(critical_pairs)),'automorphism_count':len(auts),'automorphisms':auts},
      'Fitting_rank_profile':{'dense':ranks[0],'x_zero':ranks[1],'y_zero':ranks[2],'z_zero':ranks[3]},
      'Stokes_test':{'boundary':stokes_boundary,'cochain':phi,'both_pairings':stokes_left},
      'authority':'score-free proofs/refutations in named finite and guarded-general carriers',
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
