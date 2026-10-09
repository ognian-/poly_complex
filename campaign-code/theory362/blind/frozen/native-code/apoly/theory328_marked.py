"""Actual isogeny graph: full Pluecker class and orientation-correct fibre fold."""
from fractions import Fraction as F
from itertools import combinations
from theory327_spectral import determinant
from theory328_compiler import rational


def minors(a, degree):
    return [(list(indices),str(determinant([a[i] for i in indices])))
            for indices in combinations(range(len(a)),degree)]


def fixture():
    return {'receiver':'MarkedCodimensionTwoIsogenyGraph','coefficient':'Q',
            'period_family':'Pi_s=[[2+s,1],[1,2+s]], s>0', 'parameter':'1',
            'isogeny':[[1,2],[2,1]], 'cycle':'graph of the actual holomorphic isogeny',
            'marking':'r1,gamma1,r2,gamma2 in each abelian factor',
            'fold':'imaginary-period tropical quotient with real two-torus fibre',
            'fibre_orientation':'minus r1 wedge r2 relative to base gamma1 wedge gamma2',
            'operator':'p_*(nu_f cap c), nu_f=-dr1 wedge dr2; marked homology degree -2'}


def receive_packet(p):
    f=fixture()
    if type(p) is not dict or set(p)!=set(f):raise ValueError('exact marked graph receiver')
    for k in set(f)-{'parameter'}:
        if p[k]!=f[k]:raise ValueError('actual map, marking, orientation and degree-changing operator required')
    s=rational(p['parameter'])
    if s<=0:raise ValueError('positive supplied Riemann period matrix required')
    M=[[1,2],[2,1]];L=[[F(0)]*4 for _ in range(4)]
    for i in range(2):
        for j in range(2):
            L[2*i][2*j]=L[2*i+1][2*j+1]=F(M[i][j])
    identity=[[F(i==j) for j in range(4)] for i in range(4)]
    graph=identity+L;tropical=[[F(1),F(0)],[F(0),F(1)]]+[[F(x) for x in row] for row in M]
    full=minors(graph,4);trop=minors(tropical,2)
    assert full[0][1]=='1' and full[-1][1]=='9'
    assert trop[0][1]=='1' and trop[-1][1]=='-3'
    return {'schema':'Theory328MarkedGraph-v1','input':p,
            'actual_graph_dimension_complex':2,'ambient_dimension_complex':4,'ordinary_chain_degree':4,
            'graph_H1_matrix':[[str(x) for x in row] for row in graph],
            'full_marked_H4_Pluecker_class':full,'tropical_H2_Pluecker_class':trop,
            'complex_projection_degrees':[1,9],'tropical_projection_degrees':[1,3],
            'ordinary_degree_preserving_H4_pushforward':0,
            'oriented_fibre_integral_H2_class':trop,
            'homology_operator':'p_*(nu_f cap c), not a bare projection or generic canonical homology Gysin',
            'supplied_vertical_cohomology_class':'nu_f=-dr1 wedge dr2, normalized integral over oriented fibre1',
            'cohomology_Gysin_not_bare_degree0_comparison':True,
            'new_nondivisor_class_proved':False,'generic_tropical_Hodge_lift':False,
            'automatic_promotions':0}


def certificate():return {'schema':'Theory328MarkedEvidence-v1','case':receive_packet(fixture()),'automatic_promotions':0}
