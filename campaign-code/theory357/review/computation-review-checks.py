"""Independent frozen-DAG and rational routing checks; no producer imports."""
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / 'campaign-code/theory357/computation'
OUT = Path(__file__).with_name('computation-review-checks.json')


def box(raw):
    return tuple(tuple(Q(x) for x in pair) for pair in raw)


def distance(a, b):
    return max(max(Q(0), c-z, x-d) for (x,z),(c,d) in zip(a,b))


def frozen_routing():
    d = json.loads((DATA/'recorder-routing.json').read_text())
    geo, route = d['geometry'], d['routing']
    branches = geo['branches']
    current = [box(b['actual_source']) for b in branches]
    target = [box(b['actual_target']) for b in branches]
    for family in (current,target):
        assert all(distance(a,b)>0 for i,a in enumerate(family) for b in family[i+1:])
    endpoint_checks = 0
    for b in branches:
        src, dst = box(b['actual_source']), box(b['actual_target'])
        diagonal = tuple(Q(z) for z in b['diagonal'])
        offset = tuple(Q(z) for z in b['actual_offset'])
        assert diagonal[0]*diagonal[1] == 1
        assert tuple((diagonal[i]*a+offset[i],diagonal[i]*z+offset[i])
                     for i,(a,z) in enumerate(src)) == dst
        endpoint_checks += 1
    clearances = []
    for ordinal, s in enumerate(route['slots']):
        index = s['branch']
        assert s['slot'] == ordinal
        a, b = box(s['source_box']), box(s['target_box'])
        assert current[index] == a
        sweep = tuple((min(x,c),max(z,e)) for (x,z),(c,e) in zip(a,b))
        assert sweep == box(s['sweep'])
        clearance = min([min(x,1-z) for x,z in sweep] +
                        [distance(sweep,t) for j,t in enumerate(current) if j != index])
        assert clearance > 0 and clearance == Q(s['clearance'])
        assert Q(s['cutoff_margin']) == clearance/3
        assert Q(s['plateau_margin']) == clearance/6
        assert s['stationary_boxes_checked'] == len(current)-1
        params = tuple(Q(z) for z in s['parameter'])
        if s['kind'] == 'scale':
            center = tuple((x+z)/2 for x,z in a)
            assert params[0]*params[1] == 1
            assert tuple((c+p*(x-c),c+p*(z-c)) for c,p,(x,z) in zip(center,params,a)) == b
        else:
            assert tuple((x+p,z+p) for (x,z),p in zip(a,params)) == b
        clearances.append(clearance)
        current[index] = b
    assert current == target
    norm = max([Q(1)] + [Q(z) for b in branches for z in b['diagonal']])
    radius = min(clearances)/6/(4*norm)
    assert radius == Q(route['neighborhood_radius'])
    assert norm == Q(route['partial_affine_norm_bound'])
    rules = d['rules']
    canon = lambda z: json.dumps(z,sort_keys=True,separators=(',',':'))
    forward, incoming, displacement = set(), set(), {}
    for r in rules:
        f = (canon(r['state']),canon(r['read']))
        inv = (canon(r['target']),canon(r['written']))
        assert f not in forward and inv not in incoming
        forward.add(f); incoming.add(inv)
        q = canon(r['target'])
        assert q not in displacement or displacement[q] == r['displacement']
        displacement[q] = r['displacement']
    # Hostile independent tails: first digit 1 with maximal tail versus 3 with minimal tail.
    alphabet_size, base = len(d['symbols']), Q(geo['base'])
    largest = 2*alphabet_size-1
    first = (Q(1)+Q(largest)/(base-1))/base
    second = (Q(3)+Q(1)/(base-1))/base
    gap = second-first
    expected_gap = (2-Q(2*alphabet_size-2)/(base-1))/base
    assert gap == expected_gap > 0 and gap < 2/base
    return {'branches':len(branches),'branch_endpoint_checks':endpoint_checks,
            'routing_slots':len(route['slots']),'all_sweeps_reconstructed':True,
            'minimum_clearance':str(min(clearances)),'neighborhood_radius':str(radius),
            'partial_affine_norm_bound':str(norm),'rule_inverse_signature_checks':len(rules),
            'independent_tail_hostile':{'K':alphabet_size,'B':str(base),
                'first_code':str(first),'second_code':str(second),'gap':str(gap),
                'invalid_claimed_gap':str(2/base),
                'correct_bound':'(2-(2*K-2)/(B-1))*B^(-n)'}}


def frozen_arb_jets():
    from sage.all import RealBallField, QQ
    R = RealBallField(2048)
    d = json.loads((DATA/'raw-jet-execution.json').read_text())
    names = ('X','Y','t')
    point = {name:R(QQ(d['point'][name])) for name in names}
    jets = []
    logarithms = 0
    for address, node in enumerate(d['dag']['nodes']):
        if node[0] == 'one':
            jet = (R(1), [R(0)]*3, [[R(0)]*3 for _ in names])
        elif node[0] == 'variable':
            jet = (point[node[1]], [R(int(node[1]==name)) for name in names],
                   [[R(0)]*3 for _ in names])
        else:
            assert node[0] == 'E' and all(type(k) is int and 0 <= k < address for k in node[1:])
            u, v = (jets[k] for k in node[1:])
            assert v[0] > 0
            eu = u[0].exp()
            value = eu-v[0].log()
            gradient = [eu*u[1][i]-v[1][i]/v[0] for i in range(3)]
            hessian = [[eu*(u[2][i][j]+u[1][i]*u[1][j])
                        -v[2][i][j]/v[0]+v[1][i]*v[1][j]/v[0]**2
                        for j in range(3)] for i in range(3)]
            jet = (value,gradient,hessian)
            logarithms += 1
        jets.append(jet)
    expected_values = (R(QQ('1/2')),R(QQ('1/2')),R(QQ('3/10')))
    expected_diagonal = (R(5),R(1),R(QQ('1/5')))
    bounds=[]
    for i, address in enumerate(d['dag']['outputs']):
        value, gradient, hessian = jets[address]
        errors=[value-expected_values[i]]
        errors += [g-(expected_diagonal[i] if i==j else R(0)) for j,g in enumerate(gradient)]
        errors += [entry for row in hessian for entry in row]
        assert all(e.contains_zero() and abs(e) < R(2)**(-128) for e in errors), (i,[str(e) for e in errors])
        bounds.append({'output_node':address,'entries_checked':len(errors),
                       'all_contain_expected':True,'absolute_error_lt':'2^-128'})
    return {'nodes':len(jets),'primitive_E_gates':logarithms,'precision_bits':2048,
            'all_actual_log_arguments_strictly_positive':True,'outputs':bounds,
            'macro_substitutions':0,'producer_imports':0,
            'authority':'rigorous interval companion at declared point; not exact function-identity proof'}


if __name__ == '__main__':
    result={'schema':'Theory357IndependentComputationReviewChecks-v1',
            'raw_jets':frozen_arb_jets(),'routing':frozen_routing(),
            'automatic_promotions':0}
    OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,sort_keys=True))
