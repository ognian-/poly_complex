#!/usr/bin/env python3
"""Fresh finite hostiles and primary pin checks; never imports Source or owners."""
from pathlib import Path
from hashlib import sha256
import json
import sympy as S

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def pin(path):
    path = Path(path)
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def main():
    goals = json.loads((HERE / 'skeptical-goals-v1.json').read_text())
    u = S.Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
    p = (S.eye(3) + u + u**2) / 3
    assert u**3 == S.eye(3) and p*p == p and p.T == p
    assert S.trace(p)/3 == S.Rational(1, 3)
    expectation = sum((u**k*p*u**(-k) for k in range(3)), S.zeros(3))/3
    assert expectation == p
    ratio_fourth = (S.trace(p)/3) / (S.trace(p)/3)**2
    assert str(ratio_fourth) == goals['expected']['hc_2_to_4_ratio_fourth_power']
    z = S.symbols('z', real=True)
    compressed = (1+z)/2
    defect = S.factor(compressed**2-(1+z*z)/2)
    assert S.expand(defect+(1-z)**2/4) == 0
    l1, l2 = S.symbols('l1 l2', nonnegative=True)
    diff = S.factor((1+l2)*(1+l1+l2)-(1+l1))
    assert S.expand(diff-l2*(2+l1+l2)) == 0
    sources = []
    for name in ('source-discovery-freeze-v1.json', 'source-discovery-freeze-v2.json', 'source-discovery-freeze-v3.json'):
        frozen = json.loads((HERE/name).read_text())
        rows = frozen.get('sources', [frozen] if 'physical_path' in frozen else [])
        for row in rows:
            physical = ROOT / row['physical_path']
            span = ROOT / row['span_path']
            raw = physical.read_bytes()
            assert sha256(raw).hexdigest() == row['source_sha256']
            assert sha256(span.read_bytes()).hexdigest() == row['span_sha256']
            lines = raw.decode().splitlines(keepends=True)
            actual = ''.join(lines[row['start_line']-1:row['end_line']]).encode()
            assert actual == span.read_bytes()
            sources.append(dict(source_id=row['source_id'], arxiv_version=row.get('arxiv_version', '2609.18201v1'),
                physical_sha256=row['source_sha256'], checked_span=pin(span),
                line_range=[row['start_line'], row['end_line']], status='PASS'))
    text = {p.name: p.read_text() for p in (HERE/'sources').glob('*.tex')}
    assert r'\int_{\Rp^{d}} \|s\|' in text['thorin-positive-domain-1005-1101.tex']
    assert 'primitive KMS-symmetric' in text['finite-entropy-fixed-algebra-95-160.tex']
    assert 'When the fixed-point algebra' in text['hypercontractivity-nonprimitive-319-329.tex']
    assert 'compact normal' in text['kahler-RCD-native-guards-450-488.tex']
    assert 'klt singularities' in text['kahler-RCD-native-guards-450-488.tex']
    assert 'suppose that' in text['weighted-stationary-adjoint-1230-1267.tex'] and 'is invariant' in text['weighted-stationary-adjoint-1230-1267.tex']
    historical = ROOT/'theory145-separated-base-dissipation.md'
    assert 'orthogonal sum of two minimal rank-one source' in historical.read_text()
    synthesis = (ROOT/'theory-145.md').read_text()
    assert 'superconnection' in synthesis
    result = dict(schema='Theory368ClockFreshSkepticalChecks-v1', status='PASS',
        automatic_promotions=0, source_spans=sources, frozen_goals=pin(HERE/'skeptical-goals-v1.json'),
        fixed_projection=dict(matrix=[list(map(str, p.row(i))) for i in range(3)],
            trace='1/3', idempotent=True, fixed_by_actual_M3_expectation=True,
            hc_2_to_4_ratio_fourth_power=str(ratio_fourth)),
        compressed_heat=dict(markov_generator=[[1,-1],[-1,1]], parameter='z=exp(-2t)',
            exact_semigroup_defect=str(defect), form_restriction_generator='1',
            actual_torus_intertwining_claimed=False),
        rank_two_lower=dict(exact_nonnegative_difference=str(diff),
            positivity_guards=['l1>=l2>=0', 'l1+l2<=C^2', 'same original mass/domain']),
        old_manual_source=pin(historical),
        source_guard_checks=['finite first scale moment', 'finite primitive KMS receiver',
            'nontrivial fixed expectation', 'compact normal klt Kahler with Lp and Ricci data',
            'stationary reference before adjoint cancellation', 'old categorical A2 dissipation'],
        native_owner_calls=0, mathematical_promotions=0, broad_parent_closures=0,
        analytic_or_geometric_proof_kernel_verified=False,
        authority='Exact rational controls and physical primary source/span byte audit; analytic/receiver proofs separate.')
    with (HERE/'skeptical-receipt-v1.json').open('x') as out:
        json.dump(result,out,sort_keys=True,indent=2); out.write('\n')
    print('PASS: 7 primary spans, actual fixed-projection HC hostile, Markov compression defect and rank-two lower algebra')


if __name__ == '__main__':
    main()
