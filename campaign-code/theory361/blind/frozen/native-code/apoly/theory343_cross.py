"""Exact source-prompted cross-lineage probes, not general native adapters."""
from copy import deepcopy
from fractions import Fraction as F
from itertools import product
import theory343_overlap as geom
from theory316_services import literal

INPUT_SORT='CrossLineageProbeInput'
OUTPUT_SORT='NativeCrossLineageProbe'
MODES=('congruence-embedding','averaging-separator','positive-moment')

def fixture(mode='congruence-embedding'):
    if mode not in MODES:raise ValueError('named exact cross-lineage probe')
    return dict(schema='Theory343CrossLineageProbe-v1',input_sort=INPUT_SORT,mode=mode,
        baseline='384ff2f444a2b35aecf5aff5aaba4991aaaea181',
        root_scope='literal finite receivers;source-prompted construction,not record-to-port casting',
        coefficient='Z,Q or F3 separately declared by probe,never identified',
        authority='root written proof and exact finite realization;not historical theorem replay',
        automatic_promotions=0)

def graph_embedding():
    axes=(3,3,3,3);model=geom.mesh(axes)
    vertices=list(product(range(3),repeat=4));rows=[];erased_sign_failures=0
    for v in vertices:
        for axis in range(4):
            w=list(v);w[axis]=(w[axis]+1)%3;w=tuple(w)
            a,b=geom.vertex_id(v,axes),geom.vertex_id(w,axes)
            cell=tuple(sorted((a,b)));sign=1 if a<b else -1
            boundary={cell[0]:-sign,cell[1]:sign}
            if boundary!={a:-1,b:1}:raise ArithmeticError('native graph embedding boundary')
            erased_sign_failures+=int(sign==-1)
            rows.append(dict(source=list(v),direction=axis,target=list(w),
                native_edge_index=model['indices'][1][cell],orientation=sign))
    if len({r['native_edge_index'] for r in rows})!=324:raise ArithmeticError('injective native edge map')
    checked=0
    for h in vertices:
        for row in rows:
            v,w=tuple(row['source']),tuple(row['target'])
            vh=tuple((a+b)%3 for a,b in zip(v,h));wh=tuple((a+b)%3 for a,b in zip(w,h))
            a,b=geom.vertex_id(vh,axes),geom.vertex_id(wh,axes)
            cell=tuple(sorted((a,b)));sign=1 if a<b else -1
            if cell not in model['indices'][1] or {cell[0]:-sign,cell[1]:sign}!={a:-1,b:1}:
                raise ArithmeticError('deck equivariant chain embedding')
            # Translate the OLD sorted basis, not the directed edge order.
            translated_old_order=(a,b) if row['orientation']==1 else (b,a)
            deck_sign=1 if translated_old_order[0]<translated_old_order[1] else -1
            if row['orientation']*deck_sign!=sign:
                raise ArithmeticError('signed deck action failed to intertwine the embedding')
            checked+=1
    return dict(graph_vertices=81,graph_edges=324,graph_boundary_rank_over_Q=80,graph_H1=244,
        full_native_torus_edges=1215,embedded_edge_indices=rows,
        vertex_map=[dict(source=list(v),native_index=geom.vertex_id(v,axes)) for v in vertices],
        deck_translations=81,deck_edge_squares_checked=checked,
        erased_orientation_bad_edges=erased_sign_failures,
        bouquet_vertices=1,bouquet_loops=4,lost_vertex_occurrences=80,
        homology_equivalence_claimed=False,global_building_or_lattice_receiver=False)

def averaging_separator():
    # Sum of the three C3 permutation matrices is the all-ones matrix.
    P=[[F(1,3)]*3 for _ in range(3)]
    sq=[[sum(P[i][k]*P[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    assert sq==P
    N=[[1]*3 for _ in range(3)]
    N2=[[sum(N[i][k]*N[k][j] for k in range(3))%3 for j in range(3)] for i in range(3)]
    assert N2==[[0]*3 for _ in range(3)] and N2!=N
    return dict(Q_average_idempotent=True,Q_average_rank=1,Q_complement_rank=2,
        F3_inverse_of_three_exists=False,F3_norm_square_zero=True,F3_norm_not_projector=True,
        coefficient_cast_rejected=True)

def positive_moment():
    A=[(F(1,6),F(0)),(F(1,3),F(1)),(F(1,2),F(4))]
    B=[(F(1,6),F(0)),(F(5,6),F(2))]
    def obs(atoms):
        return dict(total_mass=str(sum(w for w,l in atoms)),zero_mass=str(sum(w for w,l in atoms if l==0)),
            positive_mass=str(sum(w for w,l in atoms if l>0)),
            first_moment=str(sum(w*l for w,l in atoms)),positive_zeta_at_one=str(sum(w/l for w,l in atoms if l>0)))
    a,b=obs(A),obs(B)
    assert a['zero_mass']==b['zero_mass'] and a['positive_mass']==b['positive_mass'] and a['first_moment']!=b['first_moment']
    return dict(A=a,B=b,finite_positive_separator=True,
        actual_Abel_or_PSL2Z_spectral_measure=False,full_measure_recovered=False,
        tracial_projection_cast=False)

def receive_packet(packet):
    literal(packet)
    if type(packet) is not dict:
        raise ValueError('literal cross-lineage packet required')
    expected=fixture(packet.get('mode'))
    if set(packet)!=set(expected) or any(type(packet[k]) is not type(v) or packet[k]!=v for k,v in expected.items()):
        raise ValueError('changed literal cross-lineage receiver/authority/coefficient guard')
    fn={'congruence-embedding':graph_embedding,'averaging-separator':averaging_separator,
        'positive-moment':positive_moment}[packet['mode']]
    return dict(accepted=True,analysis=dict(input=deepcopy(packet),result=dict(
        output_sort=OUTPUT_SORT,mode=packet['mode'],probe=fn(),
        standing_hard_gate_discharged=False,automatic_promotions=0)),automatic_promotions=0)

analyze=execute=receive_packet
def certificate():
    return dict(schema='Theory343CrossLineageExactEvidence-v1',modes={m:receive_packet(fixture(m))['analysis']['result'] for m in MODES},automatic_promotions=0)
