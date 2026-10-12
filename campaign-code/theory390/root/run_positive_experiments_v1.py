"""Changed actual gasket/cube receivers and exact positivity controls."""
import json
import sys
from pathlib import Path
from sage.all import QQ, matrix
from positive_chain_service_v1 import execute
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'campaign-code/theory389/root'))
from nonproduct_scale_service_v1 import gasket_probe, encode
OUT = Path(__file__).resolve().parent / 'experiments'


def put(name, data):
    (OUT / name).write_text(json.dumps(data, sort_keys=True, indent=2) + '\n')


def run(name, z):
    put(name + '-input-v1.json', z)
    r = execute(z)
    put(name + '-output-v1.json', r)
    print(name, r['status'], r.get('optimal_energy'), r.get('positivity_energy_penalty'), flush=True)
    return r


def gasket_input(level, tie, shift):
    g = gasket_probe(level, tie)
    B, C = matrix(QQ, g['coarse_boundary']), matrix(QQ, g['fine_boundary'])
    nv, ne, mv, me = C.nrows(), C.ncols(), B.nrows(), B.ncols()
    D = matrix(QQ, nv + ne); d = matrix(QQ, mv + me)
    D[:nv, nv:] = C; d[:mv, mv:] = B
    p = matrix.block_diagonal(matrix(QQ, g['integral_retraction_degree0']),
                              matrix(QQ, g['integral_retraction_degree1']))
    T = matrix.block_diagonal(matrix(QQ, g['refinement_degree0']),
                              matrix(QQ, g['refinement_degree1']))
    G = matrix.identity(QQ, nv + ne)
    # An explicit changed positive metric with nontrivial off-diagonal block.
    U = matrix.identity(QQ, nv + ne)
    U[0, 1] = QQ(shift)
    G = U.transpose() * U
    return dict(schema='PositiveChainSectionInput-v1', degrees=[0]*nv+[1]*ne,
                small_degrees=[0]*mv+[1]*me, boundary=encode(D),
                small_boundary=encode(d), metric=encode(G), projection=encode(p),
                feasible_section=encode(T))


def main():
    OUT.mkdir(exist_ok=True)
    for level, tie, shift in [(0, 'first', '2'), (0, 'last', '-3/2'), (1, 'first', '1/2')]:
        run('gasket-'+str(level)+'-'+tie, gasket_input(level, tie, shift))
    z=json.loads((ROOT/'campaign-code/theory389/root/chain-examples/cube-stage3-input-v1.json').read_text())
    z['schema']='PositiveChainSectionInput-v1'
    z['metric'][8][8]=str(QQ(z['metric'][8][8])+QQ(2)/3)
    run('changed-cube-stage3',z)


if __name__ == '__main__':
    main()
