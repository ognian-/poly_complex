"""New literal nonclosed-cochain hostile; no Source or mathematical promotion."""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
from hashlib import sha256
import gzip
import json

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]

def pin(path):
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest())

def save(name, value):
    path = HERE/name
    with path.open('x') as stream:
        stream.write(json.dumps(value, sort_keys=True, indent=2)+'\n')
    return pin(path)

def main():
    # Literal expectations are supplied before native address/cup evaluation.
    goal = save('strict-cochain-independent-goal-v1.json', dict(
        coefficient='Z', F0_base_vertex=[0,0,0,0],
        a_delta_vertex=[1,0,0,0], b_outgoing_edge_vertex=[1,0,0,0], b_axis=0,
        Q_graph_generator=0, pull_a_at_Q_vertex=0,
        pull_b_at_g0=1, pull_source_cup_at_g0=1,
        target_cup_of_pulls_at_g0=0, cup_defect_at_g0=1,
        a_is_closed=False, strict_cellular_cochain_cup_morphism=False))
    frozen = save('strict-cochain-freeze-v1.json', dict(
        schema='Theory367StrictCellularCochainHostileFreeze-v1',
        pins=[goal, pin(Path(__file__).resolve()),
              pin(HERE/'Q-chain-map-columns-v1.json.gz'), pin(ROOT/'apoly/theory348_integral.py'),
              pin(ROOT/'apoly/theory345_overlap.py')], Source_instances=0))
    sys.path.insert(0, str(ROOT/'apoly'))
    import theory348_integral as N
    tables = json.loads(gzip.decompress((HERE/'Q-chain-map-columns-v1.json.gz').read_bytes()))
    vertex = next(c for c in tables['columns'] if c['degree']==0)
    loop = next(c for c in tables['columns'] if c['degree']==1 and c['graph_index']==0)
    F0, F1 = dict(vertex['X_chain']), dict(loop['X_chain'])
    a = {N.cell_address((1,0,0,0), ()):1}
    b = {N.cell_address((1,0,0,0), (0,)):1}
    da = N.cubical.coboundary(0, a)
    product = N.cubical.cup(0, a, 1, b)
    pull_a = N.evaluate(a, F0)
    pull_b = N.evaluate(b, F1)
    pull_product = N.evaluate(product, F1)
    target_product = pull_a*pull_b
    assert da and (pull_a, pull_b, pull_product, target_product)==(0,1,1,0)
    for ref in json.loads((HERE/'strict-cochain-freeze-v1.json').read_text())['pins']:
        assert pin(ROOT/ref['path'])==ref
    result = dict(schema='Theory367StrictCellularCochainCupHostileReceipt-v1', status='PASS',
        authority='Actual new finite integral cochain hostile for the frozen additive F only',
        freeze=frozen, expected_goal=goal, actual_source_a=list(map(list,a.items())),
        actual_source_b=list(map(list,b.items())), actual_source_da=list(map(list,da.items())),
        actual_source_cup=list(map(list,product.items())), actual_F0=vertex, actual_F1_g0=loop,
        pull_a_at_Q_vertex=pull_a, pull_b_at_g0=pull_b,
        pull_source_cup_at_g0=pull_product, target_cup_of_pulls_at_g0=target_product,
        cup_defect_at_g0=pull_product-target_product, a_is_closed=False,
        strict_cellular_cochain_cup_morphism=False,
        cohomology_ring_result_refuted=False, actual_continuous_map_obstructed=False,
        Source_instances=0, new_native_interfaces=0, automatic_promotions=0)
    save('strict-cochain-hostile-receipt-v1.json', result)
    print(json.dumps(dict(status='PASS', cup_defect=1, Source_instances=0),sort_keys=True))

if __name__=='__main__':
    main()
