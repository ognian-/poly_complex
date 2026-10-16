#!/usr/bin/env python3
"""Exact, fresh blind guard probes; no atlas or grammar search/promotion."""
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def mm(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def sub(a, b):
    return [[x-y for x,y in zip(r,s)] for r,s in zip(a,b)]


def transpose(a):
    return list(map(list, zip(*a)))


def rank(a):
    a = [[Q(x) for x in r] for r in a]
    pivot = 0
    for j in range(len(a[0])):
        k = next((i for i in range(pivot, len(a)) if a[i][j]), None)
        if k is None:
            continue
        a[k], a[pivot] = a[pivot], a[k]
        c = a[pivot][j]
        a[pivot] = [x/c for x in a[pivot]]
        for i in range(len(a)):
            if i != pivot:
                c = a[i][j]
                a[i] = [x-c*y for x,y in zip(a[i],a[pivot])]
        pivot += 1
        if pivot == len(a):
            break
    return pivot


def laplacian(n, edges):
    a = [[0]*n for _ in range(n)]
    for i,j in edges:
        a[i][i] += 1
        a[j][j] += 1
        a[i][j] -= 1
        a[j][i] -= 1
    return a


def hodge_probe():
    # Q(sqrt(2)) is represented exactly by pairs a+b sqrt(2).
    # For X=P1 x P1, u^2=v^2=0, integral_X uv=1.
    cases = [
        ('positive_integral', ((Q(1), Q(0)), (Q(1), Q(0)))),
        ('negative_first_coefficient', ((Q(-1), Q(0)), (Q(1), Q(0)))),
        ('irrational_positive', ((Q(0), Q(1)), (Q(1), Q(0)))),
        ('rational_nonintegral', ((Q(1,2), Q(0)), (Q(1), Q(0)))),
    ]
    rows = []
    for name, (a,b) in cases:
        rational = a[1] == b[1] == 0
        integral = rational and a[0].denominator == b[0].denominator == 1
        q_effective = rational and a[0] >= 0 and b[0] >= 0
        rows.append(dict(name=name,
            coordinates=[list(map(str,a)),list(map(str,b))],
            rational_hodge_target_admissible=rational,
            integral_cycle_coefficients=integral,
            explicit_effective_rational_fiber_cycle=q_effective))
    assert [r['rational_hodge_target_admissible'] for r in rows] == [True,True,False,True]
    assert [r['integral_cycle_coefficients'] for r in rows] == [True,True,False,False]
    assert [r['explicit_effective_rational_fiber_cycle'] for r in rows] == [True,False,False,True]
    # Irrational class pairs with the rational fiber v to sqrt(2).
    assert cases[2][1][0] == (Q(0),Q(1))
    return dict(receiver='H^2(P1 x P1, Q), with explicit fiber cycle classes',
        arithmetic='exact Q(sqrt(2)) coordinates; no numerical approximation',
        cases=rows, irrational_pairing_with_v=['0','1'],
        accepted_positive_cycle='u+v', accepted_rational_cycle='(1/2)u+v',
        negative_fiber_intersection='(-u+v).v = -1',
        finite_scope='four prescribed divisor classes on one explicit surface')


def kahler_probe():
    edges_a = [(0,1),(1,2),(2,3),(3,0)]
    edges_b = [(0,2),(2,1),(1,3),(3,0)]
    a, b = laplacian(4,edges_a), laplacian(4,edges_b)
    p = [[1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1]]
    assert [a[i][i] for i in range(4)] == [b[i][i] for i in range(4)] == [2]*4
    assert mm(mm(p,a),transpose(p)) == b
    assert rank(a) == rank(b) == 3
    assert a != b and rank(sub(a,b)) == 2
    assert all(sum(row)==0 for row in a+b)
    eigenvectors = [([1,1,1,1],0),([1,0,-1,0],2),([0,1,0,-1],2),([1,-1,1,-1],4)]
    for v,ev in eigenvectors:
        assert [sum(x*y for x,y in zip(row,v)) for row in a] == [ev*x for x in v]
    # Degree-two jets of t and t+t^3 coincide; values at t=1 do not.
    f,g = [0,1,0,0],[0,1,0,1]
    assert f[:3] == g[:3] and sum(f) != sum(g)
    return dict(receiver='labeled four-terminal finite resistor networks, unit conductances',
        laplacian_a=a,laplacian_b=b,identity_comparison_defect=sub(a,b),
        defect_rank=2,same_diagonal=[2]*4,same_eigenvalues=[0,2,2,4],
        relabeling_permutation=p,valid_relabeling_naturality=True,
        fixed_label_identity_naturality=False,
        positivity_certificate='x^T L x = sum_edges (x_i-x_j)^2',
        finite_jet_hostile=dict(polynomials=[f,g],common_order=2,values_at_1=[1,2]),
        finite_scope='two explicit graph response matrices and two scalar polynomials')


def lie_probe():
    d=[[-1],[1]]
    vertex_swap=[[0,1],[1,0]]
    correct_edge_action=[[-1]]
    hostile_edge_action=[[1]]
    correct=sub(mm(vertex_swap,d),mm(d,correct_edge_action))
    hostile=sub(mm(vertex_swap,d),mm(d,hostile_edge_action))
    assert correct == [[0],[0]] and hostile == [[2],[-2]]
    # C2 action on itself and C2 action on one point have the same coarse
    # orbit set, but isotropy orders and groupoid cardinalities differ.
    action_cases=[dict(name='free_transitive',points=2,orbits=1,stabilizer_order=1),
                  dict(name='trivial_singleton',points=1,orbits=1,stabilizer_order=2)]
    for c in action_cases:
        c['groupoid_cardinality']=str(Q(c['points'],2))
        assert c['points']*c['stabilizer_order'] == 2
    assert action_cases[0]['groupoid_cardinality'] != action_cases[1]['groupoid_cardinality']
    return dict(receiver='oriented integral cellular chains of an interval with C2 vertex swap',
        boundary=d,vertex_action=vertex_swap,valid_edge_action=correct_edge_action,
        valid_equivariance_defect=correct,invalid_edge_action=hostile_edge_action,
        invalid_equivariance_defect=hostile,coarse_orbit_hostile=action_cases,
        finite_scope='one oriented edge and two finite C2 action groupoids')


def condensed_probe():
    # Finite prefixes of (2^-n): each lifts through Q tensor Z^N, but their
    # least common denominator grows without bound.  The all-n obstruction
    # is proved in the accompanying packet, not inferred from this census.
    prefixes=[]
    for n in range(1,9):
        seq=[Q(1,2**i) for i in range(1,n+1)]
        denom=2**n
        numerators=[int(denom*x) for x in seq]
        assert all(Q(x,denom)==y for x,y in zip(numerators,seq))
        assert (denom//2)*seq[-1] == Q(1,2)
        prefixes.append(dict(length=n,least_common_denominator=denom,numerators=numerators))
    # The finite-free exchange map is the coordinate transposition; the
    # explicit inverse is checked for a nonconstant rank-two four-stage tuple.
    columns=[[1,2],[3,5],[7,11],[13,17]]
    rows=transpose(columns)
    assert transpose(rows)==columns
    return dict(receiver='ordinary abelian groups, localization Q tensor_Z product_N Z',
        denominator_prefixes=prefixes,finite_free_rank=2,finite_truncation_length=4,
        finite_free_input_columns=columns,finite_free_exchanged_rows=rows,
        finite_free_inverse_checked=True,
        hostile_sequence='q_n = 1/2^n for n >= 1',
        finite_scope='prefix lengths 1 through 8; rank-two coordinate exchange at length four',
        no_claim='No solid, derived, completed-tensor, or perfectoid comparison is executed.')


def main():
    probes={'classical-hodge':hodge_probe(),'categorical-kahler':kahler_probe(),
            'discrete-lie':lie_probe(),'condensed-perfectoid':condensed_probe()}
    pins=[]
    inspected=[
      'AGENTS.md','benchmark-halo-protocol.md',
      'benchmark-clients/classical-hodge-v1.json','benchmark-clients/categorical-kahler-v1.json',
      'benchmark-clients/discrete-lie-v1.json','benchmark-clients/condensed-perfectoid-v1.json',
      'theory195-classic-hodge-benchmark.md','theory156-categorical-Kahler-tree-benchmark.md',
      'theory194-condensed-perfectoid-benchmark.md','theory201-discrete-lie-rank-one-consequence.json',
      'theory143-condensed-finite-free-exactness.md','theory197-cycle-hodge-separation.json',
      'theory168-hodge-twist-naturality.md','theory181-perfectoid-transition-naturality.md']
    opaque=['atlas-deltas/theory223/atlas/manifest.json','atlas-deltas/theory223/grammar-manifest.json',
            'atlas-deltas/theory425/atlas/manifest.json','atlas-deltas/theory425/grammar-manifest.json']
    for path in inspected+opaque:
        pins.append(dict(path=path,sha256=hashlib.sha256((ROOT/path).read_bytes()).hexdigest(),
                         access='read' if path in inspected else 'digest only; content not exposed'))
    result=dict(schema='Theory426-BlindFourClientGuardSentinel-v1',
        repository_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
        source_execution_count=0,automatic_promotions=0,
        historical_visible_slice='standing client v1 plus listed Theory143-201 historical evidence',
        current_full_atlas_search=False,probes=probes,input_pins=pins,
        check_count=dict(clients=4,prescribed_hodge_classes=4,response_matrices=2,
                         equivariance_actions=2,groupoid_actions=2,denominator_prefixes=8),
        status='all exact assertions passed')
    (OUT/'checks.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(status=result['status'],clients=list(probes),automatic_promotions=0)))


if __name__ == '__main__':
    main()
